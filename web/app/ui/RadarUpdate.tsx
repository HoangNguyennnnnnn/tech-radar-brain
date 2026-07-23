"use client";
import { useState } from "react";
import { api } from "@/lib/api";
import { useLang } from "./LangProvider";

// Nút "Cập nhật radar": crawl (hút tin mới) + notes (LLM gom tin thô → trang chủ đề). Đặt ở
// Home khi đang xem kho Radar. Bước notes chính là mảnh biến 00_Inbox (raw) thành trang wiki.
export function RadarUpdate({ onDone, compact }: { onDone?: () => void; compact?: boolean }) {
  const { t } = useLang();
  const [busy, setBusy] = useState(false);
  const [res, setRes] = useState<Awaited<ReturnType<typeof api.radarUpdate>> | null>(null);

  const run = async () => {
    if (busy) return;
    setBusy(true);
    setRes(null);
    try {
      const r = await api.radarUpdate();
      setRes(r);
      if (r.ok) onDone?.();
    } catch (e: any) {
      setRes({ ok: false, error: e?.message || String(e) });
    } finally {
      setBusy(false);
    }
  };

  return (
    <>
      <button className={`btn btn-primary${compact ? " small" : ""}`} onClick={run} disabled={busy}>
        {busy ? (
          <>
            <span className="spinner" /> {t("radar.updating")}
          </>
        ) : (
          <>🔄 {t("radar.update")}</>
        )}
      </button>
      {busy && (
        <p className="muted small" style={{ marginTop: 8 }}>
          {t("radar.updatingHint")}
        </p>
      )}
      {res && !busy && (
        <div className={`notice ${res.ok ? "ok" : "err"}`} style={{ marginTop: 12 }}>
          {res.ok ? (
            <>
              ✓ {t("radar.done", {
                items: res.newItems ?? 0,
                notes: res.notes ?? 0,
                updated: res.updated ?? 0,
              })}
              {res.archived ? ` · ${res.archived} ${t("radar.archived")}` : ""}
              {res.titles && res.titles.length > 0 && (
                <div style={{ marginTop: 6, fontSize: 13, lineHeight: 1.5 }}>
                  {res.titles.slice(0, 8).join(" · ")}
                </div>
              )}
            </>
          ) : (
            <>⚠️ {res.error || t("radar.failed")}</>
          )}
        </div>
      )}
    </>
  );
}
