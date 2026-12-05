---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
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

**Recursive Language Models (RLM)** (tên gọi khác: **Recursive Language Model**, **RLMs**) là một mô hình (paradigm) suy luận tổng quát cho các [[Large Language Model]] (Alex L. Zhang, Tim Kraska, Omar Khattab — MIT; poster NeurIPS 2026) hoạt động như một scaffold tại thời điểm suy luận xung quanh mô hình ngôn ngữ cơ sở $\mathcal{M}$ với kích thước ngữ cảnh tối đa $K$. Cơ chế này cho phép xử lý **prompt dài tuỳ ý** dưới góc **mở rộng tính toán lúc suy luận**: coi prompt dài là **một phần của môi trường bên ngoài**, cho LLM **xem xét, phân rã bằng chương trình, và tự gọi đệ quy** trên các lát cắt của prompt trước khi đưa ra đầu ra cuối cùng [RLM, arXiv 2512.24601](https://arxiv.org/abs/2512.24601). Code: [github.com/alexzhang13/rlm](https://github.com/alexzhang13/rlm).

## Vấn đề

Cửa sổ ngữ cảnh có hạn ([[GPT-5]]: **272K** token), và ngay trong cửa sổ, chất lượng tụt khi tác vụ vừa dài vừa dày thông tin (xem [[Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)]]). Các scaffold phổ biến — nén ngữ cảnh ([[Compaction agent]] / lossy context management), phân cấp bộ nhớ tường minh, agent code kiểu [[CodeAct]], agent CLI như [[Claude Code]]/OpenCode — hoặc vẫn nhét prompt vào cửa sổ, hoặc chỉ uỷ thác được vài việc con nói thành lời.

## Phương pháp

Khác với các chiến lược quản lý ngữ cảnh mất mát hoặc phân cấp bộ nhớ tường minh, RLM quản lý cửa sổ ngữ cảnh một cách ngầm định bởi chính LM bằng cách offload ngữ cảnh dưới dạng **một biến trong môi trường lập trình [[Python REPL in RLMs]]**. RLM tương tác với môi trường bên ngoài $\mathcal{E}$ bền vững và trả về chuỗi phản hồi $Y \in \Sigma^{\star}$ cho chuỗi prompt độ dài tuỳ ý $P \in \Sigma^{\star}$.

Trong REPL, prompt $P$ được đặt làm giá trị của một biến; model gốc chỉ thấy metadata (độ dài, đoạn đầu), viết mã (thường tương tác qua regex) để soi, biến đổi và phân rã các lát cắt của $P$, dựng kết quả vào biến mới và **gọi sub-RLM trong vòng lặp** khi cần. Chỉ metadata của stdout quay lại ngữ cảnh gốc. Để phân biệt giữa lượt tiếp theo và câu trả lời cuối cùng, mô hình được yêu cầu gói phản hồi trong thẻ `FINAL()` hoặc `FINAL_VAR()`. Ba lựa chọn thiết kế then chốt (handle biểu tượng, output qua biến, đệ quy biểu tượng) ở [[Thiết kế scaffold RLM (prompt là biến, đệ quy biểu tượng)]].

Một RLM với độ sâu đệ quy tối đa $N$ được ký hiệu là `RLM(model, depth=N)`:
- **$N=0$**: Không có khả năng gọi phụ (sub-calling).
- **$N=1$**: Cho phép gọi các LLM phụ (sub-LM calls).
- **$N>1$**: Cho phép gọi các RLM phụ.

### Khả năng xử lý và Độ phức tạp

RLM xử lý được đầu vào dài hơn hai bậc độ lớn so với cửa sổ ngữ cảnh của mô hình cơ sở, mở rộng sang vùng **10M+ token**, và có thể tạo đầu ra vượt quá cửa sổ ngữ cảnh bằng cách ghép nối các lệnh gọi sub-LM bên trong REPL để giải các bài toán con:
- **Token đầu vào vô hạn**: $|P| \gg K$.
- **Token đầu ra vô hạn**.
- **Chân trời ngữ nghĩa (semantic horizon) vô hạn**: $\Omega(|P|)$ hoặc $\Omega(|P|^{2})$.
- **Độ phức tạp độ dài quỹ đạo (trajectory length complexity)**: Có thể lên tới $\Omega(|P|)$ cho một prompt $P$.

