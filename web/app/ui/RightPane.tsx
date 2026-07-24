"use client";
import { useEffect, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import type { Heading } from "./Reader";
import { useLang } from "./LangProvider";

export function RightPane({
  vault,
  title,
  outline,
  onOpen,
}: {
  vault: VaultKey;
  title: string;
  outline: Heading[];
  onOpen: (t: string) => void;
}) {
  const { t } = useLang();
  const [backlinks, setBacklinks] = useState<any[]>([]);
  const [related, setRelated] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let alive = true;
    setLoading(true);
    setRelated([]);
    (async () => {
      const p = await api.page(vault, title);
      if (!alive) return;
      if (!p.found) {
        setBacklinks([]);
        setRelated([]);
        setLoading(false);
        return;
      }
      const r = await api.backlinks(vault, title);
      if (!alive) return;
      const bl = r.backlinks || [];
      setBacklinks(bl);
      setLoading(false);
      // Pane phải LUÔN có danh sách: 0 backlink (trang mới/mồ côi) → gợi ý trang gần nghĩa.
      if (bl.length === 0) {
        const s = await api.search(vault, title).catch(() => null);
        if (!alive || !s) return;
        const hits = (s.results || [])
          .filter((h: any) => (h.title || "") !== title)
          .slice(0, 6)
          .map((h: any) => ({ title: h.title, summary: h.snippet || "" }));
        setRelated(hits);
      }
    })();
    return () => {
      alive = false;
    };
  }, [vault, title]);

  return (
    <aside className="rightpane">
      <div className="rp-sec">
        <div className="rp-head">
          {t("right.backlinks")}{" "}
          {backlinks.length > 0 && <span className="cnt">{backlinks.length}</span>}
        </div>
        {loading ? (
          <div className="muted small">
            <span className="spinner" /> …
          </div>
        ) : backlinks.length > 0 ? (
          <div className="rp-list">
            {backlinks.map((b) => (
              <button key={b.title} className="rp-item" onClick={() => onOpen(b.title)}>
                <div className="rp-t">{b.title}</div>
                {b.summary && <div className="rp-s">{b.summary}</div>}
              </button>
            ))}
          </div>
        ) : (
          <div className="muted small">{t("right.noBacklinks")}</div>
        )}
      </div>

      {backlinks.length === 0 && related.length > 0 && (
        <div className="rp-sec">
          <div className="rp-head">
            {t("right.related")} <span className="rp-hint">· {t("right.relatedHint")}</span>
          </div>
          <div className="rp-list">
            {related.map((b) => (
              <button key={b.title} className="rp-item" onClick={() => onOpen(b.title)}>
                <div className="rp-t">{b.title}</div>
                {b.summary && <div className="rp-s">{b.summary}</div>}
              </button>
            ))}
          </div>
        </div>
      )}

      {outline.length > 0 && (
        <div className="rp-sec">
          <div className="rp-head">{t("right.outline")}</div>
          <div className="rp-outline">
            {outline.map((h) => (
              <a
                key={h.id}
                className={`ol l${h.level}`}
                href={`#${h.id}`}
                onClick={(e) => {
                  e.preventDefault();
                  document.getElementById(h.id)?.scrollIntoView({ behavior: "smooth", block: "start" });
                }}
              >
                {h.text}
              </a>
            ))}
          </div>
        </div>
      )}
    </aside>
  );
}
