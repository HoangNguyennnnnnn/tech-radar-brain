---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/context-dot-dev/slopsans
published: "2026-12-22T22:20:32Z"
signal: stars 595
---

# context-dot-dev/slopsans

> Nguồn: https://github.com/context-dot-dev/slopsans · 📅 2026-12-22T22:20:32Z

⭐ 595 (repo tạo 2026-12-22) · Python — An OpenType font that underlines AI clichés as you type. Try it locally in your browser.

Branches Tags 

Open more actions menu 

Latest commit 

History 
11 Commits 
11 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| dist | dist | dist | | |
| docs/ assets | docs/ assets | docs/ assets | | |
| eval | eval | eval | | |
| playground | playground | playground | | |
| source | source | source | | |
| training | training | training | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| CITATION.cff | CITATION.cff | CITATION.cff | | |
| DESIGN.md | DESIGN.md | DESIGN.md | | |
| README.md | README.md | README.md | | |
| build.py | build.py | build.py | | |
| positioning.py | positioning.py | positioning.py | | |
| requirements.txt | requirements.txt | requirements.txt | | |
| typography.py | typography.py | typography.py | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

A font that underlines AI clichés as you type. Paste a draft, spot the stock phrases, and decide what sounds like you. 
Open editor · Watch Spare Key (1:14) · Install · Benchmarks · How it works 

Type Let that sink in . Now add to the sand directly after the last letter. The underline disappears as soon as “in” becomes “into.” 
The font does this with OpenType contextual alternates. The editor saves drafts in this browser, counts words and checks the first 160 words of drafts of at least 45 words. Your text stays in the browser. Open Examples for five editable drafts, or use Drafts to import Markdown or plain text. Export downloads a copy or opens the print dialog for PDF. The offline editor also has optional passage scorers distilled from DualDet-v3-9B by EcoGPT . 
Install 

On your computer , download SlopSans.ttf , open it, and choose Install . Select a draft in an editor that supports contextual alternates and switch its font to Slop Sans. Switch back to your usual typeface when you're done. 
On the web , put SlopSans.woff2 beside your stylesheet. 
@font-face { font-family : "Slop Sans" ; src : url ( "./SlopSans.woff2" ) format ( "woff2" ) ; } . draft { font-family : "Slop Sans" , sans-serif ; font-feature-settings : "calt" 1 ; letter-spacing : normal ; line-height : 1.5 ; } 
Chrome on macOS is the tested reference. Some apps disable contextual alternates, split phrases at line breaks, or display the underline in monochrome. 
Run locally 

For the Next.js editor, run these commands from the repository root with Node.js 24. 
cd playground
npm ci
npm run dev 
Open localhost:3000 . The app copies the font, film, captions and benchmark report at startup. Run npm run build for a static site in playground/out/ . 
For the full offline editor, open dist/index.html in Chrome after cloning the repository. Choose Tech to try a longer sample. The optional MiniLM model loads only when selected. 
Benchmarks 

We tested 432 distinct synthetic English sentences. We used one of the two sets to develop the phrase rules, so these counts measure regression coverage. 

| What the font did | Count |
|---|---|
| Underlined the entire target phrase | 165 of 215 |
| Underlined only part of the target | 12 of 215 |
| Missed the target entirely | 38 of 215 |
| Flagged a control sentence | 2 of 217 | 
A full match can include extra words. On the separate 100-target set, full matches stayed at 55 with two false alarms on 100 controls. The evaluation report includes individual examples. 
The passage scorer checks longer drafts. We measured the share of machine-written passages caught while allowing each model to flag at most 1% of human passages. We set thresholds separately for each row and model. 

| Passages | Slop Sans | EcoGPT |
|---|---|---|
| Six sources used for selection, 1,850 pairs | 62.8% | 61.0% |
| HAPE reserve after overlap filtering, 485 pairs | 91.3% | 33.8% | 
With exactly 17 human flags each on the six sources, Slop Sans caught 1,127 passages and EcoGPT caught 1,129. With three each on the reserve, Slop Sans caught 426 and EcoGPT caught 164. The reserve tests new documents from a familiar corpus. The editor uses a fixed threshold that flagged 47 of 1,850 human passages across the six sources. Neither a score nor an underline establishes authorship. 
Training and evaluation methods · Benchmark results · Film download · English captions 
Credits 

Slop Sans uses Inter outlines under the SIL Open Font License . Keep the EcoGPT attribution license and third-party notices with redistributed files. The film uses a fictional example and synthetic narration. 
Citation 

If you use Slop Sans or its benchmark results in your work, please cite Michael Ryaboy at Context.dev . 
@misc { ryaboy2026slopsans , author = { Ryaboy, Michael } , title = { {Slop Sans}: A Font That Underlines {AI} Clichés as You Type } , year = { 2026 } , url = { https://github.com/context-dot-dev/slopsans } , note = { Context.dev } } 

About 
An OpenType font that underlines AI clichés as you type. Try it locally in your browser. 
slopsans.context.dev 
Resources 
Readme 

Activity 
Custom properties 

Stars 
595 stars 
Watchers 
1 watching 
Forks 
15 forks 

Report repository 

Releases 

Packages 

Used by 

Contributors 

Languages
