"use client";
import { useEffect, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { Icon } from "./icons";
import { useLang } from "./LangProvider";

export function StatusPanel({
  vault,
  onOpen,
}: {
  vault: VaultKey;
  onOpen?: (t: string) => void;
}) {
  const { t } = useLang();
  const [s, setS] = useState<any>(null);
  const [lint, setLint] = useState<any>(null);
  const [linting, setLinting] = useState(false);
  const [relinking, setRelinking] = useState(false);
  const [fixing, setFixing] = useState(false);
  const [msg, setMsg] = useState("");

  useEffect(() => {
    setLint(null);
    setS(null);
    setMsg("");
    (async () => setS(await api.status(vault)))();
  }, [vault]);

  const runLint = async () => {
    setLinting(true);
    setMsg("");
    const r = await api.status(vault, true);
    setS(r);
    setLint(r.lint || null);
    setLinting(false);
  };

  const relink = async () => {
    setRelinking(true);
    setMsg("");
    try {
      const r = await fetch("/api/tools", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ action: "autolink", vault }),
      }).then((x) => x.json());
      setMsg(r.error ? "⚠️ " + r.error : t("status.linkResult", { n: r.links ?? 0 }));
      await runLint(); // cập nhật lại orphan sau khi nối
    } catch (e: any) {
      setMsg("⚠️ " + (e.message || String(e)));
    } finally {
      setRelinking(false);
    }
  };

  const fixLinks = async () => {
    setFixing(true);
    setMsg("");
    try {
      const r = await api.fixLinks(vault);
      setMsg(r.error ? "⚠️ " + r.error : t("status.fixLinksResult", { n: r.unlinked ?? 0 }));
      await runLint(); // cập nhật lại số link gãy
    } catch (e: any) {
      setMsg("⚠️ " + (e.message || String(e)));
    } finally {
      setFixing(false);
    }
  };

  if (!s)
    return (
      <div className="muted">
        <span className="spinner" /> {t("common.loading")}
      </div>
    );

  const list = (titleKey: string, items?: string[]) =>
    Array.isArray(items) && items.length > 0 ? (
      <div className="lint-sec">
        <div className="lint-head">{t(titleKey)}</div>
        <div className="lint-list">
          {items.map((it) => {
            // broken có dạng "Trang → [[target]]" → tách phần tên trang để mở.
            const name = it.split(" → ")[0];
            return (
              <button key={it} className="lint-item" onClick={() => onOpen?.(name)}>
                {it}
              </button>
            );
          })}
        </div>
      </div>
    ) : null;

  return (
    <>
      <div className="stats">
        <div className="stat">
          <div className="n">{s.wikiCount}</div>
          <div className="l">
            {t("status.wiki", { vault: vault === "radar" ? t("vault.radar") : t("vault.personal") })}
          </div>
        </div>
        <div className="stat">
          <div className="n">{s.inboxCount}</div>
          <div className="l">{t("status.inbox")}</div>
        </div>
        <div className="stat">
          <div className="n">{s.radarCount}</div>
          <div className="l">{t("status.radar")}</div>
        </div>
      </div>

      <div className="row" style={{ marginTop: 18 }}>
        {s.obsidian && (
          <a className="btn" href={s.obsidian}>
            <Icon.obsidian width={15} height={15} /> {t("status.openObsidian")}
          </a>
        )}
        <button className="btn" onClick={runLint} disabled={linting || relinking}>
          {linting ? (
            <>
              <span className="spinner" /> {t("status.linting")}
            </>
          ) : (
            t("status.lint")
          )}
        </button>
        <button className="btn btn-primary" onClick={relink} disabled={relinking || linting}>
          {relinking ? (
            <>
              <span className="spinner" /> {t("status.autolinking")}
            </>
          ) : (
            t("status.autolink")
          )}
        </button>
        {lint && lint.broken_links > 0 && (
          <button className="btn" onClick={fixLinks} disabled={fixing || linting || relinking}>
            {fixing ? (
              <>
                <span className="spinner" /> {t("status.fixingLinks")}
              </>
            ) : (
              t("status.fixLinks")
            )}
          </button>
        )}
      </div>

      {msg && <div className="notice ok" style={{ marginTop: 14 }}>{msg}</div>}
      {s.lintError && <div className="notice err" style={{ marginTop: 16 }}>⚠️ {s.lintError}</div>}

      {lint && (
        <>
          <div className="stats" style={{ marginTop: 16 }}>
            <div className="stat">
              <div className="n" style={{ color: lint.broken_links ? "var(--bad)" : "var(--good)" }}>
                {lint.broken_links}
              </div>
              <div className="l">{t("status.broken")}</div>
            </div>
            <div className="stat">
              <div className="n" style={{ color: lint.orphans ? "var(--warn)" : "var(--good)" }}>
                {lint.orphans}
              </div>
              <div className="l">{t("status.orphan")}</div>
            </div>
            <div className="stat">
              <div className="n">{lint.stale}</div>
              <div className="l">{t("status.stale")}</div>
            </div>
            <div className="stat">
              <div className="n" style={{ color: lint.contradictions ? "var(--warn)" : undefined }}>
                {lint.contradictions ?? 0}
              </div>
              <div className="l">{t("status.contradiction")}</div>
            </div>
          </div>

          {lint.orphans > 0 && (
            <p className="muted small" style={{ marginTop: 14, lineHeight: 1.6 }}>
              {t("status.orphanHelp")}
            </p>
          )}
          {list("status.brokenList", lint.broken_list)}
          {list("status.orphanList", lint.orphan_list)}
          {list("status.staleList", lint.stale_list)}
        </>
      )}
    </>
  );
}
