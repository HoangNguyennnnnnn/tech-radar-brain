---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260505242_Beyond_Semantic_Similarity_Ret
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- DCI
- Truy cập kho trực tiếp
- DCI-Agent
summary: Agent tra thẳng kho thô bằng công cụ terminal (grep, đọc file, script) thay
  cho retriever top-k; thắng sparse/dense/rerank ở tìm kiếm agentic (NeurIPS 2026).
---

# Direct Corpus Interaction (DCI)

**Direct Corpus Interaction (DCI)** là cách để agent ngôn ngữ **tìm thẳng trên kho văn bản thô** bằng công cụ terminal đa dụng — `grep`/`rg` (khớp chính xác hoặc regex), `find`/`glob` (định vị file), đọc file có chọn lọc, script nhỏ — **không** [[Thuật toán — Embeddings (EmbeddingGemma)|embedding model]], **không** vector index, **không** retrieval API. Đề xuất trong paper *Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction* (Zhuofeng Li và cộng sự, có Jimmy Lin, Wenhu Chen, Yejin Choi, James Zou, Jiawei Han; poster NeurIPS 2026) [DCI, arXiv 2605.05242](https://arxiv.org/abs/2605.05242).

## Vấn đề: giao diện similarity là nút cổ chai của tìm kiếm agentic

Retriever thưa hay dày đều phơi kho qua **một giao diện similarity cố định**: nén mọi truy cập vào một bước top-k trước khi suy luận. Với tìm kiếm agentic, giao diện này thành nút cổ chai vì khó diễn đạt các thao tác: **ràng buộc từ vựng chính xác**, **ghép nhiều manh mối yếu**, kiểm tra ngữ cảnh cục bộ, và tinh chỉnh giả thuyết nhiều bước. Bằng chứng bị lọc bỏ ở bước top-k thì suy luận mạnh đến đâu ở hạ nguồn cũng không lấy lại được [DCI, arXiv 2605.05242](https://arxiv.org/abs/2605.05242).

Hai mô thức được so sánh:

| | Truy cập qua retriever | DCI |
|---|---|---|
| Chuẩn bị | Index offline + retriever | Không index (kho thay đổi vẫn dùng ngay) |
| Agent thấy gì | Danh sách top-k (snippet ngắn + ID) | Output công cụ: đoạn khớp + ngữ cảnh, đường dẫn, số đếm, metadata |
| Thao tác | Viết lại query rồi gọi lại | grep / regex / đọc file / script, ghép tự do |

## Phương pháp: hai scaffold

- **DCI-Agent-Lite** — scaffold tối giản dựa trên Pi, chỉ có `bash` và `read`, kèm lớp [[Runtime Context Management (agent tìm kiếm dài hơi)|quản lý ngữ cảnh lúc chạy]]; **không** có module truy hồi nào (không index, không dense retriever, không reranker) để cô lập riêng hiệu ứng của giao diện. Base model: [[GPT-5]].4 nano (reasoning effort high).
- **DCI-Agent-CC** — dùng [[Claude Code]] làm CLI agent có sẵn (tắt web-search, web-fetch, subagent; chặn thư mục dữ liệu để tránh lộ đáp án). Base model: Claude Sonnet 4.6 (effort medium). Cả hai giới hạn 300 lượt.

## Kết quả

**Agentic search ([[BrowseComp-Plus]])** — cùng backbone Sonnet 4.6, thay Qwen3-Embedding-8B bằng DCI: độ chính xác **69.0% → 80.0%** (+11.0 điểm), chi phí **$1,440 → $1,016** (−29.4%); vượt cả baseline truy hồi mạnh nhất GPT-5 + Qwen3-Embedding-8B (71.7%) **+8.3 điểm**. DCI-Agent-Lite đạt **62.9%** với chi phí chỉ **$93**, ngang o3 + Qwen3-Embedding-8B (66.0%) mà rẻ hơn **$647** [DCI, arXiv 2605.05242](https://arxiv.org/abs/2605.05242).

**[[Multi-hop Question Answering (QA)|Multi-hop QA]]** (kho Wikipedia 2018; baseline index bằng E5):

| Model | NQ | Trivia | Bam. | Hotpot | 2Wiki | MuSiQue | Avg. |
|---|---|---|---|---|---|---|---|
| ASearcher-Local-14B (baseline mạnh nhất) | 56 | 58 | 62 | 58 | 56 | 24 | 52.3 |
| DCI-Agent-Lite (GPT-5.4 nano) | 72 | 84 | 72 | 72 | 68 | 40 | 68.0 |
| DCI-Agent-CC (Sonnet 4.6) | 78 | 96 | 80 | 88 | 82 | 74 | 83.0 |

Lợi thế lớn nhất ở câu đa-hop: so với ASearcher-Local-14B, DCI-Agent-CC hơn 30 điểm trên [[HotpotQA (Benchmark)|HotpotQA]], 26 trên [[2WikiMultiHopQA (Benchmark)|2Wiki]], 50 trên [[MuSiQue (Benchmark)|MuSiQue]].

**IR ranking** (BRIGHT: Biology, Earth Science, Economics, Robotics; BEIR: ArguAna, SciFact) — NDCG@10 trung bình: DCI-Agent-CC **68.5**, DCI-Agent-Lite **56.7**, baseline truy hồi mạnh nhất ReasonRank-32B **47.0** (+21.5 và +9.7 điểm).

## Vì sao DCI thắng — không phải nhờ tìm được nhiều tài liệu hơn

Trên 830 câu BrowseComp-Plus (cùng Sonnet 4.6), DCI-Agent-CC đúng **176** câu mà agent truy hồi sai, ngược lại chỉ **76**. Trong 176 câu đó chỉ **34** là retriever không lấy được tài liệu gold nào; **142** câu retriever đã lấy được ít nhất một gold — gồm 83 ca "đứt chuỗi" (lấy được một phần, thiếu bằng chứng cho hop kế) và 59 ca "có đủ mà không dùng được" (recall = 100). Phân bố công cụ của DCI-Agent-CC: Bash 62.4%, Grep 33.0%; trong Bash: tìm chuỗi nối tiếp 22.3%, nhìn ngữ cảnh cục bộ 18.0%, regex 17.0%, định vị file 14.0%, **đọc nguyên tài liệu chỉ 9.1%** [DCI, arXiv 2605.05242](https://arxiv.org/abs/2605.05242).

Phân tích quỹ đạo (xem [[Coverage và Localization (đánh giá quỹ đạo truy hồi)]]): DCI **phủ ít tài liệu gold hơn** nhưng **khoanh vùng bằng chứng tốt hơn nhiều** — tìm được một tài liệu hữu ích đủ thường xuyên rồi khai thác sâu nó.

## Công cụ tối thiểu đã đủ: "read + grep"

Ablation bộ công cụ (100 câu BrowseComp-Plus, GPT-5.4 nano):

| Cấu hình | Số tool TB | Chi phí/câu ($) | Acc. |
|---|---|---|---|
| Retrieval BM25 | 19 | 0.0527 | 32 |
| Retrieval Qwen3-Embedding-8B | 18 | 0.0498 | 45 |
| DCI **read + grep** (L4) | 19 | 0.0355 | **61** |
| DCI bash mở (L4) | 35 | 0.1021 | 73 |

Chỉ cần đọc file + grep đã hơn retriever embedding **16 điểm** với cùng số lượt gọi công cụ và rẻ hơn; bash đầy đủ thêm 12 điểm nhưng gấp đôi số lượt và chi phí.

## Hạn chế: chi phí tăng vọt theo độ rộng kho

DCI mở rộng tốt theo **độ sâu** tìm kiếm nhưng tốn kém nhanh theo **độ rộng**. Nới kho BrowseComp-Plus từ 100K lên 200K tài liệu (thêm nhiễu FineWeb): số tool/câu **38.5 → 86.9**, độ trễ và chi phí hơn gấp đôi, độ chính xác giảm **13.6 điểm**. Ở 400K tài liệu: còn **37.5%**, trung bình **122.4** lượt gọi, 20 câu chạm trần ngân sách công cụ. Tức là: tìm được "điểm neo" đầu tiên ngày càng đắt khi không gian ứng viên phình ra.

> [!note] Áp dụng trong hệ này (không từ nguồn)
> Second Brain có tool MCP `wiki_grep` (2026-11-30): grep chuỗi/regex trên trang wiki và nguồn thô, trả từng dòng khớp + đường dẫn để `wiki_read` đọc tiếp — đúng cấu hình "read + grep" ở trên. Để tránh chi phí theo độ rộng kho, phần nguồn thô lọc trước qua chỉ mục sqlite trước khi chạy regex.

## Liên quan
- [[Direct Corpus Interaction (DCI) — Bảng số liệu (nguồn)]]
- [[Runtime Context Management (agent tìm kiếm dài hơi)]]
- [[Coverage và Localization (đánh giá quỹ đạo truy hồi)]]
- [[Agentic RAG]]
- [[Information retrieval]]
- [[HotpotQA (Benchmark)]]
- [[MuSiQue (Benchmark)]]
- [[2WikiMultiHopQA (Benchmark)]]