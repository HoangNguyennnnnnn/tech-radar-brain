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
