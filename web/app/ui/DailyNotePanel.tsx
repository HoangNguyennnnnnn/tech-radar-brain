import { useState } from "react";
import { ChatPanel } from "./ChatPanel";
import { api } from "@/lib/api";
import { useLang } from "./LangProvider";
import { NOTE_TYPES } from "@/lib/noteTypes";
import { AddPanel } from "./AddPanel";

const getTemplate = (key: string, lang: string) => {
  const isJa = lang === "ja";
  const isEn = lang === "en";
  switch (key) {
    case "basic": return isJa ? "### 📝 クイックメモ\n\n" : isEn ? "### 📝 Quick Note\n\n" : "### 📝 Ghi chú nhanh\n\n";
    case "daily": return isJa ? "### 📅 今日のメモ\n- やったこと:\n- やること:\n" : isEn ? "### 📅 Daily Note\n- Done:\n- To Do:\n" : "### 📅 Ghi chú hôm nay\n- Việc đã làm:\n- Việc cần làm:\n";
    case "idea": return isJa ? "### 💡 新しいアイデア\n- 背景:\n- 説明:\n" : isEn ? "### 💡 New Idea\n- Context:\n- Description:\n" : "### 💡 Ý tưởng mới\n- Bối cảnh:\n- Mô tả:\n";
    case "task": return isJa ? "### ✅ やること\n- [ ] " : isEn ? "### ✅ To Do\n- [ ] " : "### ✅ Việc cần làm\n- [ ] ";
    case "meeting": return isJa ? "### 🗣️ 会議議事録\n- 参加者:\n- 内容:\n- アクションアイテム:\n" : isEn ? "### 🗣️ Meeting Notes\n- Attendees:\n- Content:\n- Action items:\n" : "### 🗣️ Biên bản họp\n- Thành phần:\n- Nội dung:\n- Action items:\n";
    case "study": return isJa ? "### 📚 学習メモ\n- トピック:\n- 学んだこと:\n" : isEn ? "### 📚 Study Notes\n- Topic:\n- Learnings:\n" : "### 📚 Ghi chú học tập\n- Chủ đề:\n- Bài học:\n";
    case "research": return isJa ? "### 🔬 研究メモ\n- ソース:\n- 要約:\n- 未解決の質問:\n" : isEn ? "### 🔬 Research Notes\n- Source:\n- Summary:\n- Open questions:\n" : "### 🔬 Ghi chú nghiên cứu\n- Nguồn:\n- Tóm tắt:\n- Câu hỏi mở:\n";
    default: return "";
  }
};

