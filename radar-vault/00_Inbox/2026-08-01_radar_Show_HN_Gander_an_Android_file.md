---
type: rss-capture
created: 2026-08-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/mokshablr/gander
published: "Fri, 31 Jul 2026 05:45:13 +0000"
---

# Show HN: Gander, an Android file viewer that asks for no permissions

> Nguồn: https://github.com/mokshablr/gander · 📅 Fri, 31 Jul 2026 05:45:13 +0000

Hi HN, I built an Android file viewer that opens PDF, Word, Excel, PowerPoint, images, video, audio, Markdown and code, and asks for no permissions at all. I have always been uneasy about opening files people send me. On Android you either install a 400 MB office suite and sign in or use a small free viewer that wants storage access and ends up uploading your file to a server to render it. Also the hassle of having to download different apps for different file formats was really annoying. Gander holds no permissions, not even INTERNET so the OS itself guarantees the file cannot leave the phone. PDFs use Pdfium, media uses Media3, and Office formats are rendered by bundled JS libraries in a WebView and so no request goes to any server. It is a viewer only. Complex PowerPoint decks come out approximately right, spreadsheet charts are not drawn, and old binary .doc and .ppt are unsupported. I'll work on it as issues come up :P It is 14 MB, MIT licensed and uploaded on Github releases. Do try it! I would love some feedback especially on files that render badly or need new support. 
 Comments URL: https://news.ycombinator.com/item?id=49119425 
 Points: 188 
 # Comments: 65
