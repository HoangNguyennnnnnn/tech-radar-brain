"use client";
import { useEffect, useMemo, useRef, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { useLang } from "./LangProvider";

type Msg = {
  role: "user" | "assistant";
  content: string; // markdown thô (dùng dựng history — token nhẹ)
  html?: string; // đã render (hiển thị)
  pages?: { title: string; snippet?: string }[];
  rawFallback?: boolean;
  error?: string;
  pending?: boolean;
  ts: number;
};
// summary/summIdx = trí nhớ tầng 2 (nén hồi quy): summary = tóm tắt bền các lượt CŨ,
// summIdx = số tin đã gộp vào summary (phần sau summIdx còn giữ VERBATIM = tầng 1).
type Thread = { id: string; title: string; messages: Msg[]; ts: number; summary?: string; summIdx?: number };

const WINDOW = 6; // giữ VERBATIM 6 tin gần nhất (~3 lượt); cũ hơn → nén vào summary (KHÔNG quên)
const MAX_HIST_CHARS = 1500; // trần ký tự phần verbatim → token bounded

function storeKey(v: VaultKey) {
  return `sb-chats-${v}`;
}
function load(v: VaultKey): Thread[] {
  try {
    return JSON.parse(localStorage.getItem(storeKey(v)) || "[]");
  } catch {
    return [];
  }
}
function save(v: VaultKey, threads: Thread[]) {
  try {
    localStorage.setItem(storeKey(v), JSON.stringify(threads.slice(0, 40)));
  } catch {
    /* ignore */
  }
}
function completed(msgs: Msg[]): Msg[] {
  return msgs.filter((m) => m.content && !m.pending);
}
// Trí nhớ 2 tầng: [tóm tắt nén các lượt CŨ] + [vài lượt gần nhất VERBATIM]. Bounded token nhưng
// KHÔNG quên (khác cửa sổ trượt cứng). SOTA: recursive summarization (arXiv 2308.15022) +
// verbatim-recent (arXiv 2601.00821). Retrieval vault lo trí nhớ dài hạn (tầng 3).
function buildHistory(th: Thread): string {
  const done = completed(th.messages);
  const recent = done.slice(th.summIdx || 0).slice(-WINDOW);
  let verb = recent.map((m) => `${m.role === "user" ? "Bạn" : "AI"}: ${m.content}`).join("\n");
  if (verb.length > MAX_HIST_CHARS) verb = "…" + verb.slice(verb.length - MAX_HIST_CHARS);
  const parts: string[] = [];
  if (th.summary?.trim()) parts.push(`Tóm tắt các lượt trước:\n${th.summary.trim()}`);
  if (verb) parts.push(`Vài lượt gần nhất:\n${verb}`);
  return parts.join("\n\n");
}

// Gộp tin nhắn thành TURN (câu hỏi + câu trả lời) → câu hỏi dính (sticky) khi cuộn qua câu trả lời dài.
type Turn = { q?: Msg; a?: Msg; ai: number };
function toTurns(msgs: Msg[]): Turn[] {
  const turns: Turn[] = [];
  msgs.forEach((m, i) => {
    if (m.role === "user") {
      turns.push({ q: m, ai: -1 });
    } else {
      const last = turns[turns.length - 1];
      if (last && !last.a) {
        last.a = m;
        last.ai = i;
      } else {
        turns.push({ a: m, ai: i });
      }
    }
  });
  return turns;
}

// Chế độ chat theo NGỮ CẢNH việc — định hình đầu ra (backend có template riêng mỗi mode).
const CHAT_MODES = [
  { key: "chat", icon: "💬", labelKey: "mode.chat" },
  { key: "study", icon: "📚", labelKey: "mode.study" },
  { key: "research", icon: "🔬", labelKey: "mode.research" },
  { key: "plan", icon: "🗺️", labelKey: "mode.plan" },
] as const;
// Nút 💾 Lưu phát hiện → gom vào note theo ngày (đích tuỳ loại).
const SAVE_TARGETS = [
  { key: "research", icon: "🔬", labelKey: "note.research" },
  { key: "study", icon: "📚", labelKey: "note.study" },
  { key: "basic", icon: "📝", labelKey: "note.basic" },
  { key: "daily", icon: "📅", labelKey: "note.daily" },
] as const;

export function ChatPanel({
  vault,
  onPeek,
  model = "",
}: {
  vault: VaultKey;
  onPeek?: (t: string) => void;
  model?: string;
}) {
  const { t, lang } = useLang();
  const [threads, setThreads] = useState<Thread[]>([]);
  const [activeId, setActiveId] = useState<string>("");
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const [multihop, setMultihop] = useState(true); // 🔎 Đa bước ON (quality-max)
  const [precise, setPrecise] = useState(true);   // 🎯 CE rerank ON (quality-max)
  const [chatMode, setChatMode] = useState<string>("chat");
  const [saveFor, setSaveFor] = useState<number | null>(null); // index tin đang mở menu Lưu
  const [savedFor, setSavedFor] = useState<string>(""); // "idx:target" vừa lưu
  const [copiedFor, setCopiedFor] = useState<number>(-1);
  const [atBottom, setAtBottom] = useState(true);
  const endRef = useRef<HTMLDivElement>(null);
  const bodyRef = useRef<HTMLDivElement>(null);

  const copyMsg = (text: string, ai: number) => {
    navigator.clipboard?.writeText(text).then(() => {
      setCopiedFor(ai);
      setTimeout(() => setCopiedFor(-1), 1800);
    });
  };
  const onBodyScroll = () => {
    const el = bodyRef.current;
    if (!el) return;
    setAtBottom(el.scrollHeight - el.scrollTop - el.clientHeight < 80);
  };
  const scrollToBottom = () => endRef.current?.scrollIntoView({ behavior: "smooth" });

  // Bấm [[link]] trong bong bóng chat → peek trang (không rời hội thoại).
  const onMsgClick = (e: React.MouseEvent) => {
    const a = (e.target as HTMLElement).closest("a");
    if (!a || !onPeek) return;
    const href = a.getAttribute("href") || "";
    if (href.startsWith("wiki:")) {
      e.preventDefault();
      onPeek(decodeURIComponent(href.slice(5)));
    }
  };

  const saveInsight = async (m: Msg, i: number, target: string) => {
    const q = i > 0 && active?.messages[i - 1]?.role === "user" ? active.messages[i - 1].content : "";
    const time = new Date().toLocaleTimeString("vi-VN", { hour: "2-digit", minute: "2-digit" });
    const block = `## [${time}] ${q}\n${m.content}`;
    setSaveFor(null);
    const r = await api.append(vault, target, block).catch(() => null);
    if (r?.ok) {
      setSavedFor(`${i}:${target}`);
      setTimeout(() => setSavedFor(""), 2500);
    }
  };

  // nạp thread theo vault (đổi vault → đổi kho hội thoại)
  useEffect(() => {
    const ts = load(vault);
    setThreads(ts);
    setActiveId(ts[0]?.id || "");
  }, [vault]);

  const active = useMemo(
    () => threads.find((x) => x.id === activeId) || null,
    [threads, activeId],
  );

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth", block: "end" });
  }, [active?.messages.length, busy]);

  const persist = (next: Thread[]) => {
    setThreads(next);
    save(vault, next);
  };
  const patchActive = (fn: (t: Thread) => Thread) => {
    setThreads((prev) => {
      const next = prev.map((x) => (x.id === activeId ? fn(x) : x));
      save(vault, next);
      return next;
    });
  };
  const newChat = () => {
    const id = `c${Date.now()}`;
    persist([{ id, title: "", messages: [], ts: Date.now() }, ...threads]);
    setActiveId(id);
    setInput("");
  };
  const delThread = (id: string) => {
    const next = threads.filter((x) => x.id !== id);
    persist(next);
    if (id === activeId) setActiveId(next[0]?.id || "");
  };

  const send = async () => {
    const question = input.trim();
    if (!question || busy) return;
    setInput("");

    // đảm bảo có thread active
    let tid = activeId;
    let base = threads;
    if (!active) {
      tid = `c${Date.now()}`;
      base = [{ id: tid, title: "", messages: [], ts: Date.now() }, ...threads];
      setActiveId(tid);
    }
    const cur = base.find((x) => x.id === tid)!;
    const history = buildHistory(cur); // NGỮ CẢNH (tóm tắt + verbatim) trước KHI thêm câu mới
    const userMsg: Msg = { role: "user", content: question, ts: Date.now() };
    const pending: Msg = { role: "assistant", content: "", pending: true, ts: Date.now() + 1 };
    const withUser = base.map((x) =>
      x.id === tid
        ? { ...x, title: x.title || question.slice(0, 44), messages: [...x.messages, userMsg, pending] }
        : x,
    );
    persist(withUser);
    setBusy(true);

    const patchLast = (patch: Partial<Msg>) =>
      setThreads((prev) => {
        const next = prev.map((x) => {
          if (x.id !== tid) return x;
          const ms = [...x.messages];
          for (let i = ms.length - 1; i >= 0; i--) {
            if (ms[i].role === "assistant") {
              ms[i] = { ...ms[i], ...patch };
              break;
            }
          }
          return { ...x, messages: ms };
        });
        save(vault, next);
        return next;
      });

    // Preview nguồn (khi đang pending). Search CHẬM hơn ask → chỉ patch nếu vẫn pending.
    // Dùng history+question để follow-up "cụ thể hơn" không kéo SnapKV/BM25 lạc đề.
    const previewQ = [history.slice(-200), question].filter(Boolean).join("\n").trim();
    api
      .search(vault, previewQ || question)
      .then((s) => {
        if (!s?.results?.length) return;
        setThreads((prev) => {
          const th = prev.find((x) => x.id === tid);
          const last = th?.messages[th.messages.length - 1];
          if (!last || last.role !== "assistant" || !last.pending) return prev;
          const next = prev.map((x) => {
            if (x.id !== tid) return x;
            const ms = [...x.messages];
            for (let i = ms.length - 1; i >= 0; i--) {
              if (ms[i].role === "assistant" && ms[i].pending) {
                ms[i] = {
                  ...ms[i],
                  pages: s.results.slice(0, 5).map((r: any) => ({
                    title: r.title, snippet: r.snippet,
                  })),
                };
                break;
              }
            }
            return { ...x, messages: ms };
          });
          save(vault, next);
          return next;
        });
      })
      .catch(() => {});
    try {
      const r = await api.chat(vault, question, history, {
        mode: chatMode, multihop, rerank: precise, model, lang,
      });
      if (r.error) patchLast({ pending: false, error: r.error });
      else {
        const pages = (r.pages?.length ? r.pages : []).map((p: any) => ({
          title: p.title, snippet: p.snippet,
        }));
        for (const rp of r.raw_pages || []) {
          const label = String(rp.title || "").startsWith("RAW:")
            ? rp.title
            : `RAW: ${rp.title}`;
          if (label && !pages.some((p: any) => p.title === label || p.title === rp.title))
            pages.push({ title: label, snippet: "" });
        }
        patchLast({
          pending: false,
          content: r.answer || "",
          html: r.answerHtml || "",
          pages: pages.length ? pages : undefined,
          rawFallback: !!r.raw_fallback,
        });
      }
    } catch (e: any) {
      patchLast({ pending: false, error: e?.message || String(e) });
    } finally {
      setBusy(false);
      maybeSummarize(tid); // lượt cũ tràn cửa sổ → nén hồi quy vào summary (async, không chặn UI)
    }
  };

  // Tầng 2: khi > WINDOW tin chưa nén, GỘP phần cũ (giữ WINDOW gần nhất verbatim) vào summary bền.
  const maybeSummarize = (tid: string) => {
    setThreads((prev) => {
      const th = prev.find((x) => x.id === tid);
      if (!th) return prev;
      const done = completed(th.messages);
      const start = th.summIdx || 0;
      if (done.length - start <= WINDOW) return prev; // chưa tràn → khỏi nén
      const foldEnd = done.length - WINDOW; // gộp [start, foldEnd); giữ WINDOW cuối verbatim
      const turns = done
        .slice(start, foldEnd)
        .map((m) => `${m.role === "user" ? "Bạn" : "AI"}: ${m.content}`)
        .join("\n");
      api
        .summarize(th.summary || "", turns)
        .then((r: any) => {
          if (!r?.summary) return;
          setThreads((cur) => {
            const next = cur.map((x) =>
              x.id === tid ? { ...x, summary: r.summary, summIdx: foldEnd } : x,
            );
            save(vault, next);
            return next;
          });
        })
        .catch(() => {});
      return prev; // chưa đổi ngay (chờ tóm tắt xong)
    });
  };

  const examples =
    vault === "radar"
      ? [t("chat.ex.radar1"), t("chat.ex.radar2")]
      : [t("chat.ex.p1"), t("chat.ex.p2")];

  return (
    <div className="chat">
      <aside className="chat-side">
        <button className="chat-new" onClick={newChat}>
          ＋ {t("chat.new")}
        </button>
        <div className="chat-list">
          {threads.map((th) => (
            <button
              key={th.id}
              className={`chat-litem${th.id === activeId ? " on" : ""}`}
              onClick={() => setActiveId(th.id)}
              title={th.title || t("chat.untitled")}
            >
              <span className="lbl">{th.title || t("chat.untitled")}</span>
              <span
                className="x"
                onClick={(e) => {
                  e.stopPropagation();
                  delThread(th.id);
                }}
              >
                ✕
              </span>
            </button>
          ))}
          {threads.length === 0 && (
            <div className="muted small" style={{ padding: "10px 8px" }}>
              {t("chat.noThreads")}
            </div>
          )}
        </div>
      </aside>

      <div className="chat-main">
      <div className="chat-body" ref={bodyRef} onScroll={onBodyScroll}>
        {!active || active.messages.length === 0 ? (
          <div className="chat-empty">
            <div className="chat-empty-title">💬 {t("chat.emptyTitle")}</div>
            <div className="muted small">{t("chat.emptyHint")}</div>
            <div className="row" style={{ marginTop: 14, justifyContent: "center", flexWrap: "wrap" }}>
              {examples.map((ex) => (
                <button key={ex} className="pill" style={{ cursor: "pointer" }} onClick={() => setInput(ex)}>
                  {ex}
                </button>
              ))}
            </div>
          </div>
        ) : (
          <div className="chat-turns" onClick={onMsgClick}>
            {toTurns(active.messages).map((turn, ti) => (
              <div key={ti} className="turn">
                {turn.q && (
                  <div className="turn-q">
                    <span className="turn-q-text">{turn.q.content}</span>
                  </div>
                )}
                {turn.a && (
                  <div className="turn-a">
                    {turn.a.pending && !turn.a.html ? (
                      <span className="muted small">
                        <span className="spinner" /> {t("chat.thinking")}
                      </span>
                    ) : turn.a.error ? (
                      <span className="msg-err">⚠️ {turn.a.error}</span>
                    ) : turn.a.html ? (
                      <div className="prose" dangerouslySetInnerHTML={{ __html: turn.a.html }} />
                    ) : (
                      <span>{turn.a.content}</span>
                    )}
                    {turn.a.pages && turn.a.pages.length > 0 && (
                      <details className="msg-src">
                        <summary>
                          {t("ask.sources")} ({turn.a.pages.length})
                          {turn.a.rawFallback ? " · RAW" : ""}
                        </summary>
                        {turn.a.pages.map((p) => (
                          <button key={p.title} className="msg-src-item" onClick={() => onPeek?.(p.title.replace(/^RAW:\s*/, ""))}>
                            <b>{p.title}</b>
                            {p.snippet && <div className="muted small">{p.snippet}</div>}
                          </button>
                        ))}
                      </details>
                    )}
                    {turn.a.content && !turn.a.pending && (
                      <div className="msg-actions">
                        <button className="msg-save" onClick={() => copyMsg(turn.a!.content, turn.ai)}>
                          {copiedFor === turn.ai ? `✓ ${t("chat.copied")}` : `📋 ${t("chat.copy")}`}
                        </button>
                        <button
                          className="msg-save"
                          onClick={() => setSaveFor(saveFor === turn.ai ? null : turn.ai)}
                        >
                          💾 {t("chat.save")}
                        </button>
                        {saveFor === turn.ai && (
                          <div className="save-menu">
                            {SAVE_TARGETS.map((s) => (
                              <button key={s.key} onClick={() => saveInsight(turn.a!, turn.ai, s.key)}>
                                {s.icon} {t(s.labelKey)}
                              </button>
                            ))}
                          </div>
                        )}
                        {savedFor.startsWith(`${turn.ai}:`) && (
                          <span className="msg-saved">✓ {t("chat.savedTo")}</span>
                        )}
                      </div>
                    )}
                  </div>
                )}
              </div>
            ))}
            <div ref={endRef} />
            {!atBottom && (
              <button className="chat-scrolldown" onClick={scrollToBottom} title={t("chat.scrollDown")}>
                ↓
              </button>
            )}
          </div>
        )}
      </div>

      <div className="chat-input">
        <div className="chat-modes">
          {CHAT_MODES.map((mo) => (
            <button
              key={mo.key}
              className={`chat-modepill${chatMode === mo.key ? " on" : ""}`}
              onClick={() => setChatMode(mo.key)}
            >
              {mo.icon} {t(mo.labelKey)}
            </button>
          ))}
        </div>
        <textarea
          rows={2}
          value={input}
          placeholder={t(`chat.ph.${chatMode}`)}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              send();
            }
          }}
        />
        <div className="chat-input-row">
          <label className="chat-deep" title={t("chat.multihopHint")}>
            <input type="checkbox" checked={multihop} onChange={(e) => setMultihop(e.target.checked)} />
            🔎 {t("chat.multihop")}
          </label>
          <label className="chat-deep" title={t("chat.preciseHint")}>
            <input type="checkbox" checked={precise} onChange={(e) => setPrecise(e.target.checked)} />
            🎯 {t("chat.precise")}
          </label>
          <span className="muted small chat-memhint" title={t("chat.memHintFull")}>
            🧠 {t("chat.memHint")}
            {active?.summary ? " ✓" : ""}
          </span>
          <button className="btn btn-primary" onClick={send} disabled={busy || !input.trim()}>
            {busy ? <span className="spinner" /> : t("chat.send")}
          </button>
        </div>
      </div>
      </div>
    </div>
  );
}
