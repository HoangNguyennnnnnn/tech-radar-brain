/**
 * Smoke: stub radar → personal full page (system wikilink fix).
 * Run: node --experimental-strip-types scripts/smoke_readpage.mts
 */
import { readPage } from "../lib/vault.ts";
import { VAULTS } from "../lib/config.ts";

const opts = {
  personalDir: VAULTS.personal.dir,
  personalName: VAULTS.personal.name,
};

const p = await readPage(VAULTS.radar.dir, VAULTS.radar.name, "AI Agent", opts);
if (!p.found || !p.fromStub || (p.html?.length ?? 0) < 80) {
  console.error("FAIL stub follow", {
    found: p.found,
    fromStub: p.fromStub,
    htmlLen: p.html?.length,
  });
  process.exit(1);
}

const hashed = await readPage(
  VAULTS.radar.dir,
  VAULTS.radar.name,
  "AI Agent#section",
  opts,
);
if (!hashed.found) {
  console.error("FAIL hash strip");
  process.exit(1);
}

console.log("SMOKE_OK", {
  title: p.title,
  fromStub: p.fromStub,
  htmlLen: p.html.length,
});
