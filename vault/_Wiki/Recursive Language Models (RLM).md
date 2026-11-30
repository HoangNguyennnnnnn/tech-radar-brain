---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-11-30'
status: draft
source_count: 1
aliases:
- RLM
- Recursive Language Model
- RLM-Qwen3-8B
summary: Mô hình suy luận coi prompt dài là môi trường (biến trong REPL), cho LLM
  viết code chia nhỏ và tự gọi đệ quy trên từng lát; xử lý đầu vào gấp ~100× cửa sổ
  ngữ cảnh.
---

# Recursive Language Models (RLM)

**Recursive Language Models (RLM)** là một mô hình suy luận tổng quát (Alex L. Zhang, Tim Kraska, Omar Khattab — MIT; poster NeurIPS 2026) để LLM xử lý **prompt dài tuỳ ý** dưới góc **mở rộng tính toán lúc suy luận**: coi prompt dài là **một phần của môi trường bên ngoài**, cho LLM **xem xét, phân rã bằng chương trình, và tự gọi đệ quy** trên các lát của prompt [RLM, arXiv 2512.24601](https://arxiv.org/abs/2512.24601). Code: [github.com/alexzhang13/rlm](https://github.com/alexzhang13/rlm).

## Vấn đề

Cửa sổ ngữ cảnh có hạn (GPT-5: **272K** token), và ngay trong cửa sổ, chất lượng tụt khi tác vụ vừa dài vừa dày thông tin (xem [[Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)]]). Các scaffold phổ biến — nén ngữ cảnh (compaction), agent code kiểu CodeAct, agent CLI như [[Claude Code]]/OpenCode — hoặc vẫn nhét prompt vào cửa sổ, hoặc chỉ uỷ thác được vài việc con nói thành lời.

## Phương pháp

Prompt được giữ là **một biến trong Python REPL**; model gốc chỉ thấy metadata (độ dài, đoạn đầu), viết code để soi/biến đổi các phần của prompt, dựng kết quả vào biến mới, và **gọi sub-RLM trong vòng lặp** khi cần. Chỉ metadata của stdout quay lại ngữ cảnh gốc. Ba lựa chọn thiết kế then chốt (handle biểu tượng, output qua biến, đệ quy biểu tượng) ở [[Thiết kế scaffold RLM (prompt là biến, đệ quy biểu tượng)]].

## Kết quả chính

Abstract: RLM xử lý đầu vào **lớn hơn cửa sổ ngữ cảnh tới hai bậc độ lớn**, và kể cả với prompt ngắn hơn vẫn hơn hẳn LLM frontier gốc và các scaffold phổ biến — với GPT-5, trung vị qua các benchmark: hơn **26%** so với compaction, **130%** so với CodeAct có sub-call, **13%** so với Claude Code — với chi phí tương đương.

Trích bảng chính (GPT-5, sub-call tới GPT-5-mini; chi phí API trung bình trong ngoặc; * = có lúc chạm giới hạn ngữ cảnh):

| Phương pháp | CodeQA | BrowseComp+ (1K) | OOLONG | OOLONG-Pairs (F1) |
|---|---|---|---|---|
| Model gốc | 24.0* ($0.13) | 0.0* | 44.0 ($0.14) | 0.1 ($0.16) |
| CodeAct (+ BM25) | 22.0* ($0.06) | 51.0 ($0.71) | 38.0 ($0.61) | 24.7 ($0.75) |
| Compaction agent | 58.0 ($1.31) | 70.5 ($0.57) | 46.0 ($0.13) | 0.1 ($0.13) |
| OpenCode (+ context offloading) | 64.0 | 94.0 | 52.0 | 4.8 |
| RLM depth=0 | 58.0 ($0.18) | 88.0 ($0.44) | 36.0 ($0.37) | 43.9 ($0.69) |
| RLM depth=1 | 62.0 ($0.11) | 91.3 ($0.99) | 56.0 ($0.43) | 58.0 ($0.33) |
| RLM depth=2 | 66.0 ($0.15) | 92.0 ($0.55) | 56.5 ($1.10) | 65.5 ($0.33) |
| RLM depth=3 | 58.0 ($0.15) | 92.0 ($0.51) | 58.0 ($0.51) | 76.0 ($0.39) |

Đối chứng Claude Opus 4.1: Claude Code 12.0* / 0.0* / 40.2 / 0.1; Claude Code (+ context offloading) 62.0 / 84.0 / 48.0 / 6.5.

