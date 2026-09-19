import fs from "node:fs/promises";
import path from "node:path";
import { renderMarkdown, stripMarkup } from "./markdown";
import {
  addTitleAliases,
  stripWikiTarget,
  titleFromObsidianWikiUrl,
  wikiTitleKey,
} from "./wikilink";

const WIKI = "_Wiki";

export interface PageMeta {
  title: string;
  file: string;
  status?: string;
  tags: string[];
  updated?: string;
  summary: string;
}

export interface PageDetail {
  title: string;
  found: boolean;
  html: string;
  frontmatter: Record<string, string>;
  obsidianUrl: string;
  isRaw?: boolean; // trang nằm ở 00_Inbox (nguồn thô), không phải _Wiki
  sourceUrl?: string; // URL bài gốc (nếu là nguồn web/radar)
  markdown?: string; // body markdown thô (chỉ trang _Wiki) — cho chế độ SỬA
  /** Đọc từ stub radar → đã nạp bản đầy đủ ở vault cá nhân. */
  fromStub?: boolean;
}

function parseFrontmatter(raw: string): { fm: Record<string, string>; body: string } {
  if (!raw.startsWith("---")) return { fm: {}, body: raw };
  const end = raw.indexOf("\n---", 3);
  if (end === -1) return { fm: {}, body: raw };
  const block = raw.slice(3, end).trim();
  const body = raw.slice(end + 4).replace(/^\s*\n/, "");
  const fm: Record<string, string> = {};
  for (const line of block.split("\n")) {
    const m = line.match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
    if (m) fm[m[1]] = m[2].trim();
  }
  return { fm, body };
}

function firstProse(body: string): string {
  for (const line of body.split("\n")) {
    const t = line.trim();
    if (!t || t.startsWith("#") || t.startsWith(">") || t.startsWith("---") || t.startsWith("|"))
      continue;
    return stripMarkup(t).slice(0, 170);
  }
  return "";
}

