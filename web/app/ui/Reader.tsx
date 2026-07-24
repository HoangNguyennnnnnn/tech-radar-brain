"use client";
import { useCallback, useEffect, useRef, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { Icon } from "./icons";
import { useLang } from "./LangProvider";

export interface Heading {
  id: string;
  text: string;
  level: number;
}

export function Reader({
  vault,
  title,
  trail,
  onNavigate,
  onCrumb,
  onBack,
  onOutline,
  onSaved,
  /** false = quay panel trước (Bảo trì/Nạp/…); true = về Trang chủ. */
  backToHome = true,
}: {
  vault: VaultKey;
  title: string;
  trail: string[];
  onNavigate: (t: string) => void;
  onCrumb: (i: number) => void;
  onBack: () => void;
  onOutline: (h: Heading[]) => void;
  onSaved?: () => void;
  backToHome?: boolean;
}) {
  const { t } = useLang();
  const [page, setPage] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [editing, setEditing] = useState(false);
  const [draft, setDraft] = useState("");
  const [saving, setSaving] = useState(false);
  const [saveMsg, setSaveMsg] = useState("");
  const bodyRef = useRef<HTMLDivElement>(null);

  const load = useCallback(async () => {
    setLoading(true);
    const r = await api.page(vault, title);
    setPage(r);
    setLoading(false);
    return r;
  }, [vault, title]);

  useEffect(() => {
    let alive = true;
    setEditing(false);
    setSaveMsg("");
    (async () => {
      const r = await api.page(vault, title);
      if (alive) {
        setPage(r);
        setLoading(false);
      }
    })();
    return () => {
      alive = false;
    };
  }, [vault, title]);

  // Bấm [[wikilink]] → đi theo.
  useEffect(() => {
    const el = bodyRef.current;
    if (!el) return;
    const h = (e: MouseEvent) => {
      const a = (e.target as HTMLElement).closest('a[href^="wiki:"]') as HTMLAnchorElement | null;
      if (!a) return;
      e.preventDefault();
      onNavigate(decodeURIComponent(a.getAttribute("href")!.slice(5)));
    };
    el.addEventListener("click", h);
    return () => el.removeEventListener("click", h);
  }, [page, editing, onNavigate]);

  // Mục lục cho RightPane.
  useEffect(() => {
    const el = bodyRef.current;
    if (!el || editing) {
      onOutline([]);
      return;
    }
    const hs: Heading[] = [...el.querySelectorAll("h1,h2,h3")].map((h, i) => {
      const id = `h-${i}`;
      (h as HTMLElement).id = id;
      return { id, text: h.textContent || "", level: Number(h.tagName[1]) };
    });
    onOutline(hs);
  }, [page, editing, onOutline]);

  const startEdit = () => {
    setDraft(page?.markdown ?? "");
    setEditing(true);
    setSaveMsg("");
  };
  const startCreate = () => {
    setDraft(`# ${title}\n\n`);
    setEditing(true);
    setSaveMsg("");
  };
  const save = async () => {
    if (saving) return;
    setSaving(true);
    setSaveMsg("");
    try {
      const r = await api.save(vault, page?.title || title, draft);
      if (r.error) setSaveMsg("⚠️ " + r.error);
      else {
        setEditing(false);
        setSaveMsg(t("editor.saved"));
        await load();
        onSaved?.();
      }
    } catch (e: any) {
      setSaveMsg("⚠️ " + (e.message || String(e)));
    } finally {
      setSaving(false);
    }
  };

  const canEdit = page && !page.isRaw && !page.fromStub; // stub→personal: đừng lưu nhầm vào radar

  return (
    <div className="reader">
      <div className="crumbs">
        <button className="back" onClick={onBack}>
          <Icon.back width={14} height={14} />{" "}
          {trail.length > 1 || !backToHome ? t("reader.back") : t("reader.home")}
        </button>
        {trail.map((tt, i) => (
          <span key={`${tt}-${i}`} className="crumb-wrap">
            <span className="sep">›</span>
            <button
              className={`crumb${i === trail.length - 1 ? " on" : ""}`}
              onClick={() => onCrumb(i)}
            >
              {tt}
            </button>
          </span>
        ))}
      </div>

      <div className="reader-head">
        <h1>
          {page?.title || title}
          {page?.isRaw && <span className="pill">{t("reader.raw")}</span>}
        </h1>
        <div className="row" style={{ gap: 8 }}>
          {canEdit && page?.found && !editing && (
            <button className="btn small" onClick={startEdit}>
              <Icon.edit width={15} height={15} /> {t("editor.edit")}
            </button>
          )}
          {page?.sourceUrl && (
            <a className="btn small" href={page.sourceUrl} target="_blank" rel="noreferrer">
              <Icon.external width={15} height={15} /> {t("reader.source")}
            </a>
          )}
          {page?.obsidianUrl && (
            <a className="btn small" href={page.obsidianUrl}>
              <Icon.obsidian width={15} height={15} /> Obsidian
            </a>
          )}
        </div>
      </div>

      {saveMsg && !editing && <div className="notice ok" style={{ marginBottom: 12 }}>{saveMsg}</div>}

      {loading ? (
        <div className="muted">
          <span className="spinner" /> {t("common.loading")}
        </div>
      ) : editing ? (
        <div className="editor">
          <textarea
            className="editor-area"
            value={draft}
            onChange={(e) => setDraft(e.target.value)}
            spellCheck={false}
            onKeyDown={(e) => {
              if ((e.ctrlKey || e.metaKey) && e.key === "s") {
                e.preventDefault();
                save();
              }
            }}
          />
          <div className="row" style={{ marginTop: 12 }}>
            <button className="btn btn-primary" onClick={save} disabled={saving}>
              {saving ? (
                <>
                  <span className="spinner" /> {t("editor.saving")}
                </>
              ) : (
                t("editor.save")
              )}
            </button>
            <button className="btn" onClick={() => setEditing(false)} disabled={saving}>
              {t("editor.cancel")}
            </button>
            <span className="muted small">{t("editor.hint")}</span>
          </div>
          {saveMsg && <div className="notice err" style={{ marginTop: 10 }}>{saveMsg}</div>}
        </div>
      ) : page?.found ? (
        <>
          {page.fromStub && (
            <div className="notice" style={{ marginBottom: 12 }}>{t("reader.fromStub")}</div>
          )}
          <div className="prose" ref={bodyRef} dangerouslySetInnerHTML={{ __html: page.html }} />
        </>
      ) : (
        <div>
          <div className="notice" style={{ marginBottom: 12 }}>{t("reader.notfound")}</div>
          <button className="btn btn-primary" onClick={startCreate}>
            <Icon.add width={15} height={15} /> {t("editor.create")}
          </button>
        </div>
      )}
    </div>
  );
}
