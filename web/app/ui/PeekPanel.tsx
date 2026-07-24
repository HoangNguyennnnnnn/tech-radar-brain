"use client";
import { useEffect, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { useLang } from "./LangProvider";

// Slide-over: bấm [[link]] trong chat → xem NHANH trang đó ngay bên phải, không rời hội thoại.
export function PeekPanel({
  vault,
  title,
  onClose,
  onNavigate,
  onOpenFull,
}: {
  vault: VaultKey;
  title: string;
  onClose: () => void;
  onNavigate: (t: string) => void;
  onOpenFull: (t: string) => void;
}) {
  const { t } = useLang();
  const [page, setPage] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let alive = true;
    setLoading(true);
    api
      .page(vault, title)
      .then((p) => {
        if (alive) {
          setPage(p);
          setLoading(false);
        }
      })
      .catch(() => alive && setLoading(false));
    return () => {
      alive = false;
    };
  }, [vault, title]);

  // Bấm [[link]] BÊN TRONG peek → peek tiếp trang khác (đi sâu mà không rời chat).
  const onBodyClick = (e: React.MouseEvent) => {
    const a = (e.target as HTMLElement).closest("a");
    if (!a) return;
    const href = a.getAttribute("href") || "";
    if (href.startsWith("wiki:")) {
      e.preventDefault();
      onNavigate(decodeURIComponent(href.slice(5)));
    }
  };

  return (
    <>
      <div className="peek-backdrop" onClick={onClose} />
      <aside className="peek">
        <div className="peek-head">
          <div className="peek-title" title={title}>
            {title}
          </div>
          <button className="btn small" onClick={() => onOpenFull(title)}>
            {t("peek.openFull")} ↗
          </button>
          <button className="modal-x" onClick={onClose} aria-label="Close">
            ✕
          </button>
        </div>
        <div className="peek-body" onClick={onBodyClick}>
          {loading ? (
            <div className="muted small">
              <span className="spinner" /> …
            </div>
          ) : page?.found ? (
            <>
              {page.fromStub && (
                <div className="notice" style={{ marginBottom: 10 }}>{t("reader.fromStub")}</div>
              )}
              <div className="prose" dangerouslySetInnerHTML={{ __html: page.html }} />
              {page.sourceUrl && (
                <a
                  className="btn small"
                  href={page.sourceUrl}
                  target="_blank"
                  rel="noreferrer"
                  style={{ marginTop: 14, display: "inline-block" }}
                >
                  {t("reader.source")} ↗
                </a>
              )}
            </>
          ) : (
            <div className="muted">{t("peek.notFound")}</div>
          )}
        </div>
      </aside>
    </>
  );
}