## Kết quả chính

RLM xử lý đầu vào **lớn hơn cửa sổ ngữ cảnh tới hai bậc độ lớn**, và kể cả với prompt ngắn hơn vẫn vượt trội LLM frontier gốc cùng các scaffold phổ biến — trên [[GPT-5]], trung vị qua bốn tác vụ long-context: hơn **26%** so với [[Compaction agent]], **130%** so với [[CodeAct]] có sub-call, và **13%** so với [[Claude Code]] — với chi phí tương đương.

Trích bảng chính trên [[GPT-5]] (sub-call tới GPT-5-mini; chi phí API trung bình và độ lệch chuẩn trong ngoặc; * = có lúc chạm giới hạn ngữ cảnh):

| Phương pháp | [[LongBench-v2 CodeQA|CodeQA]] | [[BrowseComp-Plus]] (1K) | [[OOLONG]] | [[OOLONG]]-Pairs (F1) |
|---|---|---|---|---|
| Model gốc | 24.0* ($0.13) | 0.0* | 44.0 ($0.14) | 0.1 ($0.16) |
| CodeAct (+ BM25) | 22.0* ($0.06) | 51.0 ($0.71) | 38.0 ($0.61) | 24.7 ($0.75) |
| Compaction agent | 58.0 ($1.31) | 70.5 ($0.57) | 46.0 ($0.13) | 0.1 ($0.13) |
| OpenCode (+ context offloading) | 64.0 | 94.0 | 52.0 | 4.8 |
| RLM depth=0 | 58.0 ($0.18) | 88.0 ($0.44) | 36.0 ($0.37) | 43.9 ($0.69 ± 1.16) |
| RLM depth=1 | 62.0 ($0.11) | 91.3 ($0.99) | 56.0 ($0.43) | 58.0 ($0.33 ± 0.20) |
| RLM depth=2 | 66.0 ($0.15 ± 0.30) | 92.0 ($0.55 ± 0.69) | 56.5 ($1.10 ± 3.25) | 65.5 ($0.33 ± 0.44) |
| RLM depth=3 | 58.0 ($0.15) | 92.0 ($0.51) | 58.0 ($0.51) | 76.0 ($0.39) |

Đối chứng Claude Opus 4.1: Claude Code 12.0* / 0.0* / 40.2 / 0.1; Claude Code (+ context offloading) 62.0 / 84.0 / 48.0 / 6.5.

Các quan sát:
1. **Mở rộng tới chế độ 10M+ token.** [[BrowseComp-Plus]] (1K): ước tính tuyến tính cho GPT-5-mini đọc 6–11M token là **$1.50–$2.75**, còn RLM(GPT-5, depth=1) trung bình **$0.99** và hơn cả baseline compaction lẫn truy hồi **trên 29%**. Trong thử nghiệm ablation ở quy mô 1000 tài liệu, phiên bản RLM không đệ quy (no recursion) của [[GPT-5]] vẫn đạt hiệu suất **90%**; ở quy mô 100+ tài liệu, chỉ các phương pháp lặp như RLM duy trì được hiệu suất hợp lý mà không bị suy giảm.
2. **REPL cần cho đầu vào dài; đệ quy cần cho đầu vào dày thông tin.** RLM depth=0 và agent code đã vượt được giới hạn ngữ cảnh; trên CodeQA với Qwen3-Coder-480B-A35B, depth=0 còn hơn mọi biến thể có sub-call. Nhưng ở [[OOLONG]]/OOLONG-Pairs, gọi đệ quy theo chương trình là bắt buộc.
3. **Chi phí tăng log-linear và phân phối đuôi dài**: chi phí suy luận của RLM tăng theo tỷ lệ log-linear và được giới hạn hợp lý so với các chiến lược như ReAct + [[Thuật toán — BM25|BM25]]. Ở phân vị thứ 50 (trung vị), một lượt RLM tương đương hoặc rẻ hơn model gốc và các baseline; nhưng ở trung bình và phần đuôi (phân vị thứ 95), chi phí và thời gian chạy tăng mạnh do vài quỹ đạo ngoại lai (outlier trajectories) loay hoay không ra đáp án cùng các cuộc gọi sub-LLM tuần tự. Các biến thể `depth=1` thường có phân phối chi phí đuôi dài (long-tailed) và phương sai cao đối với cả [[GPT-5]] và [[Qwen3-Coder]]. Ví dụ cụ thể: một quỹ đạo của [[Qwen3-Coder]] trên `OOLONG-Query_212` tốn **$0.38**, trong khi tác vụ [[LongBench-v2 CodeQA]]-`Query_44` với **900k tokens** gây áp lực lớn lên hệ thống.
4. **Suy luận dài hơn, không chỉ ngữ cảnh dài** — [[LongCoT-mini]] (bài toán ghép từ nhiều bài con phụ thuộc nhau): khi có gợi ý rõ ràng về cách phân rã tác vụ (`RLM + gợi ý phân rã`), RLM vượt trội mô hình cơ sở trên tất cả các miền với mức tăng hiệu suất tổng thể **69.5%**:

