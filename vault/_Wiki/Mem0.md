---
type: concept
aliases:
- Mem0
- Mem0 Architecture
- Hệ thống bộ nhớ Mem0
source_count: 2
sources:
- 2026-06-21_250419413_Mem0_Building_Production-Ready
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
status: review
tags:
- type/concept
updated: '2026-12-06'
summary: Hệ thống quản lý bộ nhớ thông minh giúp cải thiện hiệu năng LLM thông qua
  tối ưu hóa độ trễ, chi phí token và tích hợp Knowledge Graph.
---

# Mem0

Mem0 (Mem0 Memory System) là một kiến trúc hệ thống quản lý bộ nhớ mở rộng tối ưu hóa cho môi trường triển khai sản xuất (production-ready), giúp cải thiện hiệu năng [[LLM]] thông qua cơ chế tối ưu hóa độ trễ, chi phí token, trích xuất, hợp nhất và truy xuất động các thông tin quan trọng trong hội thoại, đồng thời tích hợp [[Knowledge Graph]].

## Kiến trúc và Phương pháp

Mem0 được thiết kế nhằm khắc phục các điểm nghẽn về ngữ cảnh và chi phí của các phương pháp [[Long-Context Language Model Inference]] truyền thống, giải quyết triệt để ranh giới của cửa sổ ngữ cảnh (context window) cố định trong các [[Large Language Model|mô hình ngôn ngữ lớn]]. Thay vì duy trì toàn bộ lịch sử thô, Mem0 tiến hành trích xuất, hợp nhất và [[Information retrieval|truy xuất thông tin]] cốt lõi trực tiếp từ cuộc trò chuyện hiện tại nhằm đáp ứng trọn vẹn các ràng buộc tính toán thực tế.

Khác với các kỹ thuật phân đoạn truyền thống, cơ chế truy xuất bộ nhớ chọn lọc kết hợp cùng các cải tiến hạ tầng cho phép Mem0 xác định và truy xuất động chỉ các thông tin nổi bật thay vì các chunk có kích thước cố định. Hệ thống cung cấp hai biến thể kiến trúc chính:
- **Mem0 (bản cơ sở):** Lưu trữ và truy xuất bộ nhớ dưới dạng ngôn ngữ tự nhiên dày đặc, mang lại hiệu quả vượt trội cho các câu hỏi và truy vấn đơn giản.
- **[[Mem0g]] ($\texttt{Mem0}^{\tiny g}$ / Mem0 with graph memory):** Biến thể được tăng cường đồ thị bộ nhớ, sử dụng mô hình quan hệ tường minh nhằm phục vụ các tác vụ đòi hỏi sự tích hợp ngữ cảnh sâu và suy luận thời gian phức tạp.

Cả Mem0 và $\texttt{Mem0}^{\tiny g}$ cùng hướng đến việc thiết lập các kỷ lục state-of-the-art trên bộ chuẩn đánh giá [[LoCoMo]] qua ba độ đo cốt lõi: [[F1 Score]] ($F_1$), BLEU-1 ($B_1$, thuộc [[BLEU]]) và LLM-as-a-Judge ($J$, theo [[LLM-as-Judge Evaluation]]). Nghiên cứu và thông tin chi tiết về hệ thống này đã được công bố chính thức trong tài liệu [[arXiv-2309.11495|arXiv:2504.19413]] (nộp ngày 28 tháng 4 năm 2025).

## Thiết lập Thực nghiệm và Phương pháp Đo lường

Trong quá trình thực nghiệm trên bộ dữ liệu [[LoCoMo]], tham số nhiệt độ (temperature) của mô hình luôn được cố định ở mức $0$ nhằm đảm bảo tính tất định và khả năng tái lập.

### 1. Chỉ số Đánh giá Kỹ thuật
Hệ thống quản lý và đánh giá tài nguyên dựa trên hai chỉ số kỹ thuật chính:
- **Token Consumption:** Lượng token tiêu thụ được đo lường bằng bộ mã hoá `cl100k_base` của thư viện tiktoken, tính toán chính xác số lượng token được trích xuất trong quá trình truy xuất để làm ngữ cảnh trả lời cho mô hình.
- **Latency (Độ trễ):** Phân rã thành hai thành phần riêng biệt:
  1. *Search Latency:* Thời gian tìm kiếm trong không gian bộ nhớ (đối với các giải pháp dựa trên bộ nhớ) hoặc tìm kiếm chunk (đối với phương pháp RAG).
  2. *Total Latency:* Tổng thời gian thực thi, bao gồm cả giai đoạn truy xuất ngữ cảnh và sinh câu trả lời bằng LLM.

