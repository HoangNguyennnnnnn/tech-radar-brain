"use client";
import { useEffect, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { Icon } from "./icons";
import { useLang } from "./LangProvider";

export function StatusPanel({ vault }: { vault: VaultKey }) {
  const { t } = useLang();
  const [s, setS] = useState<any>(null);
  const [lint, setLint] = useState<any>(null);
  const [linting, setLinting] = useState(false);

  useEffect(() => {
    setLint(null);
    setS(null);
    (async () => setS(await api.status(vault)))();
  }, [vault]);

  const runLint = async () => {
    setLinting(true);
    const r = await api.status(vault, true);
    setS(r);
    setLint(r.lint || null);
    setLinting(false);
  };

  if (!s)
    return (
      <div className="muted">
        <span className="spinner" /> {t("common.loading")}
      </div>
    );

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
        <button className="btn" onClick={runLint} disabled={linting}>
          {linting ? (
            <>
              <span className="spinner" /> {t("status.linting")}
            </>
          ) : (
            t("status.lint")
          )}
        </button>
      </div>

      {s.lintError && (
        <div className="notice err" style={{ marginTop: 16 }}>
          ⚠️ {s.lintError}
        </div>
      )}

      {lint && (
        <div className="stats" style={{ marginTop: 16 }}>
          <div className="stat">
            <div className="n" style={{ color: lint.broken_links ? "var(--bad)" : "var(--good)" }}>
              {lint.broken_links}
            </div>
            <div className="l">{t("status.broken")}</div>
          </div>
          <div className="stat">
            <div className="n">{lint.orphans}</div>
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
      )}
    </>
  );
}