| Model | Tổng | MATH | CHEM | CS | LOGIC | CHESS |
|---|---|---|---|---|---|---|
| GPT-5.2 (gốc) | 38.7 | 26.0 | 37.0 | 40.4 | 53.6 | 36.6 |
| RLM (GPT-5.2, depth=1) | 50.6 | 5.6 | 50.0 | 11.0 | 86.7 | 93.0 |
| RLM + gợi ý phân rã | 65.6 | 32.0 | 52.0 | 46.0 | 99.0 | 99.0 |

## Huấn luyện RLM gốc

Huấn luyện RLM trên một miền giúp cải thiện hiệu suất hạ nguồn tổng quát và độ hiệu quả. **RLM-Qwen3-8B** (còn gọi là **Recursive Qwen3-8B**) — một mô hình ngôn ngữ đệ quy quy mô nhỏ được hậu huấn luyện (post-train) từ Qwen3-8B thông qua phương pháp rejection fine-tuning trên quỹ đạo của RLM(Qwen3-Coder-480B-A35B) ở một tập nhỏ không liên quan (LongBenchPro) — hơn Qwen3-8B gốc trung bình **28.3%** và tiến gần [[GPT-5]] gốc ở ba tác vụ ngữ cảnh dài; suy luận rẻ hơn và **nhanh hơn trên 3×** nhờ ít quyết định sai. 

### Quy trình Huấn luyện và Cấu hình

Huấn luyện RLM-Qwen3-8B sử dụng các nguồn dữ liệu và cấu hình sau:
- **Dữ liệu huấn luyện:** Mô hình được tinh chỉnh trên 1.000 quỹ đạo (trajectories) được lấy mẫu từ Qwen3-Coder-480B-A35B-Instruct (hoạt động như một RLM trên các nhiệm vụ LongBenchPro) từ tổng số 2.250 trajectory ứng viên thu thập được từ 750 bài kiểm tra tiếng Anh (sau khi lọc bỏ các trajectory có điểm 0.0 hoặc chỉ có một vòng). Sử dụng 1.000 mẫu từ các miền không liên quan để cải thiện hiệu suất tổng thể.
- **Cấu hình kỹ thuật:** Quá trình fine-tuning thực hiện qua thư viện `prime-rl` với siêu tham số gồm batch size 64, 300 bước đào tạo, tiêu tốn 48 giờ GPU H100.
- **Tổng quát hóa theo độ dài (Length Generalization):** `RLM(Qwen3-4B-Instruct-0527)` học bằng RLVR trên split 64K token / 2 needle của MRCRv2 tổng quát lên split 1M token / 8 needle. Đối với thí nghiệm MRCRv2, cấu hình đào tạo bao gồm phân đoạn token 32k-64k với 2 “needles”, 150 bước, batch size 128, và 4 rollouts mỗi ví dụ (mỗi vòng tối đa 4096 token và tối đa 20 vòng RLM).

## Phân tích quỹ đạo

