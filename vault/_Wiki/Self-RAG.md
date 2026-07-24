---
source_count: 2
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Self-RAG

**Self-RAG** huấn luyện [[Large Language Model|LLM]] tạo ra các **special reflection tokens** để tự điều khiển quá trình retrieval:
- `[Retrieve]`: Có cần retrieve không?
- `[IsREL]`: Passage retrieved có liên quan không?
- `[IsSUP]`: Câu trả lời có được hỗ trợ bởi passage không?
- `[IsUSE]`: Câu trả lời có hữu ích không?

## Ưu nhược điểm
- **Ưu**: Không retrieve khi không cần → giảm latency và noise.
- **Nhược**: Cần fine-tuning LLM (không plug-and-play).

## Vị trí
Thuộc **Looping Pattern** trong [[Modular RAG]]. Liên quan: [[FLARE]], [[Corrective RAG]].

## Nguồn
- arXiv 2407.21059 ([[Modular RAG]] survey)

## Liên quan
- [[Entity-Relation Extraction]]
- [[Self-verification (LLM)]]
- [[Query Expansion (RAG)]]
- [[Chunk Compression (RAG)]]
- [[Agentic RAG Taxonomy]]
- [[Query Rewriting (RAG)]]
- [[Small-to-Big Retrieval]]
- [[Self-aligned optimization strategy]]
- [[GraphRAG]]
- [[Retrieval Augmented Generation]]
- [[LLM Wiki Pattern by Andrej Karpathy]]

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2407.21059>

## Cập nhật [2026-07-24]

[[Stable-RAG]] là một hướng nghiên cứu trong [[Retrieval Augmented Generation]] (RAG) tập trung vào việc giải quyết vấn đề [[Hallucination (LLM)]] (ảo giác) do thứ tự của các tài liệu được truy xuất.

**Mục tiêu:**
*   **Giảm Hallucination**: Đảm bảo rằng [[Large Language Model]] (LLM) tạo ra câu trả lời dựa trên thông tin thực tế từ các tài liệu được cung cấp, thay vì "bịa đặt" thông tin.
*   **Tính ổn định của ngữ cảnh**: Làm cho chất lượng câu trả lời ít bị ảnh hưởng bởi thứ tự sắp xếp của các đoạn văn (chunks) trong cửa sổ ngữ cảnh của LLM.
*   **Độ tin cậy cao hơn**: Tăng cường độ tin cậy của hệ thống RAG bằng cách đảm bảo tính nhất quán và chính xác của thông tin được tạo ra.

**Vấn đề "Lost in the Middle Problem":**
Các nghiên cứu đã chỉ ra rằng LLM thường gặp phải vấn đề [[Lost in the Middle Problem]], nghĩa là chúng có xu hướng chú ý nhiều hơn đến thông tin ở đầu và cuối của cửa sổ ngữ cảnh, và bỏ qua thông tin quan trọng ở giữa. Điều này có thể dẫn đến [[Hallucination (LLM)]] nếu thông tin quan trọng bị "lạc" ở giữa và không được LLM xử lý đúng cách, hoặc nếu thứ tự tài liệu làm thay đổi trọng số chú ý của mô hình.

**Cách thức hoạt động (khái quát):**
[[Stable-RAG]] tìm cách phát triển các kỹ thuật để:
*   **Điều chỉnh cơ chế chú ý**: Thay đổi cách LLM xử lý thông tin trong cửa sổ ngữ cảnh để giảm thiểu sự nhạy cảm với thứ tự tài liệu.
*   **Tối ưu hóa sắp xếp tài liệu**: Phát triển các chiến lược [[Re-ranking (RAG)]] tiên tiến hơn để đảm bảo các thông tin quan trọng được đặt ở vị trí tối ưu trong ngữ cảnh.
*   **Tăng cường tính nhất quán**: Huấn luyện LLM để nhận diện và ưu tiên các thông tin nhất quán giữa các tài liệu, giảm thiểu tác động của các thông tin mâu thuẫn hoặc nhiễu.

Bằng cách giải quyết vấn đề về sự nhạy cảm với thứ tự tài liệu, [[Stable-RAG]] hướng tới việc xây dựng các hệ thống [[Retrieval Augmented Generation]] mạnh mẽ và đáng tin cậy hơn, giảm thiểu rủi ro [[Hallucination (LLM)]] trong các ứng dụng quan trọng.

## Cập nhật [2026-07-24]

[[Self-RAG]] là một biến thể tiên tiến của [[Retrieval Augmented Generation]] (RAG) cho phép [[Large Language Model]] (LLM) tự chủ hơn trong việc quyết định khi nào cần truy xuất thông tin và cách sử dụng thông tin đó. Thay vì luôn truy xuất, Self-RAG cho phép LLM tự đánh giá nhu cầu và chất lượng của thông tin được truy xuất.

**Mục tiêu:**
*   **Truy xuất có điều kiện:** LLM chỉ kích hoạt truy xuất khi thực sự cần thiết, tránh lãng phí tài nguyên và giảm nhiễu.
*   **Tự đánh giá chất lượng:** LLM có khả năng đánh giá độ liên quan, hỗ trợ và hữu ích của các đoạn văn được truy xuất.
*   **Cải thiện độ chính xác:** Bằng cách tự điều chỉnh, Self-RAG có thể tạo ra câu trả lời chính xác và đáng tin cậy hơn.

**Cách thức hoạt động:**
[[Self-RAG]] huấn luyện LLM để tạo ra các [[Reflection Tokens (Self-RAG)]] đặc biệt cùng với các token văn bản thông thường. Các token này bao gồm:
*   `[Retrieve]`: LLM tạo ra token này khi nó nhận thấy cần phải truy xuất thông tin để trả lời truy vấn.
*   `[IsREL]`: (Is Relevant) Đánh giá xem đoạn văn được truy xuất có liên quan đến truy vấn hay không.
*   `[IsSUP]`: (Is Supporting) Đánh giá xem đoạn văn có hỗ trợ cho câu trả lời đang được tạo ra hay không.
*   `[IsUSE]`: (Is Useful) Đánh giá xem đoạn văn có hữu ích cho việc tạo ra câu trả lời cuối cùng hay không.

Quá trình huấn luyện thường bao gồm [[Fine-tuning]] LLM trên một tập dữ liệu được chú thích với các [[Reflection Tokens (Self-RAG)]] này. Dựa trên các token được tạo ra, hệ thống có thể:
1.  Kích hoạt truy xuất khi `[Retrieve]` xuất hiện.
2.  Lọc bỏ các đoạn văn không liên quan hoặc không hỗ trợ.
3.  Điều chỉnh chiến lược tạo sinh của LLM dựa trên chất lượng của thông tin được truy xuất.

**Ưu điểm:**
*   Giảm thiểu việc truy xuất không cần thiết, tiết kiệm tài nguyên.
*   Nâng cao khả năng tự chủ và khả năng suy luận của LLM trong quy trình RAG.
*   Cải thiện chất lượng câu trả lời bằng cách đảm bảo chỉ sử dụng thông tin chất lượng cao.

[[Self-RAG]] là một ví dụ điển hình của [[Modular RAG]] và [[Agentic RAG]], nơi LLM đóng vai trò như một tác nhân tự chủ trong việc điều phối luồng thông tin.