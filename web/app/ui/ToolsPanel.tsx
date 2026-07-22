"use client";
import { useState } from "react";
import { useLang } from "./LangProvider";

const TOOLS = [
  { action: "crawl", k: "crawl", primary: true },
  { action: "prune-links", k: "prune", primary: true },
  { action: "concepts", k: "concept", primary: false },
];

export function ToolsPanel() {
  const { t } = useLang();
  const [busy, setBusy] = useState("");
  const [result, setResult] = useState<any>(null);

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
        <div
          className={`notice ${result.ok ? "ok" : "err"}`}
          style={{ marginTop: 16, whiteSpace: "pre-wrap", fontFamily: "var(--mono)", fontSize: 12 }}
        >
          {(result.ok ? "✓ " : "⚠️ ") + (result.label || "")}
          {"\n"}
          {result.output || result.error || ""}
        </div>
      )}

      <p className="muted small" style={{ marginTop: 14 }}>
        {t("tools.footer")}
      </p>
    </>
  );
}
