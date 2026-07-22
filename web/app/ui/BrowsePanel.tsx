"use client";
import { useCallback, useEffect, useRef, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { Icon } from "./icons";

export function BrowsePanel({ vault }: { vault: VaultKey }) {
  const [pages, setPages] = useState<any[]>([]);
  const [filter, setFilter] = useState("");
  const [open, setOpen] = useState<any>(null);
  const [trail, setTrail] = useState<string[]>([]);
  const [loading, setLoading] = useState(true);
  const bodyRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    let alive = true;
    setLoading(true);
    setOpen(null);
    setTrail([]);
    (async () => {
      const r = await api.pages(vault);
      if (alive) {
        setPages(r.pages || []);
        setLoading(false);
      }
    })();
    return () => {
      alive = false;
    };
  }, [vault]);

  const load = useCallback(
    async (title: string) => {
      setOpen({ title, loading: true });
      const r = await api.page(vault, title);
      setOpen(r);
      window.scrollTo({ top: 0, behavior: "smooth" });
    },
    [vault],
  );

  const openFromList = (title: string) => {
    setTrail([title]);
    load(title);
  };
  const followLink = useCallback(
    (title: string) => {
      setTrail((t) => [...t, title]);
      load(title);
    },
    [load],
  );
  const gotoCrumb = (i: number) => {
    setTrail((t) => t.slice(0, i + 1));
    load(trail[i]);
  };

  // Bấm [[wikilink]] trong prose → đi theo (append breadcrumb).
  useEffect(() => {
    const el = bodyRef.current;
    if (!el) return;
    const handler = (e: MouseEvent) => {
      const a = (e.target as HTMLElement).closest('a[href^="wiki:"]') as HTMLAnchorElement | null;
      if (!a) return;
      e.preventDefault();
      followLink(decodeURIComponent(a.getAttribute("href")!.slice(5)));
    };
    el.addEventListener("click", handler);
    return () => el.removeEventListener("click", handler);
  }, [open, followLink]);

  if (open) {
    return (
      <div>
        <div className="crumbs">
          <button
            className="back"
            onClick={() => {
              setOpen(null);
              setTrail([]);
            }}
          >
            <Icon.back width={14} height={14} /> Tất cả trang
          </button>
          {trail.map((t, i) => (
            <span key={`${t}-${i}`} className="crumb-wrap">
              <span className="sep">›</span>
              <button
                className={`crumb${i === trail.length - 1 ? " on" : ""}`}
                onClick={() => gotoCrumb(i)}
              >
                {t}
              </button>
            </span>
          ))}
        </div>
        <div className="card pad">
          <div className="row" style={{ justifyContent: "space-between", marginBottom: 12, gap: 10 }}>
            <h2 style={{ margin: 0, fontSize: 22 }}>
              {open.title}{" "}
              {open.isRaw && (
                <span className="pill" style={{ verticalAlign: "middle" }}>
                  📄 nguồn thô
                </span>
              )}
            </h2>
            <div className="row" style={{ gap: 8 }}>
              {open.sourceUrl && (
                <a className="btn small" href={open.sourceUrl} target="_blank" rel="noreferrer">
                  <Icon.external width={15} height={15} /> Mở bài gốc
                </a>
              )}
              {open.obsidianUrl && (
                <a className="btn small" href={open.obsidianUrl}>
                  <Icon.obsidian width={15} height={15} /> Obsidian
                </a>
              )}
            </div>
          </div>
          {open.loading ? (
            <div className="muted">
              <span className="spinner" /> Đang tải…
            </div>
          ) : open.found ? (
            <div className="prose" ref={bodyRef} dangerouslySetInnerHTML={{ __html: open.html }} />
          ) : (
            <div className="notice">Không tìm thấy trang/nguồn này (có thể là trang chưa được xây).</div>
          )}
        </div>
      </div>
    );
  }

  const q = filter.toLowerCase();
  const shown = pages.filter(
    (p) =>
      !q || p.title.toLowerCase().includes(q) || (p.summary || "").toLowerCase().includes(q),
  );

  return (
    <>
      <input
        type="text"
        placeholder="Lọc theo tên hoặc nội dung tóm tắt…"
        value={filter}
        onChange={(e) => setFilter(e.target.value)}
        style={{ marginBottom: 14 }}
      />
      {loading ? (
        <div className="muted">
          <span className="spinner" /> Đang tải…
        </div>
      ) : (
        <div className="list">
          {shown.map((p) => (
            <button key={p.title} className="item" onClick={() => openFromList(p.title)}>
              <div className="t">
                {p.title}
                {p.status && <span className={`pill status-${p.status}`}>{p.status}</span>}
              </div>
              {p.summary && <div className="s">{p.summary}</div>}
            </button>
          ))}
          {shown.length === 0 && <div className="muted small">Không có trang nào khớp.</div>}
        </div>
      )}
      <div className="muted small" style={{ marginTop: 14 }}>
        {shown.length} / {pages.length} trang
      </div>
    </>
  );
}