*Đánh đổi kiến trúc bộ nhớ (Memory architecture trade-off):* Các kiến trúc bộ nhớ phức tạp hơn có thể đạt độ chính xác thực tế cao hơn, song điều này thường dẫn đến sự gia tăng đồng thời ở cả Token Consumption lẫn Latency.

### 2. Các Nhóm Baseline So sánh
Mem0 được đặt trong tương quan so sánh với 6 nhóm cơ sở đại diện:
1. Hệ thống bộ nhớ tăng cường: LoCoMo, [[ReadAgent]], MemoryBank, [[MemGPT]], [[A-MEM (Agentic Memory)]].
2. [[RAG truyền thống]]: Thử nghiệm với các kích thước chunk gồm 128, 256, 512, 1024, 2048, 4096, 8192 token và tham số $k \in \{1, 2\}$. Việc thiết lập $k > 2$ bị loại trừ do độ dài trung bình của cuộc hội thoại trong tập dữ liệu đạt xấp xỉ 26.000 token; nếu lấy hơn 2 chunk lớn, ngữ cảnh sẽ phủ toàn bộ văn bản và làm mất hoàn toàn lợi ích của cơ chế truy xuất chọn lọc.
3. Phương pháp [[Full-context KV cache inference]] (full-context).
4. Các giải pháp bộ nhớ mã nguồn mở: LangMem.
5. Hệ thống mô hình độc quyền ([[Frontier LLMs]]).
6. Nền tảng quản lý bộ nhớ chuyên dụng.

## Kết quả Thực nghiệm và Hiệu năng

Trên bộ dữ liệu [[LoCoMo]], Mem0 chứng minh ưu thế áp đảo so với toàn bộ các hệ thống bộ nhớ hiện có trên cả bốn phân loại câu hỏi: single-hop, temporal reasoning, multi-hop và open-domain:

| Cấu hình / Tác vụ | Metric $F_1$ (%) | Metric $B_1$ (%) | LLM-as-a-Judge ($J$) |
| :--- | :--- | :--- | :--- |
| **Single-Hop (Mem0)** | **38.72** | **27.13** | **$67.13 \pm 0.65$** |
| **Multi-Hop (Mem0)** | **28.64** | — | **$51.15 \pm 0.31$** |
| **Multi-Hop ([[Mem0g]])** | 24.32 | — | $47.19 \pm 0.67$ |
| **Temporal Reasoning (Mem0 cơ sở)** | **48.93** | **40.51** | **$55.51 \pm 0.34$** |
| **Tổng thể (Mem0)** | — | — | **$66.88 \pm 0.15\%$** |

Kết quả từ tác vụ Temporal Reasoning chứng minh rằng việc biểu diễn thông tin bằng ngôn ngữ tự nhiên đơn thuần vẫn có đủ năng lực hỗ trợ hiệu quả các phán đoán logic dựa trên mốc thời gian. Khi so sánh với các cấu hình RAG (vốn chỉ đạt trần tối đa khoảng 61% điểm $J$), cả Mem0 và $\texttt{Mem0}^{\tiny g}$ đều vượt trội hoàn toàn với mức cải thiện tương đối lần lượt đạt khoảng 10% và 12%.

Các so sánh tổng quan so với các hệ thống baseline và phương pháp truyền thống:

| Tiêu chí Đánh giá | So sánh / Cải thiện của Mem0 |
| :--- | :--- |
| **LLM-as-a-Judge Metric** | Cải thiện tương đối **26%** so với OpenAI |
| **Graph Memory Enhancement** | Mem0 with graph memory ([[Mem0g]]) đạt điểm tổng thể cao hơn khoảng **2%** so với cấu hình cơ sở |
| **Độ trễ p95 Latency** | Thấp hơn **91% – 92%** so với phương pháp ngữ cảnh đầy đủ ([[Full-Context KV cache inference vs RAG Benchmarks]]) |
| **Chi phí Token** | Tiết kiệm hơn **90%** chi phí token so với phương pháp ngữ cảnh đầy đủ |

### Hiệu quả Tài nguyên và Độ trễ Tính toán

Mem0 tối ưu hóa triệt để chi phí vận hành và thời gian phản hồi:
- **Ngữ cảnh tiêu thụ:** Đạt điểm chất lượng tổng thể $J = 66.88 \pm 0.15\%$ chỉ với 1.764 memory tokens.
- **Search Latency:** Đạt mức thấp nhất trong số tất cả các phương pháp thử nghiệm, với phân vị p50 là 0.148 giây và p95 là 0.200 giây trên tập dữ liệu LOCOMO.
- **Total Latency:** Ghi nhận độ trễ tổng thể phân vị p50 ở mức 0.708 giây và p95 ở mức 1.440 giây.

