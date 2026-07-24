"use client";
import { useState } from "react";
import { useLang } from "./LangProvider";

const TOOLS = [
  { action: "crawl", k: "crawl", primary: true },
  { action: "prune-links", k: "prune", primary: true },
  { action: "concepts", k: "concept", primary: false },
];

export function ToolsPanel({
  result,
  setResult,
}: {
  /** Lift lên App để quay lại Bảo trì vẫn còn output lần chạy. */
  result: any;
  setResult: (v: any) => void;
}) {
  const { t } = useLang();
  const [busy, setBusy] = useState("");

  const run = async (action: string) => {
    setBusy(action);
    setResult(null);
    try {
      const r = await fetch("/api/tools", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ action }),
      });
      setResult(await r.json());
    } catch (e: any) {
      setResult({ ok: false, output: e.message || String(e) });
    } finally {
      setBusy("");
    }
  };

  return (
    <>
      <div className="grid">
        {TOOLS.map((tool) => (
          <div key={tool.action} className="card pad">
            <b style={{ fontSize: 15 }}>{t(`tools.${tool.k}.t`)}</b>
            <p className="muted small" style={{ margin: "6px 0 12px", lineHeight: 1.5 }}>
              {t(`tools.${tool.k}.d`)}
            </p>
            <button
              className={`btn ${tool.primary ? "btn-primary" : ""}`}
              onClick={() => run(tool.action)}
              disabled={!!busy}
            >
              {busy === tool.action ? (
                <>
                  <span className="spinner" /> {t("tools.running")}
                </>
              ) : (
                t("tools.run")
              )}
            </button>
          </div>
        ))}
      </div>

      {result && (
        <div className="notice" style={{ marginTop: 16 }}>
          <div className={result.ok ? "" : "muted"} style={{ marginBottom: result.items?.length ? 10 : 0 }}>
            {(result.ok ? "✓ " : "⚠️ ") + (result.label || "")}
            {result.count != null ? ` — ${result.count} ${t("tools.newItems")}` : ""}
            {result.links != null ? ` — ${result.links} link` : ""}
            {result.error ? " — " + result.error : ""}
            {result.output ? (
              <div style={{ whiteSpace: "pre-wrap", fontFamily: "var(--mono)", fontSize: 12, marginTop: 6 }}>
                {result.output}
              </div>
            ) : null}
          </div>

          {Array.isArray(result.items) && result.items.length > 0 && (
            <div className="crawl-list">
              {result.items.map((it: any, i: number) => (
                <div key={i} className="crawl-item">
                  <span className="crawl-t">{it.title}</span>
                  {it.url && (
                    <a className="crawl-link" href={it.url} target="_blank" rel="noreferrer">
                      {t("tools.readDetail")} →
                    </a>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      <p className="muted small" style={{ marginTop: 14 }}>
        {t("tools.footer")}
      </p>
    </>
  );
}
