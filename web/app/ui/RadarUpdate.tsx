"use client";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { useLang } from "./LangProvider";

// Radar control: "Cập nhật" (crawl + notes LLM → trang chủ đề) + "Tạm dừng" (tiết kiệm token).
// Khi tạm dừng: nút cập nhật ẩn, nightly bỏ bước LLM (đọc marker _meta/.radar_paused).
export function RadarUpdate({ onDone, compact }: { onDone?: () => void; compact?: boolean }) {
  const { t } = useLang();
  const [busy, setBusy] = useState(false);
  const [paused, setPaused] = useState<boolean | null>(null);
  const [res, setRes] = useState<Awaited<ReturnType<typeof api.radarUpdate>> | null>(null);

  useEffect(() => {
    // .catch: worker chết/route cũ → đừng để unhandled rejection; coi như chưa dừng.
    api.radarPause().then((r) => setPaused(!!r.paused)).catch(() => setPaused(false));
  }, []);

  const run = async () => {
    if (busy) return;
    setBusy(true);
    setRes(null);
    try {
      const r = await api.radarUpdate();
      setRes(r);
      if (r.paused) setPaused(true);
      if (r.ok) onDone?.();
    } catch (e: any) {
      setRes({ ok: false, error: e?.message || String(e) });
    } finally {
      setBusy(false);
    }
  };

  const togglePause = async () => {
    if (busy) return;
    setBusy(true);
    setRes(null);
    try {
      const r = await api.radarPause(!paused);
      if (r.error) setRes({ ok: false, error: r.error });
      else setPaused(!!r.paused);
    } catch (e: any) {
      // 1 thông báo gọn thay vì lỗi tùm lum (thường do worker chưa restart sau khi đổi code).
      setRes({ ok: false, error: (e?.message || String(e)) + " — thử tắt/mở lại web (npm run dev)." });
    } finally {
      setBusy(false);
    }
  };

  const btnCls = `btn btn-primary${compact ? " small" : ""}`;

  return (
    <>
      {paused ? (
        <div className="radar-paused">
          <span>⏸ {t("radar.pausedNote")}</span>
          <button className={`btn${compact ? " small" : ""}`} onClick={togglePause} disabled={busy}>
            {busy ? <span className="spinner" /> : <>▶ {t("radar.resume")}</>}
          </button>
        </div>
      ) : (
        <div className="row" style={{ gap: 10, alignItems: "center" }}>
          <button className={btnCls} onClick={run} disabled={busy}>
            {busy ? (
              <>
                <span className="spinner" /> {t("radar.updating")}
              </>
            ) : (
              <>🔄 {t("radar.update")}</>
            )}
          </button>
          <button className="link-muted" onClick={togglePause} disabled={busy} title={t("radar.pauseHint")}>
            ⏸ {t("radar.pause")}
          </button>
        </div>
      )}
      {busy && !paused && (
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
            <>⚠️ {res.error === "paused" ? t("radar.pausedNote") : res.error || t("radar.failed")}</>
          )}
        </div>
      )}
    </>
  );
}
