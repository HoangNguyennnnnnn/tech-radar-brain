---
type: guide
source_count: 3
sources:
- 2026-06-20_GitHub_-_zhangpelfwiki-compiler_GitHub
- '2026-06-21'
- 2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg
status: evergreen
tags:
- type/guide
- domain/dev
- case
updated: '2026-10-03'
---

# Case 8 — Propagation (lan toả sau update)

> [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 7 — Evolve (tự nối láng giềng)]] · sau: —

## Tình huống
Bạn vừa **đổi trang X** (merge/supersede). Các trang **trỏ tới X** có thể đang nhắc thông tin cũ →
cần rà lại = "cập nhật bộ nhớ lan toả" (retroactive update của [[A-MEM (Agentic Memory)]]).

## Xử lý — `pages_referencing(vault, title)`
Quét mọi trang, trả về những trang có **link tới X** trong thân (inbound links của X). `wiki_update` và
`wiki_supersede` **tự đính kèm** danh sách này dưới khoá `review_neighbors` → agent rà từng trang đó.

## Ví dụ thật (demo)
```
sau khi GraphRAG đổi:
pages_referencing('GraphRAG') = ['Đồ thị tri thức', 'Ứng dụng RAG']
→ 2 trang này nên được đọc lại xem có cần cập nhật theo GraphRAG không
```

## Vì sao quan trọng
Không có propagation → sửa 1 chỗ nhưng các trang khác vẫn "nhớ" cái cũ → bộ nhớ mâu thuẫn ngầm.
Đây là điểm khiến hệ thống giống **trí nhớ sống** chứ không phải kho tĩnh.

## Hàm & file
`wiki.pages_referencing` (`wiki.py`). MCP: trả trong `wiki_update`/`wiki_supersede` (`review_neighbors`).
Bổ trợ: [[Tool — Dream (Nightly Dreaming)]] tìm liên kết yếu trên toàn vault.

## Cập nhật [2026-07-25]

## Cập nhật từ truy vấn (Reactive CEGAR)

> Câu hỏi: nói cụ thể cách ingest là gì

**Fact đã pin:**
- [[Tool — Ingest & WiCER|Ingest]] là quy trình LLM đọc [[Raw sources|tài liệu thô]] từ thư mục `raw/`, phân tích nội dung, sau đó tự động tạo hoặc cập nhật các trang wiki (tóm tắt, thực thể, khái niệm) và cập nhật các tệp điều hướng như `index.md` và `log.md`.
- Quy trình này thường được thực hiện theo cơ chế "Two-Step [[Chain-of-Thought]]": Bước 1 (Analysis) LLM phân tích các thực thể, khái niệm và mâu thuẫn; Bước 2 (Generation) LLM dựa trên phân tích đó để tạo/cập nhật các tệp markdown trong thư mục `wiki/`.
- Hệ thống sử dụng cơ chế "SHA256 incremental cache" để băm nội dung tệp nguồn, giúp tự động bỏ qua các tệp không thay đổi nhằm tiết kiệm token và thời gian, đồng thời hỗ trợ hàng đợi nạp dữ liệu bền vững (persistent ingest queue) để xử lý tuần tự và tự động thử lại khi gặp lỗi.

Andrej Karpathy 曾指出： 不要再痛苦地手写笔记！ 现在的研究流应该是： 
 粗暴地搜集资料（ raw/ ）。 
 让 LLM 作为“编译器”，利用 Map-Reduce 范式将其提炼、互联、归档（ wiki/ ）。 
 让它在深夜“沉思”，自动生成跨领域的 Insight 。 
 [[Wiki Compiler]] V3 不仅 1:1 实现了这一构想，更确立了个人知识库的自动化工业标准。 
 🔥 V3 核心革命性特性

不再仅仅依赖算法推荐！V3 引入了 --files 手动指定模式 。你可以对 Agent 下令：“针对这 5 篇特定文献进行交叉论证。” 
 学术级综述 ：通过 Map-Reduce 任务流，并自动执行**“句级溯源 (LSC)”**——每一句结论必带 引文 ，彻底告别 AI 幻觉。 
 2. 🌌 深夜“做梦”机制 (Nightly Dreaming)

V3.1 ：矛盾检测引擎（自动识别文献间的观点冲突）。 
 V3.2 ：知识图谱持久化（支持图语义查询）。 
 V4.0 ：知识蒸馏（将笔记库转化为本地模型的微调数据集）。 
 "I rarely touch the wiki directly. It's the domain of the LLM." – Andrej Karpathy [[Wiki Compiler]] V3 让这句话成为了现实。 
 🔗 GitHub 仓库 ： zhangpelf/wiki-compiler

Activity 
 Stars 
 48 stars 
 Watchers 
 1 watching 
 Forks 
 7 forks 
 Report repository