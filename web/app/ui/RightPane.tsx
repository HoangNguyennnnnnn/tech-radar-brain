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
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let alive = true;
    setLoading(true);
    (async () => {
      const r = await api.backlinks(vault, title);
      if (alive) {
        setBacklinks(r.backlinks || []);
        setLoading(false);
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
        ) : backlinks.length === 0 ? (
          <div className="muted small">{t("right.noBacklinks")}</div>
        ) : (
          <div className="rp-list">
            {backlinks.map((b) => (
              <button key={b.title} className="rp-item" onClick={() => onOpen(b.title)}>
                <div className="rp-t">{b.title}</div>
                {b.summary && <div className="rp-s">{b.summary}</div>}
              </button>
            ))}
          </div>
        )}
      </div>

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
