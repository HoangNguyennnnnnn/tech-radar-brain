"use client";
import { useState } from "react";
import { api } from "@/lib/api";
import { useLang } from "./LangProvider";
import { Icon } from "./icons";

// Nút Commit + Push từ web (không cần terminal): add → commit → pull --rebase → push.
export function SyncButton() {
  const { t } = useLang();
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<{ ok: boolean; text: string } | null>(null);

  const run = async () => {
    if (busy) return;
    setBusy(true);
    setMsg(null);
    try {
      const r = await api.sync();
      if (r.ok) setMsg({ ok: true, text: r.committed ? t("sync.done") : t("sync.nochange") });
      else if (r.error === "conflict") setMsg({ ok: false, text: t("sync.conflict") });
      else setMsg({ ok: false, text: r.detail || r.error || t("sync.fail") });
    } catch (e: any) {
      setMsg({ ok: false, text: e?.message || String(e) });
    } finally {
      setBusy(false);
      setTimeout(() => setMsg(null), 5000);
    }
  };

  return (
    <div className="syncwrap">
      <button className="iconbtn" onClick={run} disabled={busy} title={t("sync.title")}>
        {busy ? <span className="spinner" /> : <Icon.sync />}
      </button>
      {msg && <span className={`sync-msg ${msg.ok ? "ok" : "err"}`}>{msg.text}</span>}
    </div>
  );
}