Model chạy như RLM thường **dò trước, rồi phân rã** thành việc con cho lời gọi đệ quy; ví dụ trên [[BrowseComp-Plus]] dùng hiểu biết sẵn có để thu hẹp không gian tìm bằng code. **Lần phân rã đầu tiên** đóng vai trò quyết định đối với thành công của toàn bộ quỹ đạo; việc đưa các quỹ đạo RLM trong ngữ cảnh (in-context RLM trajectories) vào system prompt giúp cải thiện rõ rệt hiệu suất tổng thể và nỗ lực phân rã ban đầu trên [[OOLONG]], ngay cả khi ví dụ không liên quan tác vụ. RLM([[Qwen3-Coder]]) mắc **lỗi cú pháp** nhiều hơn RLM([[GPT-5]]) — lý do độ sâu đệ quy cao hơn lại tệ hơn với Qwen3-Coder (lỗi lan xuống lời gọi con).

## Hạn chế

Còn thiếu đánh giá trên tác vụ ngữ cảnh dài khó và tự nhiên hơn, và cơ chế **guardrail** cho RLM; độ phức tạp thêm vào có thể gây tác dụng phụ như **chi phí lời gọi con bùng nổ** (exploding sub-call costs). Áp dụng các lệnh gọi sub-call bất đồng bộ (asynchrony) và REPL sandbox (sandboxed REPLs) có tiềm năng giảm đáng kể thời gian chạy và chi phí nhưng làm tăng độ phức tạp hệ thống [RLM, arXiv 2512.24601](https://arxiv.org/abs/2512.24601). 

Bên cạnh đó, các mô hình nhỏ như Qwen3-8B gặp khó khăn khi thiếu khả năng lập trình, gây ảnh hưởng tiêu cực đến hiệu năng RLM. Khi số token suy nghĩ vượt quá giới hạn token đầu ra (4096), các trajectory có thể bị hết token dẫn đến giảm hiệu năng (tương tự hiện tượng quan sát được ở Qwen3-235B-A22B). Việc thực hiện các sub-LM calls một cách đồng bộ (blocking) khiến RLM chậm hơn so với mô hình cơ bản. Qwen3-8B có xu hướng sử dụng nhiều sub-calls hơn trên các trajectory không chính xác, và khi chuyển đổi system prompt từ [[GPT-5]] sang [[Qwen3-Coder]], cần thêm một câu nhỏ vào prompt của [[Qwen3-Coder]] để ngăn chặn việc tạo quá nhiều sub-calls. Độ bền vững của thẻ `FINAL()` hoặc `FINAL_VAR()` phụ thuộc vào từng mô hình; trong dữ liệu huấn luyện, ghi nhận 16% các vòng sử dụng sai thẻ `FINAL(answer)` và 13% sử dụng sai thẻ `FINAL_VAR`. Khả năng xử lý ngữ cảnh của RLM-Qwen3-8B cụ thể bao gồm: Qwen3-8B (32k ký tự), RLM (Qwen3-8B, depth=1) tổng cửa sổ xấp xỉ $\approx 32\text{k}$ tokens, Sub-LLMs bị giới hạn ở ngưỡng $\approx 32\text{k}$ tokens (xấp xỉ $24\text{k}$ ký tự), hàm `llm_query` xử lý khoảng $\approx 100\text{k}$ ký tự (32k tokens), với chiến lược tối ưu là cung cấp 2-3 tài liệu cho mỗi truy vấn sub-LLM.

> [!note] Đối chiếu với Second Brain (không từ nguồn)
> Đường đọc MCP từ 2026-11-30 áp tinh thần "prompt dài là môi trường": `wiki_read`/`wiki_ingest` trả nguồn dài theo **lát** kèm `next_offset` thay vì nhồi nguyên văn (paper 160 KB từng làm client MCP từ chối phản hồi). Bước tiếp theo đã đề xuất: ingest đệ quy cho nguồn ≥2.000 từ — lượt dàn ý, rồi mỗi mục một lời gọi con ra trang khái niệm.

## Liên quan
- [[Recursive Language Models (RLM) — Bảng số liệu (nguồn)]]
- [[Frontier LLMs]]
- [[RepLiQA Benchmark và Cấu hình Thực nghiệm Hệ thống]]
- [[Thiết kế scaffold RLM (prompt là biến, đệ quy biểu tượng)]]
- [[Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)]]
- [[Long-Context Language Model Inference]]
- [[Context Bottleneck]]
- [[Runtime Context Management (agent tìm kiếm dài hơi)]]
- [[Direct Corpus Interaction (DCI)]]