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
  search: (vault: VaultKey, q: string) =>
    jget(`/api/search?vault=${vault}&q=${encodeURIComponent(q)}`),
  ask: (vault: VaultKey, question: string) => jpost(`/api/ask`, { vault, question }),
  // Chat: mặc định model NHANH (task=cheap Gemini) + history cửa sổ trượt (client tự cắt) → rẻ +
  // nhanh; `deep`=true dùng model mạnh (task=compile) khi cần câu trả lời sâu.
  chat: (vault: VaultKey, question: string, history: string, deep = false) =>
    jpost(`/api/ask`, {
      vault, question, history,
      task: deep ? "compile" : "cheap",
      mode: deep ? "qa" : "chat", // nhanh = mẫu chat súc tích; sâu = mẫu qa đầy đủ
    }),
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
  ingest: (vault: VaultKey, source: string) => jpost(`/api/ingest`, { vault, source }),
  status: (vault: VaultKey, lint?: boolean) =>
    jget(`/api/status?vault=${vault}${lint ? "&lint=1" : ""}`),
  save: (vault: VaultKey, title: string, body: string) =>
    jpost(`/api/save`, { vault, title, body }),
  graph: (vault: VaultKey) => jget(`/api/graph?vault=${vault}`),
  backlinks: (vault: VaultKey, title: string) =>
    jget(`/api/backlinks?vault=${vault}&title=${encodeURIComponent(title)}`),
};
