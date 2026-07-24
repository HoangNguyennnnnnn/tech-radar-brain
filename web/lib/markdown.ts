import { marked } from "marked";
import { rewriteObsidianWikiLinks, stripWikiTarget, wikilinksToMd } from "./wikilink";

/** [[Target]] / [[Target|Label]] → link nội bộ `wiki:Target` (BrowsePanel bắt click để mở
 *  trang trong panel thay vì điều hướng ra ngoài). Re-export for callers/tests. */
export { wikilinksToMd } from "./wikilink";

/** Bỏ markup [[..]]/*_` cho phần tóm tắt/plain-text (dùng ở list, snippet). */
export function stripMarkup(s: string): string {
  return s
    .replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g, (_m, a, b) => (b ?? a))
    .replace(/[*_`>#]/g, "")
    .trim();
}

marked.setOptions({ breaks: false, gfm: true });

export function renderMarkdown(
  md: string,
  resolve?: (target: string) => string | null,
): string {
  // Stub radar: obsidian:// → wiki: để bấm trong web mở trang (không phụ thuộc Obsidian).
  return marked.parse(rewriteObsidianWikiLinks(wikilinksToMd(md, resolve))) as string;
}