function parseTags(fmTags?: string): string[] {
  if (!fmTags) return [];
  return fmTags
    .replace(/[[\]]/g, "")
    .split(",")
    .map((s) => s.trim().replace(/^["']|["']$/g, ""))
    .filter(Boolean);
}

export async function listPages(
  vaultDir: string,
  opts?: { radar?: boolean },
): Promise<PageMeta[]> {
  const dir = path.join(vaultDir, WIKI);
  let files: string[];
  try {
    files = await fs.readdir(dir);
  } catch {
    return [];
  }
  const out: PageMeta[] = [];
  for (const f of files) {
    if (!f.endsWith(".md") || f.startsWith("_")) continue;
    const title = f.slice(0, -3);
    if (opts?.radar) {
      if (!title.startsWith("Radar — ") || title.includes("(chi tiết)")) continue;
    }
    let raw = "";
    try {
      raw = await fs.readFile(path.join(dir, f), "utf-8");
    } catch {
      continue;
    }
    const { fm, body } = parseFrontmatter(raw);
    out.push({
      title,
      file: f,
      status: fm.status,
      tags: parseTags(fm.tags),
      updated: fm.updated,
      summary: firstProse(body),
    });
  }
  out.sort(
    (a, b) =>
      (b.updated || "").localeCompare(a.updated || "") || a.title.localeCompare(b.title),
  );
  return out;
}

export function obsidianOpenUrl(vaultName: string, relPath?: string): string {
  const base = `obsidian://open?vault=${encodeURIComponent(vaultName)}`;
  return relPath ? `${base}&file=${encodeURIComponent(relPath)}` : base;
}

// Thư mục nguồn thô: 00_Inbox + Clippings (thư mục mặc định của Obsidian Web Clipper).
export const INBOX_DIRS = ["00_Inbox", "Clippings"];

async function findRaw(vaultDir: string, safe: string): Promise<string | null> {
  for (const dir of INBOX_DIRS) {
    const inbox = path.resolve(path.join(vaultDir, dir));
    const direct = path.join(inbox, safe + ".md");
    try {
      await fs.access(direct);
      return direct;
    } catch {
      /* quét đệ quy: tên có thể ở subfolder */
    }
    const found = await walk(inbox);
    if (found) return found;
  }
  return null;

  async function walk(d: string): Promise<string | null> {
    let entries;
    try {
      entries = await fs.readdir(d, { withFileTypes: true });
    } catch {
      return null;
    }
    for (const e of entries) {
      const p = path.join(d, e.name);
      if (e.isDirectory()) {
        const r = await walk(p);
        if (r) return r;
      } else if (e.name === safe + ".md") {
        return p;
      }
    }
    return null;
  }
}

function extractSourceUrl(fm: Record<string, string>, body: string): string | undefined {
  const fmSrc = `${fm.source || ""} ${fm.sources || ""}`;
  const m1 = fmSrc.match(/https?:\/\/[^\s"'\])]+/);
  if (m1) return m1[0];
  const m2 = body.match(/https?:\/\/[^\s"'\])]+/);
  return m2?.[0];
}

function isConceptStub(fm: Record<string, string>, body: string): boolean {
  const tags = parseTags(fm.tags);
  if (tags.some((t) => t.toLowerCase().includes("concept-stub"))) return true;
  return /obsidian:\/\/open\?vault=vault&file=_Wiki\//i.test(body);
}

function underDir(parent: string, child: string): boolean {
  const rel = path.relative(parent, child);
  return rel === "" || (!rel.startsWith("..") && !path.isAbsolute(rel));
}

export async function readPage(
  vaultDir: string,
  vaultName: string,
  title: string,
  opts?: {
    /** Khi đang ở radar: theo stub → đọc bản đầy đủ ở vault cá nhân. */
    personalDir?: string;
    personalName?: string;
    /** Chặn đệ quy stub↔stub. */
    _followStub?: boolean;
  },
): Promise<PageDetail> {
  const wikiDir = path.resolve(path.join(vaultDir, WIKI));
  let safe = stripWikiTarget(title);
  const notFound: PageDetail = {
    title: safe, found: false, html: "", frontmatter: {}, obsidianUrl: "",
  };

  const wikiIndex = await readWiki(vaultDir);
  const resolveTarget = (target: string): string | null => {
    const t = stripWikiTarget(target);
    if (wikiIndex.titles.has(t)) return t;
    const key = wikiTitleKey(t);
    return (
      wikiIndex.alias.get(t.toLowerCase()) ??
      wikiIndex.alias.get(key) ??
      wikiIndex.alias.get(t.replace(/ /g, "_").toLowerCase()) ??
      null
    );
  };
  const renderBody = (body: string) => renderMarkdown(body, resolveTarget);

  // Resolve alias/biến-thể như engine: [[Knowledge_graph]] / [[RAG]] → trang thật (Obsidian-style).
  let wikiFile = path.resolve(path.join(wikiDir, safe + ".md"));
  const exists = async (p: string) => fs.access(p).then(() => true, () => false);
  if (!(await exists(wikiFile))) {
    const { titles, alias } = wikiIndex;
    const key = wikiTitleKey(safe);
    const canon =
      (titles.has(safe) ? safe : undefined) ??
      alias.get(safe.toLowerCase()) ??
      alias.get(key) ??
      alias.get(safe.replace(/ /g, "_").toLowerCase());
    if (canon) {
      safe = canon;
      wikiFile = path.resolve(path.join(wikiDir, safe + ".md"));
    }
  }

  // 1) Trang wiki (_Wiki) — chống path-traversal.
  if (underDir(wikiDir, wikiFile)) {
    try {
      const raw = await fs.readFile(wikiFile, "utf-8");
      const { fm, body } = parseFrontmatter(raw);
      // Stub radar (gần như chỉ trỏ Obsidian) → mở bản đầy đủ ở vault cá nhân trong web.
      if (
        opts?._followStub !== false &&
        opts?.personalDir &&
        isConceptStub(fm, body)
      ) {
        let followTitle = safe;
        const m = body.match(/obsidian:\/\/open\?[^\s)\]]+/i);
        if (m) {
          followTitle = titleFromObsidianWikiUrl(m[0]) || safe;
        }
        const full = await readPage(
          opts.personalDir,
          opts.personalName || "vault",
          followTitle,
          { _followStub: false },
        );
        if (full.found) {
          return { ...full, fromStub: true };
        }
      }
      return {
        title: safe, found: true, html: renderBody(body), frontmatter: fm,
        markdown: body,
        obsidianUrl: obsidianOpenUrl(vaultName, `${WIKI}/${safe}.md`),
      };
    } catch {
      /* không có trong _Wiki → thử nguồn thô */
    }
  }

  // 2) Nguồn thô (00_Inbox): để bấm [[raw-slug]] (trích nguồn) MỞ ĐƯỢC thay vì "không tìm thấy".
  const rawFile = await findRaw(vaultDir, safe);
  if (rawFile) {
    const raw = await fs.readFile(rawFile, "utf-8");
    const { fm, body } = parseFrontmatter(raw);
    const rel = path
      .relative(path.resolve(vaultDir), path.resolve(rawFile))
      .replace(/\\/g, "/");
    return {
      title: safe, found: true, isRaw: true, html: renderBody(body), frontmatter: fm,
      obsidianUrl: obsidianOpenUrl(vaultName, rel), sourceUrl: extractSourceUrl(fm, body),
    };
  }

  // 3) Radar: trang không có ở radar nhưng có ở vault cá nhân (concept đã xây).
  if (opts?.personalDir && opts._followStub !== false) {
    const full = await readPage(
      opts.personalDir,
      opts.personalName || "vault",
      safe,
      { _followStub: false },
    );
    if (full.found) return { ...full, fromStub: true };
  }

  return notFound;
}

export async function countMd(dir: string): Promise<number> {
  try {
    return (await fs.readdir(dir)).filter((f) => f.endsWith(".md")).length;
  } catch {
    return 0;
  }
}

export interface GraphData {
  nodes: { id: string; deg: number }[];
  edges: { source: string; target: string }[];
}

const WIKILINK_RE = /\[\[([^\]|]+)(?:\|[^\]]+)?\]\]/g;

async function readWiki(
  vaultDir: string,
  opts?: { radar?: boolean },
): Promise<{ titles: Set<string>; alias: Map<string, string>; bodies: Map<string, string> }> {
  const dir = path.join(vaultDir, WIKI);
  const titles = new Set<string>();
  const alias = new Map<string, string>();
  const bodies = new Map<string, string>();
  let files: string[];
  try {
    files = await fs.readdir(dir);
  } catch {
    return { titles, alias, bodies };
  }
  for (const f of files) {
    if (!f.endsWith(".md") || f.startsWith("_")) continue;
    const title = f.slice(0, -3);
    if (opts?.radar && (!title.startsWith("Radar — ") || title.includes("(chi tiết)"))) continue;
    let raw = "";
    try {
      raw = await fs.readFile(path.join(dir, f), "utf-8");
    } catch {
      continue;
    }
    const { fm, body } = parseFrontmatter(raw);
    titles.add(title);
    bodies.set(title, body);
    addTitleAliases(alias, title);
    // aliases block (dòng `- x`) trong frontmatter đầu file
    const fmEnd = raw.indexOf("\n---", 3);
    const fmBlock = fmEnd > 0 ? raw.slice(0, fmEnd) : "";
    const am = fmBlock.match(/(?:^|\n)aliases:\s*\n((?:\s*-\s*.+\n?)+)/);
    if (am) {
      for (const ln of am[1].split("\n")) {
        const a = ln.replace(/^\s*-\s*/, "").trim().replace(/^["']|["']$/g, "");
        if (!a) continue;
        // Alias → title trang (không dùng addTitleAliases vì nó map về chính `a`).
        alias.set(a.toLowerCase(), title);
        alias.set(wikiTitleKey(a), title);
        alias.set(a.replace(/ /g, "_").toLowerCase(), title);
      }
    }
  }
  return { titles, alias, bodies };
}

/** Đồ thị [[link]] giữa các trang wiki (chỉ cạnh tới trang TỒN TẠI; resolve title + alias). */
export async function buildGraph(
  vaultDir: string,
  opts?: { radar?: boolean },
): Promise<GraphData> {
  const { titles, alias, bodies } = await readWiki(vaultDir, opts);
  const edges: { source: string; target: string }[] = [];
  const deg = new Map<string, number>();
  for (const [title, body] of bodies) {
    const seen = new Set<string>();
    let m: RegExpExecArray | null;
    WIKILINK_RE.lastIndex = 0;
    while ((m = WIKILINK_RE.exec(body))) {
      const t = stripWikiTarget(m[1]);
      const canon =
        (titles.has(t) ? t : undefined) ??
        alias.get(t.toLowerCase()) ??
        alias.get(wikiTitleKey(t));
      if (canon && canon !== title && !seen.has(canon)) {
        seen.add(canon);
        edges.push({ source: title, target: canon });
        deg.set(title, (deg.get(title) || 0) + 1);
        deg.set(canon, (deg.get(canon) || 0) + 1);
      }
    }
  }
  const nodes = [...titles].map((id) => ({ id, deg: deg.get(id) || 0 }));
  return { nodes, edges };
}

/** Trang nào TRỎ TỚI `title` (linked mentions kiểu Obsidian). */
export async function getBacklinks(
  vaultDir: string,
  vaultName: string,
  title: string,
  opts?: { radar?: boolean },
): Promise<{ title: string; summary: string }[]> {
  const { titles, alias, bodies } = await readWiki(vaultDir, opts);
  const target = titles.has(title) ? title : alias.get(title.toLowerCase());
  if (!target) return [];
  const out: { title: string; summary: string }[] = [];
  for (const [src, body] of bodies) {
    if (src === target) continue;
    let m: RegExpExecArray | null;
    let hit = false;
    WIKILINK_RE.lastIndex = 0;
    while ((m = WIKILINK_RE.exec(body))) {
      const t = m[1].trim();
      const canon = titles.has(t) ? t : alias.get(t.toLowerCase());
      if (canon === target) {
        hit = true;
        break;
      }
    }
    if (hit) out.push({ title: src, summary: firstProse(body) });
  }
  out.sort((a, b) => a.title.localeCompare(b.title));
  return out;
}
