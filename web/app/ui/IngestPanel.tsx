"use client";
import { useEffect, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { useLang } from "./LangProvider";

type InboxItem = { title: string; name: string; path: string; ingested?: boolean };
type Row = { state?: "busy" | "ok" | "err"; msg?: string };

// Panel "Nạp wiki" ĐỘC LẬP: liệt kê nguồn thô trong 00_Inbox → nạp thành trang wiki. Đánh dấu
// "Đã nạp" (theo ledger) + lọc + "Nạp tất cả". Luôn bật verify (auto) → không mất thông tin.
export function IngestPanel({ vault, onOpen }: { vault: VaultKey; onOpen?: (t: string) => void }) {
  const { t } = useLang();
  const [inbox, setInbox] = useState<InboxItem[]>([]);
  const [rows, setRows] = useState<Record<string, Row>>({});
  const [loading, setLoading] = useState(true);
  const [hideDone, setHideDone] = useState(false);
  const [anyBusy, setAnyBusy] = useState(false);
  const [total, setTotal] = useState(0);     // TỔNG nguồn thô (server, khớp status.inboxCount)
  const [pending, setPending] = useState(0); // số CHƯA nạp (server, toàn bộ — kể cả ngoài danh sách hiện)

  const load = async () => {
    setLoading(true);
    const r = await api.inbox(vault);
    setInbox(r.items || []);
    setTotal(r.total ?? (r.items || []).length);
    setPending(r.pending ?? 0);
    setRows({});
    setLoading(false);
  };
  useEffect(() => {
    load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vault]);

  // "Đã nạp" = ledger báo ingested HOẶC vừa nạp xong trong phiên này.
  const isDone = (it: InboxItem) => !!it.ingested || rows[it.path]?.state === "ok";
  const shown = hideDone ? inbox.filter((it) => !isDone(it)) : inbox;
  const pendingLoaded = inbox.filter((it) => !isDone(it));   // trong DANH SÁCH hiện (để nút "Nạp tất cả")
  const doneCount = Math.max(0, total - pending);            // đã nạp trên TOÀN BỘ (server truth)

  const ingestOne = async (it: InboxItem) => {
    setRows((r) => ({ ...r, [it.path]: { state: "busy" } }));
    try {
      const res = await api.ingest(vault, it.path); // verify auto-bật (không mất thông tin)
      if (res.error) {
        setRows((r) => ({ ...r, [it.path]: { state: "err", msg: res.error } }));
        return false;
      }
      setRows((r) => ({ ...r, [it.path]: { state: "ok", msg: res.title || it.title } }));
      if (!it.ingested) setPending((p) => Math.max(0, p - 1)); // cập nhật đếm ngay (khỏi reload)
      return true;
    } catch (e: any) {
      setRows((r) => ({ ...r, [it.path]: { state: "err", msg: e?.message || String(e) } }));
      return false;
    }
  };

  const ingest = async (it: InboxItem) => {
    if (anyBusy) return;
    setAnyBusy(true);
    await ingestOne(it);
    setAnyBusy(false);
  };

  const ingestAll = async () => {
    if (anyBusy) return;
    setAnyBusy(true);
    for (const it of inbox) {
      if (!isDone(it) && rows[it.path]?.state !== "ok") await ingestOne(it); // tuần tự → không dội LLM
    }
    setAnyBusy(false);
  };

  return (
    <>
      <div className="card pad">
        <p className="muted small" style={{ marginTop: 0, lineHeight: 1.6 }}>
          {t("ingest.intro")}
        </p>
        <p className="muted small" style={{ margin: "8px 0 0" }}>
          🛡️ {t("ingest.autoVerify")}
        </p>
      </div>

      <div className="row ingest-toolbar">
        <span className="muted small ob-label">
          {t("ingest.stats", { done: doneCount, n: total })}
        </span>
        <div style={{ flex: 1 }} />
        <label className="ingest-filter">
          <input type="checkbox" checked={hideDone} onChange={(e) => setHideDone(e.target.checked)} />
          {t("ingest.hideDone")}
        </label>
        <button className="btn small" onClick={load} disabled={anyBusy}>
          ↻ {t("ingest.refresh")}
        </button>
        <button
          className="btn btn-primary small"
          onClick={ingestAll}
          disabled={anyBusy || pendingLoaded.length === 0}
        >
          {anyBusy ? <span className="spinner" /> : "⚡"} {t("ingest.all", { n: pendingLoaded.length })}
        </button>
      </div>
      {!loading && inbox.length < total && (
        <p className="muted small" style={{ margin: "0 4px 8px" }}>
          {t("ingest.capped", { shown: inbox.length, total })}
        </p>
      )}

      {loading ? (
        <div className="muted">
          <span className="spinner" /> {t("common.loading")}
        </div>
      ) : shown.length === 0 ? (
        <div className="notice">{inbox.length === 0 ? t("ingest.empty") : t("ingest.allDone")}</div>
      ) : (
        <div className="list">
          {shown.map((it) => {
            const row = rows[it.path] || {};
            const done = isDone(it);
            return (
              <div key={it.path} className={`ingest-item${done ? " is-done" : ""}`}>
                <div className="ingest-item-main">
                  <div className="t">
                    {done && <span className="pill status-ok">✓ {t("ingest.done")}</span>} {it.title}
                  </div>
                  <div className="muted small">{it.name}</div>
                </div>
                {row.state === "err" ? (
                  <span className="notice err ingest-done">⚠️ {row.msg}</span>
                ) : row.state === "ok" ? (
                  <button
                    className="notice ok ingest-done"
                    onClick={() => onOpen?.(row.msg || it.title)}
                    title={t("ingest.openPage")}
                  >
                    ✓ {t("ingest.doneOpen")}
                  </button>
                ) : (
                  <button
                    className={`btn small${done ? "" : " btn-primary"}`}
                    onClick={() => ingest(it)}
                    disabled={anyBusy}
                  >
                    {row.state === "busy" ? (
                      <>
                        <span className="spinner" /> {t("ingest.running")}
                      </>
                    ) : done ? (
                      t("ingest.reingest")
                    ) : (
                      t("ingest.run")
                    )}
                  </button>
                )}
              </div>
            );
          })}
        </div>
      )}
    </>
  );
}
