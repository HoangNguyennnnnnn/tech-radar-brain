"use client";
import { useEffect, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { NEEDS_TITLE, NOTE_TYPES } from "@/lib/noteTypes";
import { useLang } from "./LangProvider";
import { AddPanel } from "./AddPanel";

export function QuickAdd({
  vault,
  start,
}: {
  vault: VaultKey;
  start?: { view?: "menu" | "add"; template?: string };
  onClose?: () => void;
}) {
  const { t } = useLang();
  const [view, setView] = useState<"menu" | "add" | "note">(start?.view || "menu");
  const [note, setNote] = useState<{ rel: string; title: string; body: string } | null>(null);
  const [busy, setBusy] = useState(false);
  const [saved, setSaved] = useState(false);
  const [err, setErr] = useState("");

  const createFrom = async (template: string) => {
    setBusy(true);
    setErr("");
    try {
      const title = NEEDS_TITLE.has(template)
        ? (window.prompt(t("quick.titlePrompt")) || "").trim()
        : "";
      const r = await api.newNote(vault, template, title);
      if (r.error) {
        setErr(r.error);
        return;
      }
      setNote({ rel: r.rel, title: r.title, body: r.body });
      setSaved(false);
      setView("note");
    } catch (e: any) {
      setErr(e?.message || String(e));
    } finally {
      setBusy(false);
    }
  };

  const saveNote = async () => {
    if (!note) return;
    setBusy(true);
    setErr("");
    setSaved(false);
    try {
      const r = await api.saveRaw(vault, note.rel, note.body);
      if (r.error) setErr(r.error);
      else setSaved(true);
    } catch (e: any) {
      setErr(e?.message || String(e));
    } finally {
      setBusy(false);
    }
  };

  // Mở từ sidebar với 1 loại cụ thể → tạo NGAY loại đó (bỏ bước chọn menu).
  useEffect(() => {
    if (start?.template) createFrom(start.template);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const obVault = vault === "radar" ? "radar-vault" : "vault";

  if (view === "add")
    return (
      <div>
        <button className="link-back" onClick={() => setView("menu")}>
          ← {t("quick.back")}
        </button>
        <AddPanel vault={vault} />
      </div>
    );

  if (view === "note" && note)
    return (
      <div className="quick-note">
        <button
          className="link-back"
          onClick={() => {
            setView("menu");
            setNote(null);
            setSaved(false);
          }}
        >
          ← {t("quick.back")}
        </button>
        <div className="muted small" style={{ margin: "6px 0 8px" }}>
          📄 {note.rel}
        </div>
        <textarea
          className="quick-textarea"
          value={note.body}
          onChange={(e) => {
            setNote({ ...note, body: e.target.value });
            setSaved(false);
          }}
        />
        {err && <div className="notice err">⚠️ {err}</div>}
        <div className="row" style={{ marginTop: 10, alignItems: "center" }}>
          <button className="btn btn-primary" onClick={saveNote} disabled={busy}>
            {busy ? <span className="spinner" /> : t("quick.save")}
          </button>
          {saved && (
            <span className="notice ok" style={{ padding: "4px 10px" }}>
              ✓ {t("quick.saved")}
            </span>
          )}
          <a
            className="btn"
            href={`obsidian://open?vault=${encodeURIComponent(obVault)}&file=${encodeURIComponent(
              note.rel.replace(/\.md$/, ""),
            )}`}
          >
            {t("quick.openObsidian")}
          </a>
        </div>
      </div>
    );

  return (
    <div className="quick-menu">
      <p className="muted small" style={{ marginTop: 0 }}>
        {t("quick.hint")}
      </p>
      {err && <div className="notice err">⚠️ {err}</div>}
      <div className="quick-grid">
        {NOTE_TYPES.map((tm) => (
          <button
            key={tm.key}
            className="quick-card"
            onClick={() => createFrom(tm.key)}
            disabled={busy}
          >
            <span className="ic">{tm.icon}</span>
            <span>{t(tm.labelKey)}</span>
          </button>
        ))}
        <button className="quick-card src" onClick={() => setView("add")} disabled={busy}>
          <span className="ic">🔗</span>
          <span>{t("quick.source")}</span>
        </button>
      </div>
    </div>
  );
}
