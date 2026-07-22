"use client";
import { useEffect, useRef, useState } from "react";
import { useLang } from "./LangProvider";

export function QuickSwitcher({
  pages,
  onOpen,
}: {
  pages: any[];
  onOpen: (t: string) => void;
}) {
  const { t } = useLang();
  const [open, setOpen] = useState(false);
  const [q, setQ] = useState("");
  const [sel, setSel] = useState(0);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    const h = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && (e.key === "o" || e.key === "k")) {
        e.preventDefault();
        setOpen(true);
        setQ("");
        setSel(0);
      } else if (e.key === "Escape") {
        setOpen(false);
      }
    };
    window.addEventListener("keydown", h);
    return () => window.removeEventListener("keydown", h);
  }, []);

  useEffect(() => {
    if (open) setTimeout(() => inputRef.current?.focus(), 10);
  }, [open]);

  useEffect(() => {
    document.querySelector(".qs-item.on")?.scrollIntoView({ block: "nearest" });
  }, [sel, q]);

  if (!open) return null;

  const ql = q.toLowerCase();
  const results = pages
    .filter(
      (p) =>
        !ql || p.title.toLowerCase().includes(ql) || (p.summary || "").toLowerCase().includes(ql),
    )
    .slice(0, 40);
  const choose = (title: string) => {
    onOpen(title);
    setOpen(false);
  };

  return (
    <div className="qs-overlay" onClick={() => setOpen(false)}>
      <div className="qs-box" onClick={(e) => e.stopPropagation()}>
        <input
          ref={inputRef}
          className="qs-input"
          placeholder={t("qs.placeholder")}
          value={q}
          onChange={(e) => {
            setQ(e.target.value);
            setSel(0);
          }}
          onKeyDown={(e) => {
            if (e.key === "ArrowDown") {
              e.preventDefault();
              setSel((s) => Math.min(s + 1, results.length - 1));
            } else if (e.key === "ArrowUp") {
              e.preventDefault();
              setSel((s) => Math.max(s - 1, 0));
            } else if (e.key === "Enter" && results[sel]) {
              choose(results[sel].title);
            }
          }}
        />
        <div className="qs-list">
          {results.map((p, i) => (
            <button
              key={p.title}
              className={`qs-item${i === sel ? " on" : ""}`}
              onMouseEnter={() => setSel(i)}
              onClick={() => choose(p.title)}
            >
              <div className="qs-t">{p.title}</div>
              {p.summary && <div className="qs-s">{p.summary}</div>}
            </button>
          ))}
          {results.length === 0 && (
            <div className="muted small" style={{ padding: 12 }}>
              —
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