So với cách tiếp cận [[Full-context KV cache inference]] (vốn có độ trễ p95 lên tới khoảng 17 giây):
- Mem0 cắt giảm độ trễ p95 xuống khoảng 91% đến 92% (chỉ còn 1.44 giây) và tiết kiệm hơn 90% chi phí token.
- Biến thể [[Mem0g]] giúp giảm độ trễ p95 khoảng 85% (xuống mức 2.6 giây).

### Thử nghiệm Cập nhật Liên tục (Continual Consolidation)

Theo đánh giá độc lập tại NeurIPS 2026 trong paper *Useful Memories Become Faulty When Continuously Updated by LLMs*, Mem0 là một trong bảy framework bộ nhớ đã công bố (cùng LangMem, ProPlay, ACE, AWM, Letta, Dynamic Cheatsheet) được thử với hai backbone ([[GPT-5]].4-mini, Claude Sonnet 5) trên AppWorld, WebShop, ScienceWorld — và **mọi framework đều tụt khỏi đỉnh lợi ích ở ít nhất một thiết lập** khi bộ nhớ được LLM cập nhật liên tục [Faulty Memories, arXiv 2605.12978](https://arxiv.org/abs/2605.12978). Xem [[Thoái hoá bộ nhớ khi LLM gộp liên tục]] và nguyên tắc chữa ở [[Bộ nhớ ưu tiên episode thô (gated consolidation)]].

## Liên quan
- [[Frontier Agents Memory Performance]]
- [[Episodic-only Control and Baseline Comparisons]]
- [[ARC-AGI Stream Task Families and Tool Buffer]]
- [[MemoryBank]]
- [[Mem0 — Bảng số liệu (nguồn)]]
- [[Retrieve Relative Memory]]
- [[xMemory — Bảng số liệu (nguồn)]]
- [[Useful Memories Become Faulty — Bảng số liệu (nguồn)]]
- [[Mem0g]]
- [[LoCoMo]]
- [[LLM-as-Judge Evaluation]]
- [[Vòng designer tiến hoá skill từ ca khó]]
- [[PagedAttention]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]
- [[Memcached]]
- [[Hệ thống Ngữ cảnh, Truy vấn và Tiện ích Mở rộng trong LLM Wiki]]
- [[LLM Agents & Frameworks]]
- [[A-MEM (Agentic Memory)]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]

## Cập nhật [2026-12-06]

**Mem0** | *Loại khái niệm:* Kiến trúc bộ nhớ AI (Memory Architecture)  
*Tóm tắt một dòng:* Mem0 là một kiến trúc bộ nhớ mở rộng có cấu trúc và bền vững dành cho các [[AI Agent]], hỗ trợ trích xuất, hợp nhất, đánh giá, quản lý và truy xuất thông tin quan trọng nhằm duy trì tính nhất quán trong các cuộc hội thoại dài hạn.  
*Aliases:* Mem0, Mem0 Architecture, Hệ thống bộ nhớ Mem0.

---

Mem0 là một kiến trúc dựa trên bộ nhớ mở rộng, được thiết kế chuyên biệt để triển khai trong môi trường sản xuất nhằm đáp ứng toàn diện các đòi hỏi khắt khe về hiệu suất xử lý cũng như khả năng mở rộng quy mô của các [[AI Agent]]. Về mặt chức năng, kiến trúc này cho phép trích xuất, đánh giá, hợp nhất và quản lý thông tin quan trọng từ các cuộc trò chuyện đang diễn ra.

Thông qua một cơ chế bộ nhớ có cấu trúc và bền vững, Mem0 giải quyết bài toán duy trì tính nhất quán cho các tác nhân trong các cuộc trao đổi dài hạn thuộc phạm trù [[Long-Term Memory (AI)]]. Toàn bộ các thao tác mô hình ngôn ngữ lớn (LLM) bên trong hệ thống Mem0 cũng như biến thể đồ thị [[Mem0g|Mem0^g]] đều sử dụng GPT-4o-mini làm engine suy luận cốt lõi.

---

## Giai đoạn Trích xuất Ký ức (Extraction Phase)

Giai đoạn trích xuất chịu trách nhiệm xử lý thông tin đầu vào từ cặp tin nhắn mới nhất $(m_{t-1}, m_{t})$. Để đảm bảo ngữ cảnh liền mạch, hệ thống xây dựng một prompt $P$ kết hợp giữa thông tin hệ thống $S$, ngữ cảnh lịch sử gồm $m$ tin nhắn liền trước và cặp tin nhắn mục tiêu:

\[
P = (S, \{m_{t-m}, \dots, m_{t-2}\}, m_{t-1}, m_{t})
\]

Prompt $P$ sau đó được đưa vào hàm trích xuất $\phi$. Hàm trích xuất $\phi(P)$ sẽ tính toán và sinh ra một tập hợp các ký ức mới $\Omega$:

\[
\Omega = \phi(P) = \{\omega_{1}, \omega_{2}, \dots, \omega_{n}\}
\]

Trong các cấu hình thí nghiệm tiêu chuẩn, siêu tham số $m$ được thiết lập bằng 10 tin nhắn trước ($m = 10$).

---

Trong giai đoạn cập nhật (Update phase), hệ thống sử dụng vector embeddings để thực hiện truy xuất top $s$ ký ức tương tự nhất từ kho lưu trữ nhằm đưa vào đối sánh. Trong thực nghiệm, số lượng ký ức tương tự được lấy để so sánh là $s = 10$.

LLM engine sẽ đóng vai trò bộ phân loại để quyết định một trong bốn thao tác quản trị bộ nhớ: `ADD`, `UPDATE`, `DELETE`, hoặc `NOOP`. Đối với mỗi sự kiện $f \in F$ phát sinh, quy trình xử lý sẽ kích hoạt hàm $\textsc{ClassifyOperation}(f, M)$ trên không gian bộ nhớ hiện có $M$:

\[
\textsc{ClassifyOperation}(f, M) = \begin{cases}
\text{ADD}, & \text{nếu } \lnot\text{SemanticallySimilar}(f, M) \\
\text{DELETE}, & \text{nếu } \text{Contradicts}(f, M) \\
\text{UPDATE}, & \text{nếu } \text{Augments}(f, M) \\
\text{NOOP}, & \text{nếu không thỏa các điều kiện trên}
\end{cases}
\]

Cụ thể các điều kiện kích hoạt:
- **$\text{ADD}$**: Trả về khi $\lnot\text{SemanticallySimilar}(f, M)$, nghĩa là thông tin mới hoàn toàn chưa xuất hiện trong bộ nhớ $M$.
- **$\text{DELETE}$**: Trả về khi $\text{Contradicts}(f, M)$, nghĩa là thông tin mới xung đột hoặc mâu thuẫn trực tiếp với bộ nhớ đã lưu trữ.
- **$\text{UPDATE}$**: Trả về khi $\text{Augments}(f, M)$, nghĩa là thông tin mới đóng vai trò bổ sung, mở rộng hoặc làm phong phú thêm dữ liệu hiện hữu.
- **$\text{NOOP}$**: Trả về khi không thỏa mãn bất kỳ điều kiện nào nêu trên (sự kiện đã tồn tại hoặc không mang giá trị liên quan).

---

## Quy trình Thực thi Thao tác Bộ nhớ

Dựa trên kết quả phản hồi từ $\textsc{ClassifyOperation}(f, M)$, Mem0 áp dụng các thuật toán cập nhật tương ứng lên trạng thái bộ nhớ $M$:

| Thao tác | Điều kiện kích hoạt từ LLM | Hành động thực thi trên bộ nhớ $M$ |
| :--- | :--- | :--- |
| **`ADD`** | $\lnot\text{SemanticallySimilar}(f, M)$ | Gọi $\text{GenerateUniqueID}()$ để tạo mã định danh duy nhất $id$, sau đó chèn sự kiện vào $M$ dưới dạng bộ ba $(id, f, \text{"ADD"})$. |
| **`UPDATE`** | $\text{Augments}(f, M)$ | Xác định phần tử bộ nhớ liên quan $m_{i} = \text{FindRelatedMemory}(f, M)$. Nếu $\text{InformationContent}(f) > \text{InformationContent}(m_{i})$, tiến hành thay thế $m_i$ bằng $(id_{i}, f, \text{"UPDATE"})$. |
| **`DELETE`** | $\text{Contradicts}(f, M)$ | Xác định phần tử mâu thuẫn $m_{i} = \text{FindContradictedMemory}(f, M)$, sau đó tiến hành loại bỏ trực tiếp $m_{i}$ khỏi không gian bộ nhớ $M$. |
| **`NOOP`** | Không thỏa các điều kiện trên | Giữ nguyên trạng thái bộ nhớ $M$; không có thao tác nào được thực hiện do sự kiện đã tồn tại hoặc không liên quan. |