import { marked } from "marked";

/** [[Target]] / [[Target|Label]] → link nội bộ `wiki:Target` (BrowsePanel bắt click để mở
 *  trang trong panel thay vì điều hướng ra ngoài). */
export function wikilinksToMd(md: string): string {
  return md.replace(
    /\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g,
    (_m, target: string, label?: string) => {
      const t = target.trim();
      const l = (label ?? target).trim();
      return `[${l}](wiki:${encodeURIComponent(t)})`;
    },
  );
}

/** Bỏ markup [[..]]/*_` cho phần tóm tắt/plain-text (dùng ở list, snippet). */
export function stripMarkup(s: string): string {
  return s
    .replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g, (_m, a, b) => (b ?? a))
    .replace(/[*_`>#]/g, "")
    .trim();
}

marked.setOptions({ breaks: false, gfm: true });

export function renderMarkdown(md: string): string {
  return marked.parse(wikilinksToMd(md)) as string;
}