export function DailyNotePanel({
  vault,
  onPeek,
  model = "",
}: {
  vault: "personal" | "radar";
  onPeek?: (t: string) => void;
  model?: string;
}) {
  const { t, lang } = useLang();
  const [note, setNote] = useState("");
  const [status, setStatus] = useState("");
  const [noteTitle, setNoteTitle] = useState("");
  const [showAdd, setShowAdd] = useState(false);

  const saveNote = async (doIngest: boolean) => {
    if (!note.trim()) return;
    setStatus(doIngest ? "Đang lưu & Nạp Wiki..." : "Đang lưu...");
    const isDaily = !noteTitle.trim();
    
    try {
      // Create or get the note to ensure the path and title are correct
      const newRes = await api.newNote(vault, isDaily ? "daily" : "basic", noteTitle.trim());
      const rel = newRes.rel;
      
      // Append our block to the body
      const block = `\n\n## Ghi chú lúc ${new Date().toLocaleTimeString()}\n${note}`;
      await api.saveRaw(vault, rel, newRes.body + block);

      if (doIngest) {
        setStatus("AI đang tổng hợp (Ingest)...");
        await api.ingest(vault, rel, false).catch(() => {});
      }
      setStatus(`Đã lưu ${doIngest ? "và nạp " : ""}vào ${rel} ✓`);
      setNote("");
      if (!isDaily) setNoteTitle("");
      setTimeout(() => setStatus(""), 4000);
    } catch (e: any) {
      setStatus("Lỗi: " + e.message);
    }
  };

  const insertTemplate = (key: string) => {
    const txt = getTemplate(key, lang);
    if (!txt) return;
    
    // Check if the template title is already in the note to prevent duplicates
    const firstLine = txt.split('\n')[0].trim();
    if (note.includes(firstLine)) return;
    
    setNote((prev) => prev + (prev ? "\n\n" : "") + txt);
  };

  return (
    <div className="ob-daily-layout" style={{ display: "flex", height: "100%", width: "100%" }}>
      <div className="daily-editor" style={{ flex: 1, padding: "20px", borderRight: "1px solid var(--b3)", display: "flex", flexDirection: "column", overflowY: "auto" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "16px" }}>
          <h2 style={{ margin: 0, fontSize: "1.2rem" }}>📝 {lang === "ja" ? "デイリーノート" : lang === "en" ? "Daily Note" : "Sổ tay hằng ngày"}</h2>
          <a
            className="btn"
            style={{ fontSize: "0.85rem", textDecoration: "none" }}
            href={`obsidian://open?vault=${encodeURIComponent(vault === "radar" ? "radar-vault" : "vault")}&file=${encodeURIComponent(`Daily/${new Date().toISOString().slice(0, 10)}`)}`}
          >
            {lang === "ja" ? "Obsidianで開く" : lang === "en" ? "Open in Obsidian" : "Mở trong Obsidian"}
          </a>
        </div>
        
        <div style={{ display: "flex", gap: "8px", flexWrap: "wrap", marginBottom: "16px" }}>
          {NOTE_TYPES.map((nt) => (
            <button key={nt.key} className="btn" onClick={() => insertTemplate(nt.key)} style={{ padding: "4px 8px", fontSize: "0.85rem" }}>
              {nt.icon} {t(nt.labelKey)}
            </button>
          ))}
          <button className="btn" onClick={() => setShowAdd(!showAdd)} style={{ padding: "4px 8px", fontSize: "0.85rem", background: showAdd ? "var(--b3)" : "" }}>
            🔗 Thêm nguồn (file/link)
          </button>
        </div>

        {showAdd && (
          <div style={{ marginBottom: "16px", padding: "12px", background: "var(--b2)", border: "1px solid var(--b3)", borderRadius: "6px" }}>
            <AddPanel vault={vault} />
          </div>
        )}

        <input
          type="text"
          value={noteTitle}
          onChange={(e) => setNoteTitle(e.target.value)}
          placeholder={lang === "ja" ? "タイトル (任意 - 空白の場合は今日の日付)" : lang === "en" ? "Note Title (Optional - defaults to today's date)" : "Tiêu đề ghi chú (Tùy chọn - để trống sẽ lưu theo ngày)"}
          style={{
            width: "100%",
            background: "var(--b2)",
            color: "var(--t1)",
            border: "1px solid var(--b3)",
            borderRadius: "6px",
            padding: "10px 12px",
            fontSize: "1rem",
            outline: "none",
            marginBottom: "8px",
            fontWeight: "bold"
          }}
        />

        <textarea
          value={note}
          onChange={(e) => setNote(e.target.value)}
          placeholder="Hôm nay bạn học được gì mới? (Hoặc bấm các mẫu ở trên)..."
          style={{
            flex: 1,
            width: "100%",
            background: "var(--b2)",
            color: "var(--t1)",
            border: "1px solid var(--b3)",
            borderRadius: "6px",
            padding: "12px",
            resize: "none",
            fontSize: "1rem",
            outline: "none",
            minHeight: "200px"
          }}
        />
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: "16px" }}>
          <span style={{ color: "var(--brand)", fontSize: "0.9rem" }}>{status}</span>
          <div style={{ display: "flex", gap: "8px" }}>
            <button className="btn" onClick={() => setNote("")} disabled={!note.trim() || !!status}>
              ❌ {lang === "ja" ? "クリア" : lang === "en" ? "Clear" : "Hủy"}
            </button>
            <button className="btn btn-primary" onClick={() => saveNote(false)} disabled={!note.trim() || !!status}>
              💾 {lang === "ja" ? "保存" : lang === "en" ? "Save" : "Lưu"}
            </button>
            <button className="btn btn-primary" onClick={() => saveNote(true)} disabled={!note.trim() || !!status} title="AI sẽ đọc và nạp vào _Wiki">
              🧠 {lang === "ja" ? "Wikiへ取り込む" : lang === "en" ? "Ingest to Wiki" : "Lưu & Nạp Wiki"}
            </button>
          </div>
        </div>
      </div>
      <div className="daily-chat" style={{ flex: 1, position: "relative" }}>
        <ChatPanel vault={vault} onPeek={onPeek} model={model} />
      </div>
    </div>
  );
}
