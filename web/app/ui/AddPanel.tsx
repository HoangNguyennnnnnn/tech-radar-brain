"use client";
import { useEffect, useRef, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { useLang } from "./LangProvider";

type InboxItem = { title: string; name: string; path: string };

export function AddPanel({ vault }: { vault: VaultKey }) {
  const { t } = useLang();
  const [url, setUrl] = useState("");
  const [busy, setBusy] = useState<"" | "capture" | "upload" | "ingest" | "try">("");
  const [saved, setSaved] = useState<any>(null);
  const [ingested, setIngested] = useState<any>(null);
  const [err, setErr] = useState("");
  const [drag, setDrag] = useState(false);
  const fileInput = useRef<HTMLInputElement>(null);

  // "Ingest thử": nguồn thô có sẵn trong 00_Inbox → nạp lại 1 nguồn mà không cần capture mới.
  const [inbox, setInbox] = useState<InboxItem[]>([]);
  const [pick, setPick] = useState("");
  const [tried, setTried] = useState<any>(null);

  const loadInbox = async () => {
    const r = await api.inbox(vault);
    const items = r.items || [];
    setInbox(items);
    setPick((p) => (items.some((i) => i.path === p) ? p : items[0]?.path || ""));
  };
  useEffect(() => {
    loadInbox();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vault]);

  const reset = () => {
    setErr("");
    setSaved(null);
    setIngested(null);
  };

  const doCapture = async () => {
    if (!url.trim() || busy) return;
    setBusy("capture");
    reset();
    try {
      const r = await api.capture(vault, url.trim());
      if (r.error) setErr(r.error);
      else setSaved(r);
    } catch (e: any) {
      setErr(e.message || String(e));
    } finally {
      setBusy("");
    }
  };

  const doUpload = async (file: File) => {
    if (!file || busy) return;
    setBusy("upload");
    reset();
    try {
      const r = await api.upload(vault, file);
      if (r.error) setErr(r.error);
      else setSaved(r);
    } catch (e: any) {
      setErr(e.message || String(e));
    } finally {
      setBusy("");
    }
  };

  const doIngest = async () => {
    if (!saved?.saved_path || busy) return;
    setBusy("ingest");
    setErr("");
    try {
      const r = await api.ingest(vault, saved.saved_path);
      if (r.error) setErr(r.error);
      else setIngested(r);
    } catch (e: any) {
      setErr(e.message || String(e));
    } finally {
      setBusy("");
    }
  };

  const doTryIngest = async () => {
    if (!pick || busy) return;
    setBusy("try");
    setErr("");
    setTried(null);
    try {
      const r = await api.ingest(vault, pick);
      if (r.error) setErr(r.error);
      else setTried(r);
    } catch (e: any) {
      setErr(e.message || String(e));
    } finally {
      setBusy("");
    }
  };

  return (
    <>
      <div className="card pad">
        <label className="muted small">{t("add.urlLabel")}</label>
        <div className="row" style={{ marginTop: 8 }}>
          <input
            className="grow"
            type="url"
            placeholder="https://…"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter") doCapture();
            }}
          />
          <button className="btn btn-primary" onClick={doCapture} disabled={!!busy || !url.trim()}>
            {busy === "capture" ? (
              <>
                <span className="spinner" /> {t("add.fetching")}
              </>
            ) : (
              t("add.saveLink")
            )}
          </button>
        </div>

        <div className="or">{t("add.or")}</div>

        <label className="muted small">{t("add.fileLabel")}</label>
        <div
          className={`dropzone${drag ? " on" : ""}`}
          role="button"
          tabIndex={0}
          onClick={() => fileInput.current?.click()}
          onKeyDown={(e) => {
            if (e.key === "Enter" || e.key === " ") fileInput.current?.click();
          }}
          onDragOver={(e) => {
            e.preventDefault();
            setDrag(true);
          }}
          onDragLeave={() => setDrag(false)}
          onDrop={(e) => {
            e.preventDefault();
            setDrag(false);
            const f = e.dataTransfer.files?.[0];
            if (f) doUpload(f);
          }}
        >
          {busy === "upload" ? (
            <span>
              <span className="spinner" /> {t("add.processing")}
            </span>
          ) : (
            <>
              <b>{t("add.drop")}</b> {t("add.dropClick")}
              <span className="hint">.pdf · .docx · .xlsx · .pptx · .md · .txt · .csv · .json … (≤ 25MB)</span>
            </>
          )}
          <input
            ref={fileInput}
            type="file"
            hidden
            onChange={(e) => {
              const f = e.target.files?.[0];
              if (f) doUpload(f);
              e.target.value = "";
            }}
          />
        </div>

        <p className="muted small" style={{ marginTop: 12 }}>
          {t("add.note")}
        </p>
      </div>

      <div className="card pad" style={{ marginTop: 16 }}>
        <label className="muted small">🧪 {t("add.tryLabel")}</label>
        <div className="row" style={{ marginTop: 8 }}>
          <select
            className="grow"
            value={pick}
            onChange={(e) => {
              setPick(e.target.value);
              setTried(null);
            }}
            disabled={!!busy || inbox.length === 0}
          >
            {inbox.length === 0 && <option value="">{t("add.tryEmpty")}</option>}
            {inbox.map((it) => (
              <option key={it.path} value={it.path}>
                {it.title}
              </option>
            ))}
          </select>
          <button className="btn" onClick={loadInbox} disabled={!!busy} title={t("add.tryRefresh")}>
            ↻
          </button>
          <button className="btn btn-primary" onClick={doTryIngest} disabled={!!busy || !pick}>
            {busy === "try" ? (
              <>
                <span className="spinner" /> {t("add.ingesting")}
              </>
            ) : (
              t("add.tryIngest")
            )}
          </button>
        </div>
        <p className="muted small" style={{ marginTop: 10 }}>
          {t("add.tryHint")}
        </p>
        {tried && (
          <div className="notice ok" style={{ marginTop: 12 }}>
            {t("add.ingested")}
            {tried.title ? (
              <>
                {" "}
                <b>{tried.title}</b>
              </>
            ) : null}
          </div>
        )}
      </div>

      {err && (
        <div className="notice err" style={{ marginTop: 16 }}>
          ⚠️ {err}
        </div>
      )}

      {saved && (
        <div className="card pad" style={{ marginTop: 16 }}>
          <div className="notice ok">
            {t("add.saved")} <b>{saved.title || saved.saved_path}</b>
          </div>
          <div className="row" style={{ marginTop: 14 }}>
            <button className="btn btn-primary" onClick={doIngest} disabled={!!busy}>
              {busy === "ingest" ? (
                <>
                  <span className="spinner" /> {t("add.ingesting")}
                </>
              ) : (
                t("add.ingest")
              )}
            </button>
            <span className="muted small">{t("add.ingestHint")}</span>
          </div>
          {ingested && (
            <div className="notice ok" style={{ marginTop: 14 }}>
              {t("add.ingested")}
            </div>
          )}
        </div>
      )}
    </>
  );
}
