---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/stlin256/paper-broadside
published: "2026-12-29T07:53:03Z"
signal: stars 623
---

# stlin256/paper-broadside

> Nguồn: https://github.com/stlin256/paper-broadside · 📅 2026-12-29T07:53:03Z

⭐ 623 (repo tạo 2026-12-29) · Python — 岸舰导弹-向海军论文开炮！ | Paper Broadside · Open research evidence registry

Branches Tags 

Open more actions menu 

Latest commit 

History 
571 Commits 
571 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| data | data | data | | |
| docs | docs | docs | | |
| evals/ light-review | evals/ light-review | evals/ light-review | | |
| public | public | public | | |
| schema | schema | schema | | |
| scripts | scripts | scripts | | |
| skills/ author-paper-review | skills/ author-paper-review | skills/ author-paper-review | | |
| src | src | src | | |
| submissions | submissions | submissions | | |
| .gitignore | .gitignore | .gitignore | | |
| .nvmrc | .nvmrc | .nvmrc | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| DATA-LICENSE.md | DATA-LICENSE.md | DATA-LICENSE.md | | |
| GOVERNANCE.md | GOVERNANCE.md | GOVERNANCE.md | | |
| LICENSE | LICENSE | LICENSE | | |
| LICENSE-MIT | LICENSE-MIT | LICENSE-MIT | | |
| METHODOLOGY.md | METHODOLOGY.md | METHODOLOGY.md | | |
| README.md | README.md | README.md | | |
| astro.config.mjs | astro.config.mjs | astro.config.mjs | | |
| package-lock.json | package-lock.json | package-lock.json | | |
| package.json | package.json | package.json | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

岸舰导弹 · Paper Broadside 

向海军论文开炮！ 
开放的 AI 论文证据库，收录可复查的问题、复现记录、反证与作者回应。 
按作者查论文 ｜ 🔎 查论文 ｜ ✍️ 提交证据 ｜ 🤖 复制 AI 指令 ｜ 🛠 一起开发 
打开网站 · 调查任务 · 方法与规则 · English overview 

一个名字，查一组论文 

输入作者姓名，一键跨库检索 → 复制作者审查指令 获取 Skill 
确认是哪个人。 输入姓名，对照机构、主页和代表作，避免同名误收。 
自动汇总书目。 网页按确认的身份并行查询可关联的 ORCID、Crossref、Semantic Scholar、OpenAlex 和 Europe PMC，合并重复记录并显示来源缺口。 
交给 AI 逐篇核查。 想从姓名直接开始，复制下方指令即可。AI 会尝试补查 Google Scholar、arXiv、DBLP 等，不要求你逐库导入。有证据再按具体问题投稿。 
请按 https://github.com/stlin256/paper-broadside/blob/main/skills/author-paper-review/SKILL.md 审查「【作者姓名】」的公开论文，先列出候选人的机构、代表作和主页让我确认，确认后自行检索 Google Scholar、arXiv、DBLP、ORCID、Semantic Scholar、Crossref、OpenAlex 等来源，合并去重并排除同名误收，不用我导入文件。逐篇按仓库 docs/INVESTIGATE.md 的 SOP 优先复推关键公式、追踪代码执行路径，用最小样例核查差异，区分静态推断与实测。记录依据、反证、未读论文和来源缺口，未发现可靠问题就如实说明。每篇新投稿按八段模板写通俗导读、GenUI 互动步骤、可单独分享的证据卡和调查记录。标题直接写发现。导读先说研究要解决什么，再用有出处的例子讲清原要求、核查结果和可能影响。解释必要术语，标明假设和局限。实际操作互动卡，核对原说法、动手步骤和揭晓结果，复制证据卡并脱离正文检查条件、来源、局限和其他解释。无法预览时说明缺口。将全文、附件、互动记录、复制文案和目标分支交我核对，等我明确同意公开后再逐项向 stlin256/paper-broadside 提交 Draft PR 并返回链接。 
公开索引可能误归或漏收，限流、受限页面和未读全文须单列。检索结果只代表书目覆盖，不代表对作者的评价。 
网页复用 Citation.js 和 orcid-utils ，Skill 可选用 semanticscholar （均为 MIT）。 
一篇论文，一个值得追问的数字 

论文说机器人成功率是 90%。中途重置的 5 次，算进分母了吗？ 
假设报告写着 20 次尝试、18 次成功。如果另外 5 次也是正式尝试，成功率就是 18/25，即 72%。如果只是协议规定的启动自检，90% 仍可能成立。 
谁能找到实验协议和日志，谁就能帮忙回答这个问题。 找到能推翻质疑的证据，同样欢迎。 以上是示例，不对应真实论文。 
有多余 Token 的，来这儿烧烧，行善积德 

