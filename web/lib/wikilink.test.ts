import assert from "node:assert/strict";
import { describe, it } from "node:test";
import {
  rewriteObsidianWikiLinks,
  stripWikiTarget,
  titleFromObsidianWikiUrl,
  wikiTitleKey,
  wikilinksToMd,
} from "./wikilink.ts";

describe("stripWikiTarget", () => {
  it("strips heading and block refs", () => {
    assert.equal(stripWikiTarget("AI Agent#Định nghĩa"), "AI Agent");
    assert.equal(stripWikiTarget("Page^blockid"), "Page");
    assert.equal(stripWikiTarget("Foo.md"), "Foo");
  });
});

describe("wikiTitleKey", () => {
  it("folds underscore and spaces", () => {
    assert.equal(wikiTitleKey("Knowledge_graph"), "knowledge graph");
    assert.equal(wikiTitleKey("Knowledge  graph"), "knowledge graph");
  });
});

describe("obsidian stub links", () => {
  it("parses personal vault wiki file URL", () => {
    const href = "obsidian://open?vault=vault&file=_Wiki/AI%20Agent.md";
    assert.equal(titleFromObsidianWikiUrl(href), "AI Agent");
  });

  it("rewrites markdown link to wiki:", () => {
    const md = "[AI Agent](obsidian://open?vault=vault&file=_Wiki/AI%20Agent.md)";
    const out = rewriteObsidianWikiLinks(md);
    assert.match(out, /\[AI Agent\]\(wiki:AI%20Agent\)/);
  });
});

describe("wikilinksToMd resolve", () => {
  it("drops link when target missing", () => {
    const out = wikilinksToMd("see [[Local SSDs]] here", () => null);
    assert.equal(out, "see Local SSDs here");
  });

  it("keeps link when target resolves", () => {
    const out = wikilinksToMd("see [[AI Agent]]", () => "AI Agent");
    assert.match(out, /\[AI Agent\]\(wiki:AI%20Agent\)/);
  });
});
