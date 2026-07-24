"use client";
import { useEffect, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { useLang } from "./LangProvider";

type InboxItem = { title: string; name: string; path: string };
type Row = { state?: "busy" | "ok" | "err"; msg?: string };

// Panel "Nạp wiki" ĐỘC LẬP: liệt kê nguồn thô trong 00_Inbox → bấm từng cái để LLM tổng hợp
// thành trang wiki. Tách khỏi luồng "Thêm nguồn" cho dễ dùng. Toggle verify = chống mất thông tin.
export function IngestPanel({ vault, onOpen }: { vault: VaultKey; onOpen?: (t: string) => void }) {
  const { t } = useLang();
  const [inbox, setInbox] = useState<InboxItem[]>([]);
  const [rows, setRows] = useState<Record<string, Row>>({});
  const [loading, setLoading] = useState(true);
  const [verify, setVerify] = useState(false);
  const [anyBusy, setAnyBusy] = useState(false);

  const load = async () => {
    setLoading(true);
    const r = await api.inbox(vault);
    setInbox(r.items || []);
    setLoading(false);
  };
  useEffect(() => {
    load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vault]);

  const ingest = async (it: InboxItem) => {
    if (anyBusy) return;
    setAnyBusy(true);
    setRows((r) => ({ ...r, [it.path]: { state: "busy" } }));
    try {
      const res = await api.ingest(vault, it.path, verify);
      if (res.error)
        setRows((r) => ({ ...r, [it.path]: { state: "err", msg: res.error } }));
      else
        setRows((r) => ({
          ...r,
          [it.path]: { state: "ok", msg: res.title || it.title },
        }));
    } catch (e: any) {
      setRows((r) => ({ ...r, [it.path]: { state: "err", msg: e?.message || String(e) } }));
    } finally {
      setAnyBusy(false);
    }
  };

  return (
    <>
      <div className="card pad">
        <p className="muted small" style={{ marginTop: 0, lineHeight: 1.6 }}>
          {t("ingest.intro")}
        </p>
        <label className="ingest-verify" title={t("ingest.verifyHint")}>
          <input type="checkbox" checked={verify} onChange={(e) => setVerify(e.target.checked)} />
          🛡️ {t("ingest.verify")}
        </label>
        <p className="muted small" style={{ margin: "8px 0 0" }}>
          {t("ingest.noLoss")}
        </p>
      </div>

      <div className="row" style={{ justifyContent: "space-between", margin: "16px 4px 8px" }}>
        <span className="muted small ob-label">{t("ingest.sources", { n: inbox.length })}</span>
        <button className="btn small" onClick={load} disabled={anyBusy}>
          ↻ {t("ingest.refresh")}
        </button>
      </div>

      {loading ? (
        <div className="muted">
          <span className="spinner" /> {t("common.loading")}
        </div>
      ) : inbox.length === 0 ? (
        <div className="notice">{t("ingest.empty")}</div>
      ) : (
        <div className="list">
          {inbox.map((it) => {
            const row = rows[it.path] || {};
            return (
              <div key={it.path} className="ingest-item">
                <div className="ingest-item-main">
                  <div className="t">{it.title}</div>
                  <div className="muted small">{it.name}</div>
                </div>
                {row.state === "ok" ? (
                  <button
                    className="notice ok ingest-done"
                    onClick={() => onOpen?.(row.msg || it.title)}
                    title={t("ingest.openPage")}
                  >
                    ✓ {t("ingest.doneOpen")}
                  </button>
                ) : row.state === "err" ? (
                  <span className="notice err ingest-done">⚠️ {row.msg}</span>
                ) : (
                  <button className="btn btn-primary small" onClick={() => ingest(it)} disabled={anyBusy}>
                    {row.state === "busy" ? (
                      <>
                        <span className="spinner" /> {t("ingest.running")}
                      </>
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
