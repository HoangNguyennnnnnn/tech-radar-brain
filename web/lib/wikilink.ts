/** Pure helpers for wiki link targets (shared by vault read + markdown render). */

/** Bỏ `#heading` / `^block` (cú pháp Obsidian) — chỉ giữ tên trang. */
export function stripWikiTarget(title: string): string {
  let s = title.replace(/[/\\]/g, "").replace(/\.md$/i, "").trim();
  const hash = s.indexOf("#");
  if (hash >= 0) s = s.slice(0, hash);
  const caret = s.indexOf("^");
  if (caret >= 0) s = s.slice(0, caret);
  return s.trim();
}

/** Khoá so khớp: gập hoa/thường + `_`↔khoảng trắng. */
export function wikiTitleKey(title: string): string {
  return title.replace(/_/g, " ").replace(/\s+/g, " ").trim().toLowerCase();
}

/** Thêm biến thể `_`/space vào map alias → title. */
export function addTitleAliases(alias: Map<string, string>, title: string): void {
  alias.set(title.toLowerCase(), title);
  alias.set(wikiTitleKey(title), title);
  alias.set(title.replace(/ /g, "_").toLowerCase(), title);
}

/**
 * `obsidian://open?vault=vault&file=_Wiki/Title.md` → tên trang wiki (hoặc null).
 * Chỉ nhận vault cá nhân `vault` (stub radar trỏ về đây).
 */
export function titleFromObsidianWikiUrl(href: string): string | null {
  try {
    const u = new URL(href);
    if (u.protocol !== "obsidian:") return null;
    // WHATWG: obsidian://open?... → host=open, pathname=""
    if (u.hostname !== "open" && !u.pathname.includes("open")) return null;
    const vault = u.searchParams.get("vault");
    const file = u.searchParams.get("file");
    if (vault !== "vault" || !file) return null;
    const norm = file.replace(/\\/g, "/");
    const m = norm.match(/^_Wiki\/(.+?)(?:\.md)?$/i);
    if (!m) return null;
    return stripWikiTarget(m[1]);
  } catch {
    return null;
  }
}

/** [[Target]] / [[Target|Label]] → link nội bộ `wiki:Target` nếu resolve trả về title;
 *  không có trang → giữ chữ thường (không bấm được — tránh "trang ma"). */
export function wikilinksToMd(
  md: string,
  resolve?: (target: string) => string | null,
): string {
  return md.replace(
    /\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g,
    (_m, target: string, label?: string) => {
      const t = stripWikiTarget(target);
      const l = (label ?? target).trim();
      const canon = resolve ? resolve(t) : t;
      if (resolve && !canon) return l;
      return `[${l}](wiki:${encodeURIComponent(canon ?? t)})`;
    },
  );
}

/** Đổi link Obsidian (stub → vault cá nhân) thành `wiki:Title` để bấm trong web. */
export function rewriteObsidianWikiLinks(md: string): string {
  return md.replace(
    /\[([^\]]*)\]\((obsidian:\/\/open\?[^)]+)\)/gi,
    (full, label: string, href: string) => {
      const title = titleFromObsidianWikiUrl(href);
      if (!title) return full;
      return `[${label}](wiki:${encodeURIComponent(title)})`;
    },
  );
}
