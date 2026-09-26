---
type: rss-capture
created: 2026-09-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://cms-sfx-demo.apeleg.com/
published: "Thu, 24 Sep 2026 07:22:17 +0000"
---

# Show HN: Air-gapped file encryption as self-decrypting HTML page

> Nguồn: https://cms-sfx-demo.apeleg.com/ · 📅 Thu, 24 Sep 2026 07:22:17 +0000

Air-gapped file encryption packed into a single, self-decrypting HTML page. Repo: https://github.com/ApelegHQ/ts-cms-ep-sfx I was inspired by self-extracting archives. I wanted to share files with basically no dependencies. The goal was: 1. Something that didn't require any installation (assuming a web browser)
 2. Have a single file with no network that could self-decrypt
 3. Be fully auditable The second point is done by having (sort of(*)) reproducible builds and embedded OpenPGP signatures. The first point is made by cleverly manipulating the HTML structure so that it can decrypt without breaking the PGP signature. It can even decrypt using bare openssl (which was a design goal too, though getting the exact structure right took some work and bug reports). The third point is accomplished by the first two, and by the source being freely available. (*) Depends on the OS at the moment. 
 Comments URL: https://news.ycombinator.com/item?id=49827375 
 Points: 83 
 # Comments: 29
