"use client";
import { useEffect, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { useLang } from "./LangProvider";

export function AskPanel({ vault }: { vault: VaultKey }) {
  const { t } = useLang();
  const [q, setQ] = useState("");
  const [loading, setLoading] = useState(false);
  const [res, setRes] = useState<any>(null);
  const [err, setErr] = useState("");
  const [history, setHistory] = useState<string[]>([]);

  useEffect(() => {
    try {
      setHistory(JSON.parse(localStorage.getItem("sb-ask-history") || "[]"));
    } catch {
      /* ignore */
    }
  }, []);

  const ask = async () => {
    if (!q.trim() || loading) return;
    setLoading(true);
    setErr("");
    setRes(null);
    const question = q.trim();
    // 2 PHA: search (~1s) hiện NGUỒN NGAY trong khi Gemini viết câu trả lời (~15-25s) —
    // hết cảm giác "đơ" khi chờ LLM.
    api
      .search(vault, question)
      .then((s) => {
        if (s?.results?.length) {
          setRes((prev: any) =>
            prev?.answerHtml
              ? prev
              : { pages: s.results.map((r: any) => ({ title: r.title, snippet: r.snippet })),
                  preliminary: true },
          );
        }
      })
      .catch(() => {});
    try {
      const r = await api.ask(vault, question);
      if (r.error) setErr(r.error);
      else {
        setRes(r);
        const next = [question, ...history.filter((h) => h !== question)].slice(0, 8);
        setHistory(next);
        try {
          localStorage.setItem("sb-ask-history", JSON.stringify(next));
        } catch {
          /* ignore */
        }
      }
    } catch (e: any) {
      setErr(e.message || String(e));
    } finally {
      setLoading(false);
    }
  };

  const examples =
    vault === "radar"
      ? ["Gần đây có repo/paper gì hay?", "Xu hướng tối ưu hoá mô hình AI?"]
      : ["GraphRAG khác RAG thường ở đâu?", "A-MEM là gì?", "So sánh Mem0 và A-MEM"];

  return (
    <>
      <div className="card pad">
        <textarea
          rows={3}
          value={q}
          placeholder={t("ask.placeholder")}
          onChange={(e) => setQ(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) ask();
          }}
        />
        <div className="row" style={{ marginTop: 12 }}>
          <button className="btn btn-primary" onClick={ask} disabled={loading}>
            {loading ? (
              <>
                <span className="spinner" /> {t("ask.loading")}
              </>
            ) : (
              t("ask.button")
            )}
          </button>
          <span className="muted small">
            {t("ask.hint", { vault: vault === "radar" ? t("vault.radar") : t("vault.personal") })}
          </span>
        </div>
        <div className="row" style={{ marginTop: 12 }}>
          {examples.map((ex) => (
            <button key={ex} className="pill" style={{ cursor: "pointer" }} onClick={() => setQ(ex)}>
              {ex}
            </button>
          ))}
        </div>
        {history.length > 0 && (
          <div className="row" style={{ marginTop: 10, alignItems: "baseline" }}>
            <span className="muted small">{t("ask.recent")}</span>
            {history.map((h) => (
              <button
                key={h}
                className="pill"
                style={{ cursor: "pointer" }}
                title={h}
                onClick={() => setQ(h)}
              >
                {h.length > 42 ? h.slice(0, 42) + "…" : h}
              </button>
            ))}
          </div>
        )}
      </div>

      {err && (
        <div className="notice err" style={{ marginTop: 16 }}>
          ⚠️ {err}
        </div>
      )}

      {res && (
        <div style={{ marginTop: 16 }}>
          {res.answerHtml ? (
            <div className="card pad">
              {res.mode && (
                <span className="pill" style={{ marginBottom: 10, display: "inline-block" }}>
                  {t("ask.mode")}: {res.mode}
                </span>
              )}
              <div className="prose" dangerouslySetInnerHTML={{ __html: res.answerHtml }} />
            </div>
          ) : res.preliminary ? (
            <div className="notice">
              <span className="spinner" /> {t("ask.loading")}
            </div>
          ) : (
            <div className="notice">
              {t("ask.noAnswer")}
              {res.error && (
                <div className="small muted" style={{ marginTop: 6 }}>
                  {t("ask.detail")} {res.error}
                </div>
              )}
            </div>
          )}

          {Array.isArray(res.pages) && res.pages.length > 0 && (
            <div style={{ marginTop: 14 }}>
              <div className="muted small" style={{ marginBottom: 8, letterSpacing: "0.06em" }}>
                {t("ask.sources")} ({res.pages.length})
              </div>
              <div className="list">
                {res.pages.map((p: any) => (
                  <div key={p.title} className="item" style={{ cursor: "default" }}>
                    <div className="t">
                      {p.title}
                      {p.coverage && <span className="pill">{p.coverage}</span>}
                    </div>
                    {p.snippet && <div className="s">{p.snippet}</div>}
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </>
  );
}
