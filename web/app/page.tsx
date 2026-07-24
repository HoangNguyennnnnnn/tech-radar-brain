"use client";
import { useEffect, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { LANGS } from "@/lib/i18n";
import { NOTE_TYPES } from "@/lib/noteTypes";
import { Icon } from "./ui/icons";
import { useLang } from "./ui/LangProvider";
import { Reader, type Heading } from "./ui/Reader";
import { RightPane } from "./ui/RightPane";
import { GraphView } from "./ui/GraphView";
import { ChatPanel } from "./ui/ChatPanel";
import { ToolsPanel } from "./ui/ToolsPanel";
import { StatusPanel } from "./ui/StatusPanel";
import { QuickSwitcher } from "./ui/QuickSwitcher";
import { Modal } from "./ui/Modal";
import { QuickAdd } from "./ui/QuickAdd";
import { PeekPanel } from "./ui/PeekPanel";
import { RadarUpdate } from "./ui/RadarUpdate";
import { IngestPanel } from "./ui/IngestPanel";
import { SyncButton } from "./ui/SyncButton";
import { LOW_RPD_MODELS, MODELS } from "@/lib/models";

type View = "home" | "note" | "graph" | "capture" | "ingest" | "care";

const NAV: { key: View; icon: keyof typeof Icon }[] = [
  { key: "home", icon: "browse" },
  { key: "capture", icon: "ask" },
  { key: "ingest", icon: "ingest" },
  { key: "graph", icon: "radar" },
  { key: "care", icon: "status" },
];

function HomeView({
  vault,
  pages,
  onOpen,
  onView,
  onAdd,
  onReload,
}: {
  vault: VaultKey;
  pages: any[];
  onOpen: (t: string) => void;
  onView: (v: View) => void;
  onAdd: () => void;
  onReload: () => void;
}) {
  const { t } = useLang();
  // nudge = số nguồn CHƯA nạp (pending) — KHỚP với con số panel "Nạp wiki", không phải tổng inbox.
  const [pending, setPending] = useState<number | null>(null);
  useEffect(() => {
    let alive = true;
    api.inbox(vault).then((r) => alive && setPending(r.pending ?? null));
    return () => {
      alive = false;
    };
  }, [vault]);
  const recent = [...pages]
    .sort((a, b) => (b.updated || "").localeCompare(a.updated || ""))
    .slice(0, 8);

  // 3 việc CHÍNH, mỗi việc 1 thẻ to có mô tả — non-tech nhìn là biết bấm gì.
  const actions: { icon: string; titleKey: string; descKey: string; go: () => void; primary?: boolean }[] = [
    { icon: "💬", titleKey: "home.a.ask", descKey: "home.a.askD", go: () => onView("capture"), primary: true },
    { icon: "➕", titleKey: "home.a.add", descKey: "home.a.addD", go: onAdd },
    { icon: "📥", titleKey: "home.a.ingest", descKey: "home.a.ingestD", go: () => onView("ingest") },
  ];

  return (
    <div className="ob-home">
      <div className="ob-hero">
        <h1>🧠 Second Brain</h1>
        <p>
          {t("home.desc", {
            kind: vault === "radar" ? t("home.kindRadar") : t("home.kindPersonal"),
            count: pages.length,
          })}
        </p>
      </div>

      <div className="home-actions">
        {actions.map((a) => (
          <button key={a.titleKey} className={`home-action${a.primary ? " primary" : ""}`} onClick={a.go}>
            <span className="ic">{a.icon}</span>
            <span className="tx">
              <b>{t(a.titleKey)}</b>
              <span className="d">{t(a.descKey)}</span>
            </span>
          </button>
        ))}
      </div>

      {vault === "radar" ? (
        <div className="ob-radar-update">
          <RadarUpdate onDone={onReload} />
        </div>
      ) : (
        pending != null && pending > 0 && (
          <button className="home-nudge" onClick={() => onView("ingest")}>
            📥 {t("home.nudge", { n: pending })}
          </button>
        )
      )}

      {recent.length > 0 && (
        <div className="ob-home-sec">
          <div className="muted small ob-label">{t("home.recent")}</div>
          <div className="grid">
            {recent.map((p) => (
              <button key={p.title} className="item" onClick={() => onOpen(p.title)}>
                <div className="t">{p.title}</div>
                {p.summary && <div className="s">{p.summary}</div>}
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

export default function App() {
  const { t, lang, setLang } = useLang();
  const [vault, setVault] = useState<VaultKey>("personal");
  const [view, setView] = useState<View>("home");
  const [openTitle, setOpenTitle] = useState("");
  const [trail, setTrail] = useState<string[]>([]);
  const [outline, setOutline] = useState<Heading[]>([]);
  const [pages, setPages] = useState<any[]>([]);
  const [filter, setFilter] = useState("");
  const [theme, setTheme] = useState<"light" | "dark">("light");
  const [sideOpen, setSideOpen] = useState(true);
  const [sideW, setSideW] = useState(264);
  const [addOpen, setAddOpen] = useState(false);
  const [addStart, setAddStart] = useState<{ view?: "menu" | "add"; template?: string } | undefined>();
  const [createMenu, setCreateMenu] = useState(false);
  const [peekTitle, setPeekTitle] = useState("");
  const [model, setModel] = useState(""); // model LLM user chọn (rỗng = tự động theo task)
  /** View trước khi mở note (care/ingest/graph…) — Back về đây, không nhảy Home. */
  const [returnView, setReturnView] = useState<View>("home");
  /** Kết quả Bảo trì lift lên đây để unmount Reader không mất lint/tools output. */
  const [careLint, setCareLint] = useState<any>(null);
  const [careMsg, setCareMsg] = useState("");
  const [toolsResult, setToolsResult] = useState<any>(null);

  const openCreate = (template: string) => {
    setAddStart({ template });
    setAddOpen(true);
    setCreateMenu(false);
  };
  const openSource = () => {
    setAddStart({ view: "add" });
    setAddOpen(true);
    setCreateMenu(false);
  };
  const openAddMenu = () => {
    setAddStart({ view: "menu" });
    setAddOpen(true);
  };

  useEffect(() => {
    setTheme((document.documentElement.getAttribute("data-theme") as "light" | "dark") || "light");
    // Màn hẹp (drawer overlay) → mặc định ĐÓNG để không che nội dung; mở lại bằng nút ☰ "Ghi chú".
    if (typeof window !== "undefined" && window.innerWidth <= 640) setSideOpen(false);
    const saved = Number(localStorage.getItem("sb-sidew"));
    if (saved >= 200 && saved <= 520) setSideW(saved);
    const m = localStorage.getItem("sb-model");
    // Free-tier RPD thấp (vd 2.5-flash ~20/ngày) còn trong localStorage → reset Auto, tránh 429.
    if (m && LOW_RPD_MODELS.has(m)) {
      try {
        localStorage.removeItem("sb-model");
      } catch {
        /* ignore */
      }
    } else if (m && MODELS.some((x) => x.id === m)) {
      setModel(m);
    }
  }, []);
  const pickModel = (m: string) => {
    setModel(m);
    try {
      localStorage.setItem("sb-model", m);
    } catch {
      /* ignore */
    }
  };
  const closeSideOnNarrow = () => {
    if (typeof window !== "undefined" && window.innerWidth <= 640) setSideOpen(false);
  };
  const startResize = (e: React.MouseEvent) => {
    e.preventDefault();
    let w = sideW;
    const move = (ev: MouseEvent) => {
      w = Math.min(520, Math.max(200, ev.clientX)); // clientX = rộng sidebar (mép trái = 0)
      setSideW(w);
    };
    const up = () => {
      document.removeEventListener("mousemove", move);
      document.removeEventListener("mouseup", up);
      try {
        localStorage.setItem("sb-sidew", String(Math.round(w)));
      } catch {
        /* ignore */
      }
    };
    document.addEventListener("mousemove", move);
    document.addEventListener("mouseup", up);
  };
  const toggleTheme = () => {
    const th = theme === "dark" ? "light" : "dark";
    setTheme(th);
    document.documentElement.setAttribute("data-theme", th);
    try {
      localStorage.setItem("sb-theme", th);
    } catch {
      /* ignore */
    }
  };

  const reloadPages = async () => {
    const r = await api.pages(vault);
    setPages(r.pages || []);
  };
  useEffect(() => {
    let alive = true;
    (async () => {
      const r = await api.pages(vault);
      if (alive) setPages(r.pages || []);
    })();
    return () => {
      alive = false;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vault]);

  const openNote = (title: string) => {
    // Nhớ panel đang đứng (Bảo trì/Nạp/Đồ thị…) — trừ khi đã đang đọc note.
    if (view !== "note") setReturnView(view);
    setOpenTitle(title);
    setTrail([title]);
    setView("note");
    closeSideOnNarrow();
  };
  const followLink = (title: string) => {
    setOpenTitle(title);
    setTrail((tr) => [...tr, title]);
    setView("note");
    closeSideOnNarrow();
  };
  const gotoCrumb = (i: number) => {
    setTrail((tr) => tr.slice(0, i + 1));
    setOpenTitle(trail[i]);
  };
  const leaveNote = (dest: View) => {
    setView(dest);
    setOpenTitle("");
    setTrail([]);
  };
  const goHome = () => leaveNote("home");
  const goBack = () => {
    if (trail.length > 1) {
      const prev = trail[trail.length - 2];
      setTrail((tr) => tr.slice(0, -1));
      setOpenTitle(prev);
    } else {
      leaveNote(returnView || "home");
    }
  };
  const switchVault = (v: VaultKey) => {
    setVault(v);
    setView("home");
    setOpenTitle("");
    setFilter("");
    setReturnView("home");
    setCareLint(null);
    setCareMsg("");
    setToolsResult(null);
  };

  const q = filter.toLowerCase();
  const shown = pages.filter(
    (p) => !q || p.title.toLowerCase().includes(q) || (p.summary || "").toLowerCase().includes(q),
  );
  const obVault = vault === "radar" ? "radar-vault" : "vault";

  return (
    <div
      className={`ob${sideOpen ? "" : " side-collapsed"}`}
      style={{ "--side-w": `${sideW}px` } as React.CSSProperties}
    >
      <aside className="ob-side">
        <div className="ob-brand">
          <span className="logo">🧠</span>
          <b>Second Brain</b>
        </div>
        <div className="vaultsw ob-vaultsw">
          <button className={vault === "personal" ? "on" : ""} onClick={() => switchVault("personal")}>
            {t("vault.personal")}
          </button>
          <button className={vault === "radar" ? "on" : ""} onClick={() => switchVault("radar")}>
            {t("vault.radar")}
          </button>
        </div>
        <nav className="ob-nav">
          {NAV.map((n) => {
            const I = Icon[n.icon];
            return (
              <button
                key={n.key}
                className={view === n.key ? "active" : ""}
                onClick={() => setView(n.key)}
              >
                <I className="ico" />
                <span>{t(`nav.${n.key}`)}</span>
              </button>
            );
          })}
        </nav>
        <div className="ob-search">
          <input
            type="text"
            placeholder={t("side.search")}
            value={filter}
            onChange={(e) => setFilter(e.target.value)}
          />
          <div className="ob-create">
            <button className="ob-newnote" onClick={() => setCreateMenu((o) => !o)}>
              ＋ {t("create.new")}
            </button>
            {createMenu && (
              <>
                <div className="menu-backdrop" onClick={() => setCreateMenu(false)} />
                <div className="ob-createmenu">
                  {NOTE_TYPES.map((nt) => (
                    <button key={nt.key} onClick={() => openCreate(nt.key)}>
                      <span className="ic">{nt.icon}</span> {t(nt.labelKey)}
                    </button>
                  ))}
                  <button className="src" onClick={openSource}>
                    <span className="ic">🔗</span> {t("quick.source")}
                  </button>
                </div>
              </>
            )}
          </div>
        </div>
        <div className="ob-notelist">
          {shown.map((p) => (
            <button
              key={p.title}
              className={`ob-note${openTitle === p.title && view === "note" ? " on" : ""}`}
              onClick={() => openNote(p.title)}
              title={p.summary || p.title}
            >
              {p.title}
            </button>
          ))}
          {shown.length === 0 && (
            <div className="muted small" style={{ padding: "8px 12px" }}>
              {t("side.empty")}
            </div>
          )}
        </div>
        <div className="ob-sidefoot">
          {t("side.pages", { shown: shown.length, total: pages.length })}
        </div>
        <div className="ob-resize" onMouseDown={startResize} title={t("side.resize")} />
      </aside>
      <div className="ob-backdrop" onClick={() => setSideOpen(false)} />

      <div className="ob-main">
        <header className="ob-top">
          <button
            className="iconbtn ob-toggle"
            onClick={() => setSideOpen((s) => !s)}
            title={t("top.toggleSide")}
          >
            <Icon.browse />
            <span className="ob-toggle-lbl">{t("side.notes")}</span>
          </button>
          <button className="btn btn-primary ob-add" onClick={openAddMenu} title={t("quick.title")}>
            ＋ {t("quick.button")}
          </button>
          <div className="spacer" />
          <select
            className="modelsw"
            value={model}
            onChange={(e) => pickModel(e.target.value)}
            title={t("model.title")}
          >
            <option value="">{t("model.auto")}</option>
            <optgroup label="Gemini">
              {MODELS.filter((m) => m.group === "gemini").map((m) => (
                <option key={m.id} value={m.id}>{m.label}</option>
              ))}
            </optgroup>
            <optgroup label="Claude">
              {MODELS.filter((m) => m.group === "claude").map((m) => (
                <option key={m.id} value={m.id}>{m.label}</option>
              ))}
            </optgroup>
          </select>
          <div className="langsw">
            {LANGS.map((l) => (
              <button
                key={l.code}
                className={lang === l.code ? "on" : ""}
                onClick={() => setLang(l.code)}
              >
                {l.label}
              </button>
            ))}
          </div>
          <SyncButton />
          <a className="iconbtn" href={`obsidian://open?vault=${encodeURIComponent(obVault)}`} title={t("top.obsidian")}>
            <Icon.obsidian />
          </a>
          <button className="iconbtn" onClick={toggleTheme} title={t("top.theme")}>
            {theme === "dark" ? <Icon.sun /> : <Icon.moon />}
          </button>
        </header>

        <main className="ob-content">
          {view === "note" && openTitle ? (
            <div className="ob-note-layout">
              <Reader
                vault={vault}
                title={openTitle}
                trail={trail}
                onNavigate={followLink}
                onCrumb={gotoCrumb}
                onBack={goBack}
                onOutline={setOutline}
                onSaved={reloadPages}
                backToHome={returnView === "home"}
              />
              <RightPane vault={vault} title={openTitle} outline={outline} onOpen={followLink} />
            </div>
          ) : view === "graph" ? (
            <GraphView vault={vault} onOpen={openNote} />
          ) : view === "capture" ? (
            <div className="ob-panel ob-panel-chat">
              <ChatPanel vault={vault} onPeek={setPeekTitle} model={model} />
            </div>
          ) : view === "ingest" ? (
            <div className="ob-panel">
              <div className="panel-head">
                <h2>{t("nav.ingest")}</h2>
              </div>
              <IngestPanel vault={vault} onOpen={openNote} />
            </div>
          ) : view === "care" ? (
            <div className="ob-panel">
              <div className="panel-head">
                <h2>{t("nav.care")}</h2>
                <p className="muted small">{t("care.desc")}</p>
              </div>
              <div className="care-sec">
                <div className="muted small ob-label">{t("care.health")}</div>
                <StatusPanel
                  vault={vault}
                  onOpen={openNote}
                  lint={careLint}
                  setLint={setCareLint}
                  msg={careMsg}
                  setMsg={setCareMsg}
                />
              </div>
              <div className="care-sec">
                <div className="muted small ob-label">{t("care.tools")}</div>
                <ToolsPanel result={toolsResult} setResult={setToolsResult} />
              </div>
            </div>
          ) : (
            <HomeView vault={vault} pages={pages} onOpen={openNote} onView={setView} onAdd={openAddMenu} onReload={reloadPages} />
          )}
        </main>
      </div>
      <QuickSwitcher pages={pages} onOpen={openNote} />
      <Modal open={addOpen} onClose={() => setAddOpen(false)} title={t("quick.title")} wide>
        <QuickAdd vault={vault} start={addStart} onClose={() => setAddOpen(false)} />
      </Modal>
      {peekTitle && (
        <PeekPanel
          vault={vault}
          title={peekTitle}
          onClose={() => setPeekTitle("")}
          onNavigate={setPeekTitle}
          onOpenFull={(tt) => {
            setPeekTitle("");
            openNote(tt);
          }}
        />
      )}
    </div>
  );
}
