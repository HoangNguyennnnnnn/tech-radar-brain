---
confidence: low
created: 2026-06-20
ingested_at: '2026-07-24'
ingested_hash: 952696cc21bc4ff9bcc8f8b3040108088d052da5
source: https://github.com/zhangpelf/wiki-compiler
status: draft
tags:
- type/web-capture
type: web-capture
wiki_status: ingested
---

# GitHub - zhangpelf/wiki-compiler · GitHub

> Nguồn: https://github.com/zhangpelf/wiki-compiler

Skip to content 
 Navigation Menu 
 Toggle navigation 
 
 
 
 Sign in Appearance settings 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Search or jump to... 
 Search code, repositories, users, issues, pull requests... 
 Search 
 
 
 
 Clear 
 
 
 
 
 Search syntax tips 
 
 
 
 
 
 
 
 Provide feedback 
 
 
 
 
 We read every piece of feedback, and take your input very seriously. 
 Include my email address so I can be contacted 
 Cancel Submit feedback 
 Saved searches 
 Use saved searches to filter your results more quickly 
 
 
 
 
 
 
 Name 
 Query 
 To see all available qualifiers, see our documentation . 
 
 
 
 
 Cancel Create saved search 
 
 Sign in 
 Sign up Appearance settings 
 
 Resetting focus 
 
 
 
 You signed in with another tab or window. Reload to refresh your session. You signed out in another tab or window. Reload to refresh your session. You switched accounts on another tab or window. Reload to refresh your session. Dismiss alert 
 
 
 {{ message }} 
 
 
 
 
 zhangpelf / wiki-compiler Public 
 
 Notifications You must be signed in to change notification settings 
 Fork 7 
 Star 48 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 zhangpelf/wiki-compiler 
 
 
 
 
 main 
 
 
 
 Branches Tags 
 
 
 
 
 Go to file 
 
 Code Open more actions menu 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 Latest commit 
 
 
 History 
 10 Commits 
 10 Commits 
 
 
 
 scripts 
 
 
 
 scripts 
 
 
 
 
 
 
 wiki 
 
 
 
 wiki 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 ROADMAP.md 
 
 
 
 ROADMAP.md 
 
 
 
 
 
 
 SKILL.md 
 
 
 
 SKILL.md 
 
 
 
 
 
 
 VK_SPECIFICATION.md 
 
 
 
 VK_SPECIFICATION.md 
 
 
 
 
 
 
 WORK_SUMMARY.md 
 
 
 
 WORK_SUMMARY.md 
 
 
 
 
 
 
 Wiki-Compiler-V2-Architecture.md 
 
 
 
 Wiki-Compiler-V2-Architecture.md 
 
 
 
 
 
 
 test_files_argument.sh 
 
 
 
 test_files_argument.sh 
 
 
 
 
 
 
 wiki_compiler_execution_plan.md 
 
 
 
 wiki_compiler_execution_plan.md 
 
 
 
 
 
 
 View all files 
 
 Repository files navigation 
 
 
 🧠 Wiki Compiler V3: 纯血学术级 Agent 知识编排引擎 
 
 复刻 Andrej Karpathy 的 LLM 知识库理念，终结“只记不读”的数字化囤积症 
 基于 VK Spec 1.0 协议，实现从原始素材到学术综述的全自动闭环。 
 
 🌟 缘起：笔记是 LLM 的领地 
 
 Andrej Karpathy 曾指出： 不要再痛苦地手写笔记！ 现在的研究流应该是： 
 粗暴地搜集资料（ raw/ ）。 
 让 LLM 作为“编译器”，利用 Map-Reduce 范式将其提炼、互联、归档（ wiki/ ）。 
 让它在深夜“沉思”，自动生成跨领域的 Insight 。 
 Wiki Compiler V3 不仅 1:1 实现了这一构想，更确立了个人知识库的自动化工业标准。 
 🔥 V3 核心革命性特性 
 
 1. 📍 精准编织：Weaver 2.1 (Map-Reduce) 
 
 不再仅仅依赖算法推荐！V3 引入了 --files 手动指定模式 。你可以对 Agent 下令：“针对这 5 篇特定文献进行交叉论证。” 
 学术级综述 ：通过 Map-Reduce 任务流，并自动执行**“句级溯源 (LSC)”**——每一句结论必带 [[引文]] ，彻底告别 AI 幻觉。 
 2. 🌌 深夜“做梦”机制 (Nightly Dreaming) 
 
 触发 /wiki-dream ，Agent 进入沉思模式： 
 主动巡逻 ：扫描遗忘处理的生数据。 
 灵感碰撞 ：在看似无关的知识点之间寻找“弱连接”，结晶产生全新的 Insight.md 系节点。 
 3. 🛡️ VK Spec 1.0 协议守卫 
 
 确立了行业领先的 Wiki Compiler Specification ： 
 目录标准化 ：强制 raw/ , wiki/ , .meta/ 三层拓扑。 
 成熟度模型 ：定义从 stub 到 authoritative 的笔记生命周期，让你的二楼大脑具备类似 WikiPedia 的严谨性。 
 4. 🚀 幂等增量编译 (Idempotent Sync) 
 
 哈希防重叠引擎。无论执行多少次 /wiki-compiler ，系统只处理新增或修改后的文件，绝不让内容“滚雪球”式冗余。 
 
 测试结果，可以在wiki-weaver加上具体的标签，这里没有输入任何指标得到的结果 
 🛠 工作流机理 (VK Workflow) 
 
 graph TD
 A[🗂️ 粗暴扔进 raw/ 目录] --> B{/wiki-compiler};
 B -->|VK Spec 校验| C[🤖 增量编译、提炼实体];
 C --> D[💾 存入 Obsidian wiki/];
 D --> E[📊 生成 YAML / Mermaid / Marp];
 
 Z[💤 Agent 休息时间] -.-> F{/wiki-dream};
 F -.-> G[1. 捕捉遗忘数据];
 F -.-> H[2. 寻找跨领域弱连接];
 H -.-> I[⭐ 生成洞察 Insight.md];

 W[📚 深度综述需求] -.-> J{/wiki-weaver};
 J -.-> K[Map: 精准/自动 萃取碎片];
 K -.-> L[Reduce: 聚类共识与学术分歧];
 L -.-> M[Synthesis: 强约束句级溯源文档]; 
 
 Loading 🚀 极简起手式 (Quick Start) 
 
 Clone 本仓库 并集成到你的 AI 工作流中。 
 设定路径 ：指定你的 raw/ 资料库与 wiki/ 知识库。 
 开始编译 ：对话框输入 /wiki-compiler 。 
 深夜做梦 ：通过 /wiki-dream 发现你笔记库中沉睡的价值。 
 精准综述 ：使用 /wiki-weaver --files "A.md,B.md" 开展你的课题研究。 
 🗺️ 未来路线图 (Roadmap) 
 
 V3.1 ：矛盾检测引擎（自动识别文献间的观点冲突）。 
 V3.2 ：知识图谱持久化（支持图语义查询）。 
 V4.0 ：知识蒸馏（将笔记库转化为本地模型的微调数据集）。 
 "I rarely touch the wiki directly. It's the domain of the LLM." – Andrej Karpathy Wiki Compiler V3 让这句话成为了现实。 
 🔗 GitHub 仓库 ： zhangpelf/wiki-compiler 
 
 
 
 
 
 
 
 
 About 
 No description, website, or topics provided. 
 Resources 
 Readme 
 Uh oh! 
 There was an error while loading. Please reload this page . 
 
 
 
 
 
 Activity 
 Stars 
 48 stars 
 Watchers 
 1 watching 
 Forks 
 7 forks 
 Report repository 
 
 
 
 Releases 
 No releases published 
 
 
 Packages 0 
 
 
 
 
 
 
 
 
 
 Uh oh! 
 There was an error while loading. Please reload this page . 
 
 
 
 
 
 
 
 Contributors 
 
 
 
 
 
 
 Uh oh! 
 There was an error while loading. Please reload this page . 
 
 
 
 
 
 
 
 Languages 
 
 Python 95.6% 
 Shell 4.4% 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 You can’t perform that action at this time.