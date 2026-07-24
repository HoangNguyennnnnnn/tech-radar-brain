export type VaultKey = "personal" | "radar";

async function jget<T = any>(url: string): Promise<T> {
  const r = await fetch(url);
  return (await r.json()) as T;
}
async function jpost<T = any>(url: string, body: unknown): Promise<T> {
  const r = await fetch(url, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(body),
  });
  return (await r.json()) as T;
}

export const api = {
  pages: (vault: VaultKey) => jget(`/api/pages?vault=${vault}`),
  page: (vault: VaultKey, title: string) =>
    jget(`/api/page?vault=${vault}&title=${encodeURIComponent(title)}`),
  radar: () => jget(`/api/radar`),
  // CẬP NHẬT RADAR: crawl (hút tin mới) + notes (LLM gom tin thô → trang chủ đề). Bước notes là
  // mảnh biến raw → trang wiki. notesOnly=true → chỉ gom lại tin đã có, không hút mới.
  radarUpdate: (opts?: { notesOnly?: boolean }) =>
    jpost<{
      ok?: boolean; newItems?: number; notes?: number; updated?: number;
      archived?: number; titles?: string[]; paused?: boolean; error?: string;
    }>(`/api/radar`, { notesOnly: !!opts?.notesOnly }),
  // Tạm dừng / bật lại / xem trạng thái radar (tiết kiệm token — không gọi LLM).
  radarPause: (set?: boolean) =>
    jpost<{ ok?: boolean; paused?: boolean; error?: string }>(`/api/radar`, {
      action: set === undefined ? "status" : set ? "pause" : "resume",
    }),
  search: (vault: VaultKey, q: string) =>
    jget(`/api/search?vault=${vault}&q=${encodeURIComponent(q)}`),
  ask: (vault: VaultKey, question: string) => jpost(`/api/ask`, { vault, question }),
  // Chat: model NHANH (cheap) + history cửa sổ trượt; `mode` định hình đầu ra theo việc
  // (chat/study/research/plan). Hai chế độ nâng cao OPT-IN (chậm hơn, kỹ hơn):
  //  · `multihop`=🔎 Đa bước — compositional retrieval, đi theo [[link]] qua nhiều trang (dùng
  //     model mạnh compile ở backend); tốt cho câu bắc cầu A→B→đáp án.
  //  · `rerank`=🎯 Chính xác cao — cross-encoder re-rank top-20 (chính xác hơn, +2–4s CPU).
  chat: (
    vault: VaultKey,
    question: string,
    history: string,
    opts?: { mode?: string; multihop?: boolean; rerank?: boolean; model?: string; lang?: string },
  ) =>
    jpost(`/api/ask`, {
      vault, question, history,
      task: "cheap",                       // multihop tự dùng compile ở backend
      mode: opts?.mode || "chat",
      multihop: !!opts?.multihop,
      rerank: !!opts?.rerank,
      model: opts?.model || "",            // user chọn model (rỗng = routing mặc định)
      lang: opts?.lang || "",              // vi/en/ja → LLM trả lời đúng thứ tiếng
    }),
  // GOM phát hiện/ý hay khi chat vào 1 note theo ngày (research/study/basic/daily).
  append: (vault: VaultKey, template: string, block: string) =>
    jpost(`/api/note`, { action: "append", vault, template, block }),
  // Nén hồi quy (recursive summarization): gộp lượt cũ vào 1 tóm tắt bền → trí nhớ hội thoại tầng 2.
  summarize: (old: string, turns: string) => jpost(`/api/summarize`, { old, turns }),
  // Tạo note thô từ mẫu (Daily/Họp/Học/Nghiên cứu) + lưu note đã sửa (vùng Daily/Notes).
  newNote: (vault: VaultKey, template: string, title = "") =>
    jpost(`/api/note`, { vault, template, title }),
  saveRaw: (vault: VaultKey, rel: string, body: string) =>
    jpost(`/api/note`, { action: "save", vault, rel, body }),
  capture: (vault: VaultKey, url: string) => jpost(`/api/capture`, { vault, url }),
  upload: async (vault: VaultKey, file: File) => {
    const fd = new FormData();
    fd.append("file", file);
    fd.append("vault", vault);
    const r = await fetch(`/api/upload`, { method: "POST", body: fd });
    return r.json();
  },
  // Nạp NHANH (verify off): 1 lượt LLM → ~10–30s. verify=true (WiCER dò-ghim-biên-dịch-lại) tốn
  // 2–4 lượt → trên free-tier Gemini (5 req/phút) bị rate-limit → "nạp mãi". Mặc định OFF cho nhanh;
  // nguồn thô GIỮ NGUYÊN trong Inbox nên không mất gì — thiếu ý thì nạp lại. Muốn kỹ: CLI --verify.
  ingest: (vault: VaultKey, source: string, verify = false) =>
    jpost(`/api/ingest`, { vault, source, verify }),
  // Nguồn thô trong 00_Inbox → panel "Nạp wiki". items=danh sách hiển thị (có cờ `ingested`);
  // total=TỔNG nguồn (khớp status.inboxCount); pending=số CHƯA nạp (dùng cho nudge Home).
  inbox: (vault: VaultKey) =>
    jget<{
      items?: { title: string; name: string; path: string; ingested?: boolean }[];
      total?: number;
      pending?: number;
      error?: string;
    }>(`/api/inbox?vault=${vault}`),
  status: (vault: VaultKey, lint?: boolean) =>
    jget(`/api/status?vault=${vault}${lint ? "&lint=1" : ""}`),
  save: (vault: VaultKey, title: string, body: string) =>
    jpost(`/api/save`, { vault, title, body }),
  graph: (vault: VaultKey) => jget(`/api/graph?vault=${vault}`),
  backlinks: (vault: VaultKey, title: string) =>
    jget(`/api/backlinks?vault=${vault}&title=${encodeURIComponent(title)}`),
  // Commit + push từ web (add → commit → pull --rebase --autostash → push). Không cần terminal.
  sync: () =>
    jpost<{ ok?: boolean; committed?: boolean; pushed?: boolean; error?: string; detail?: string }>(
      `/api/sync`, {},
    ),
  // Gỡ link GÃY (trỏ tới trang không tồn tại) → chữ thường (0 LLM).
  fixLinks: (vault: VaultKey) =>
    jpost<{ pages?: number; unlinked?: number; targets?: string[]; error?: string }>(
      `/api/tools`, { action: "fix-links", vault },
    ),
};