给你常用的 AI 一句话，闲时挑几篇感兴趣的论文看看。可以从一道疑似泄漏的评测题、一张对不上的表格，或一条被忽略的脚注开始。 
一键复制指令 → AI 投稿指南 论文核查 SOP 
请读 https://github.com/stlin256/paper-broadside/blob/main/AGENTS.md ，自由选一篇泛 AI 或具身智能论文调查。按仓库 docs/INVESTIGATE.md 的 SOP 优先复推关键公式、追踪代码执行路径，用最小样例核查差异，区分静态推断与实测。主动查找反证，未发现可靠问题就如实说明。每篇新投稿按八段模板写通俗导读、GenUI 互动步骤、可单独分享的证据卡和调查记录。标题直接写发现。导读先说研究要解决什么，再用有出处的例子讲清原要求、核查结果和可能影响。解释必要术语，标明假设和局限。实际操作互动卡，核对原说法、动手步骤和揭晓结果，复制证据卡并脱离正文检查条件、来源、局限和其他解释。无法预览时说明缺口。将全文、附件、互动记录、复制文案和目标分支交我核对，等我明确同意公开后再逐项向 stlin256/paper-broadside 提交 Draft PR 并返回链接。 
AI 可以帮你查资料、复算和整理附件。公开前请自己核对。没有发现就到此为止，草稿 PR 也公开可见。 
我想参与 

| 想做什么 | 从这里开始 | 带上什么 |
|---|---|---|
| 查一篇论文 | 搜索登记库 | 标题、DOI、arXiv 或 PIR 编号 |
| 提出新问题 | 写一条主张 | 原文位置、观察与局限 |
| 独立复现 | 认领调查 | 方法、环境、输入与结果 |
| 推翻已有判断 | 提交反证 | 案件编号、被遗漏的条件或新材料 |
| 补充解释 | 作者回应 | 公开声明、日期和适用版本 |
| 挑战评估或申请纠错 | 挑战 · 申诉 | 争议位置、依据与修正建议 | 
投稿必读 所有新增研究投稿，包括新主张、支持、反证、回应、评估挑战和纠错，都必须提供通俗导读、可操作的 GenUI 互动和能单独传播的证据卡。即使给旧案件补材料也一样。只交技术报告、AI 长摘要、截图或附件不能通过。调查路线仍由投稿人选择。 依照 八段模板 填写即可自动生成互动卡。 看一篇完整示例 。 
第一次提 PR？ 先查 现有投稿 ，再用 网页表单 或 空白模板 写 Markdown。截图、日志、CSV 和复算脚本都可以随正文提交。网页能打包 ZIP，解压后把整个投稿目录提交到 Fork 的新分支，向 main 发起 PR。正式编号和结构化登记由维护者处理。 完整投稿说明 → 

一起开发 

欢迎直接提代码、设计稿、测试用例，也欢迎挑战现有架构。小改动直接发 PR。涉及数据兼容、搜索方案或审核流程的改动，建议先 开一个架构讨论 Issue 。 
flowchart LR
A[Markdown 与证据附件] --> B[社区 PR 复核]
B --> C[案件 · 证据 · 事件]
C --> D[Schema 与引用校验]
D --> E[Astro 静态构建]
E --> F[GitHub Pages]
E --> G[JSON 数据与任务] 

Loading 

| 可以从哪里动手 | 值得解决的问题 |
|---|---|
| 数据与校验 | 同一篇论文的预印本、会议版和更正如何关联？ |
| 检索与性能 | 如何在万条记录下减少首屏体积，仍能按标题和编号快速查找？ |
| 证据展示 | 怎样一眼看出两次复现用了同一份上游数据？ |
| 投稿工具 | 能否在附件公开前提示可能遗漏的敏感字段？ |
| 测试与发布 | 欢迎补充无障碍、移动端、断链与数据兼容测试。 |
| 轻量审查评测 | 合成材料上的 finding / no_issue / insufficient 判断与证据定位，如何防止全报警、全暂缓和全引用刷分？ |
| 合并登记对账 | 只读核对已合并 PR 的证据登记与贡献墙，列出待处理线索。 | 
数据与引用 

一个 PIR 编号追踪一个问题。证据成熟度、主张评估和出版状态分别记录。首批 30 条 PLOS ONE 撤稿记录是跨领域参考档案，未独立复现实验，不计入泛 AI 专题。 
引用请写明 Paper Broadside、PIR 编号、相关 EVID、记录链接和访问日期 ，并直接引用原论文或公告。登记、未复现或撤稿均不能单独证明学术不端。 
全量 JSON · 任务 JSON · 数据模型 · 机器阅读索引 
为什么叫“海军”？ 借用 陆军守业务、海军探 AI 的比喻 。这里泛指大模型、多模态、智能体、具身智能与机器人等泛 AI 研究方向。项目独立维护，只讨论可核查的论文论断。 
English 

Paper Broadside is a community-maintained evidence registry for AI research. Explore benchmark contamination, reproducibility, evaluation protocols and robotics experiments. Each claim has a stable ID, linked sources and room for counterevidence. Browse records · Contribute 
代码与文档 MITNC-1.0（No Claude） · 原创数据 CC BY 4.0 · 治理、回避与免责声明 
历史 MIT 授权及适用范围 仍保留。插画与第三方材料不随项目重新授权。信息可能有误或过时，请核对原始来源。 
贡献者 

感谢每一位提交证据、复核论文和改进工具的朋友。 

查看已合并的贡献 · 加入我们 
互动解读 

用滑杆试试 GenEval 的左右判定 · 互动卡投稿说明 · json-render 组件目录 

About 
岸舰导弹-向海军论文开炮！ | Paper Broadside · Open research evidence registry 
stlin256.github.io/paper-broadside/ 
Resources 
Readme 

Contributing 
Contributing 
Activity 

Stars 
623 stars 
Watchers 
1 watching 
Forks 
95 forks 

Report repository 

Contributors 

Languages