Các quan sát:
1. **Mở rộng tới chế độ 10M+ token.** BrowseComp-Plus (1K): ước tính tuyến tính cho GPT-5-mini đọc 6–11M token là **$1.50–$2.75**, còn RLM(GPT-5, depth=1) trung bình **$0.99** và hơn cả baseline compaction lẫn truy hồi **trên 29%**.
2. **REPL cần cho đầu vào dài; đệ quy cần cho đầu vào dày thông tin.** RLM depth=0 và agent code đã vượt được giới hạn ngữ cảnh; trên CodeQA với Qwen3-Coder-480B-A35B, depth=0 còn hơn mọi biến thể có sub-call. Nhưng ở OOLONG/OOLONG-Pairs, gọi đệ quy theo chương trình là bắt buộc.
3. **Chi phí tương đương**: trung vị một lượt RLM rẻ hơn trung vị lượt model gốc, nhưng trung bình đắt hơn do vài quỹ đạo ngoại lai loay hoay không ra đáp án.
4. **Suy luận dài hơn, không chỉ ngữ cảnh dài** — LongCoT-mini (bài toán ghép từ nhiều bài con phụ thuộc nhau):

| Model | Tổng | MATH | CHEM | CS | LOGIC | CHESS |
|---|---|---|---|---|---|---|
| GPT-5.2 (gốc) | 38.7 | 26.0 | 37.0 | 40.4 | 53.6 | 36.6 |
| RLM (GPT-5.2, depth=1) | 50.6 | 5.6 | 50.0 | 11.0 | 86.7 | 93.0 |
| RLM + gợi ý phân rã | 65.6 | 32.0 | 52.0 | 46.0 | 99.0 | 99.0 |

## Huấn luyện RLM gốc

**RLM-Qwen3-8B** — Qwen3-8B fine-tune (rejection fine-tuning) trên quỹ đạo của RLM(Qwen3-Coder-480B-A35B) ở một tập nhỏ không liên quan (LongBenchPro) — hơn Qwen3-8B gốc trung bình **28.3%** và tiến gần GPT-5 gốc ở ba tác vụ ngữ cảnh dài; suy luận rẻ hơn và **nhanh hơn trên 3×** nhờ ít quyết định sai. Huấn luyện còn **tổng quát hoá theo độ dài**: Qwen3-4B-Instruct học bằng RLVR trên split 64K token / 2 needle của MRCRv2 tổng quát lên split 1M token / 8 needle.

## Phân tích quỹ đạo

Model chạy như RLM thường **dò trước, rồi phân rã** thành việc con cho lời gọi đệ quy; ví dụ trên BrowseComp-Plus dùng hiểu biết sẵn có để thu hẹp không gian tìm bằng code. **Lần phân rã đầu tiên** ảnh hưởng mạnh tới kết quả; ví dụ quỹ đạo RLM in-context trong system prompt cải thiện rõ cả khi ví dụ không liên quan tác vụ. RLM(Qwen3-Coder) mắc **lỗi cú pháp** nhiều hơn RLM(GPT-5) — lý do độ sâu đệ quy cao hơn lại tệ hơn với Qwen3-Coder (lỗi lan xuống lời gọi con).

## Hạn chế

Còn thiếu đánh giá trên tác vụ ngữ cảnh dài khó và tự nhiên hơn, và cơ chế **guardrail** cho RLM; độ phức tạp thêm vào có thể gây tác dụng phụ như **chi phí lời gọi con bùng nổ**. Gọi con bất đồng bộ và REPL sandbox có thể giảm thời gian/chi phí nhưng thêm phức tạp [RLM, arXiv 2512.24601](https://arxiv.org/abs/2512.24601).

> [!note] Đối chiếu với Second Brain (không từ nguồn)
> Đường đọc MCP từ 2026-11-30 áp tinh thần "prompt dài là môi trường": `wiki_read`/`wiki_ingest` trả nguồn dài theo **lát** kèm `next_offset` thay vì nhồi nguyên văn (paper 160 KB từng làm client MCP từ chối phản hồi). Bước tiếp theo đã đề xuất: ingest đệ quy cho nguồn ≥2.000 từ — lượt dàn ý, rồi mỗi mục một lời gọi con ra trang khái niệm.

## Liên quan
- [[Frontier LLMs]]
- [[RepLiQA Benchmark và Cấu hình Thực nghiệm Hệ thống]]
- [[Thiết kế scaffold RLM (prompt là biến, đệ quy biểu tượng)]]
- [[Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)]]
- [[Long-Context Language Model Inference]]
- [[Context Bottleneck]]
- [[Runtime Context Management (agent tìm kiếm dài hơi)]]
- [[Direct Corpus Interaction (DCI)]]