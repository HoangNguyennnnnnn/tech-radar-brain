---
source_count: 2
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Phương pháp đánh giá văn bản tự động bằng cách sử dụng một LLM làm trọng tài thay thế cho đánh giá thủ công của con người."
aliases: []
---

# LLM-as-Judge Evaluation

LLM-as-Judge Evaluation là một phương pháp đánh giá văn bản được tạo ra bởi [[Large Language Model]] bằng cách sử dụng một LLM khác làm trọng tài (judge). Phương pháp này đã trở nên phổ biến như một giải pháp thay thế có thể mở rộng cho đánh giá của con người (human evaluation).

**Cơ chế:**
Một LLM (ví dụ: Claude Sonnet được sử dụng trong nghiên cứu [[WiCER]]) được cung cấp các tiêu chí chấm điểm có cấu trúc (structured scoring rubrics) và được yêu cầu đánh giá chất lượng, độ chính xác, tính liên quan, v.v., của câu trả lời do một LLM khác tạo ra.

**Ưu điểm:**
*   **Khả năng mở rộng (Scalability):** Có thể đánh giá một lượng lớn câu trả lời nhanh chóng và tự động, vượt xa khả năng của đánh giá thủ công.
*   **Hiệu quả chi phí (Cost-effectiveness):** Giảm sự phụ thuộc vào đánh giá của con người, vốn tốn kém và tốn thời gian.
*   **Tính nhất quán:** Một LLM judge có thể áp dụng các tiêu chí đánh giá một cách nhất quán hơn so với nhiều người đánh giá khác nhau.

**Xác thực:**
Trong nghiên cứu về [[WiCER]], phương pháp LLM-as-Judge Evaluation được xác thực bằng một đánh giá của con người trên một mẫu nhỏ (100 mẫu) để đảm bảo tính công bằng và độ tin cậy của kết quả đánh giá. Điều này giúp củng cố niềm tin vào các điểm số chất lượng được tạo ra bởi LLM judge.

**Liên quan:** [[WiCER]], [[Large Language Model]], [[Fact Pinning]].

## Liên quan
- [[Chain-of-Verification (CoVe)]]
- [[Named entity recognition]]
- [[LLM-as-a-Judge Framework và Các Benchmark Đánh giá]]
- [[LM vs LM]]
- [[RULER (Benchmark)]]
- [[Llama 3.1 8B]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Wiki Compiler]]
- [[Generation-time correction (LLM)]]
- [[Self-verification (LLM)]]
- [[LM vs LM]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Retrieval Augmented Generation]]
- [[LLM Serving]]

## Cập nhật [2026-07-23]

LLM-as-Judge Evaluation là một phương pháp đánh giá hiệu suất của các [[Large Language Model|LLM]] hoặc các hệ thống dựa trên [[Large Language Model|LLM]] bằng cách sử dụng một [[Large Language Model|LLM]] khác làm trọng tài (judge) để chấm điểm chất lượng của câu trả lời hoặc đầu ra.

**Cách thức hoạt động:**
1.  **Tạo sinh đầu ra:** Một [[Large Language Model|LLM]] (hoặc hệ thống đang được đánh giá) tạo ra một câu trả lời cho một truy vấn hoặc nhiệm vụ.
2.  **Đánh giá bởi LLM Judge:** Một [[Large Language Model|LLM]] khác, thường là một mô hình mạnh hơn hoặc được tinh chỉnh đặc biệt cho nhiệm vụ đánh giá, nhận đầu vào là truy vấn, câu trả lời của mô hình và đôi khi là một câu trả lời tham chiếu hoặc ngữ cảnh bổ sung.
3.  **Chấm điểm/Phản hồi:** LLM Judge sau đó đưa ra một điểm số, xếp hạng, hoặc phản hồi bằng văn bản về chất lượng của câu trả lời.

**Ưu điểm:**
*   **Khả năng mở rộng:** Tự động hóa quá trình đánh giá, cho phép đánh giá một lượng lớn đầu ra mà không cần sự can thiệp thủ công tốn kém.
*   **Đánh giá ngữ cảnh:** [[Large Language Model|LLM]] có thể hiểu ngữ cảnh phức tạp và các sắc thái trong câu trả lời tốt hơn các phương pháp đánh giá tự động dựa trên từ khóa đơn giản.
*   **Phản hồi chi tiết:** Có thể cung cấp phản hồi định tính chi tiết, giúp cải thiện mô hình.

**Hạn chế và vấn đề "confound":**
*   **[[LLM-as-judge confound]]:** Đây là một vấn đề nghiêm trọng được xác định trong nghiên cứu về [[Streaming Knowledge Compilation]]. Khi LLM Judge được sử dụng để đánh giá các "post-training facts" (sự kiện sau huấn luyện), tức là thông tin mới xuất hiện sau khi LLM Judge được huấn luyện, nó có thể vô tình sử dụng tri thức tham số của chính nó thay vì chỉ đánh giá dựa trên ngữ cảnh được cung cấp. Điều này dẫn đến điểm số không đáng tin cậy.
*   **Thiên vị (Bias):** LLM Judge có thể có những thiên vị riêng từ dữ liệu huấn luyện của nó hoặc từ cách nó được nhắc (prompted).
*   **Tính nhất quán:** Tính nhất quán của các đánh giá có thể thay đổi.

**Giải pháp được đề xuất:**
Để khắc phục [[LLM-as-judge confound]], [[Regret Analysis (Online WiCER)]] trên các cặp đối sánh (matched pairs) được đề xuất là thước đo đáng tin cậy hơn cho các hệ thống tri thức đã biên dịch, đặc biệt khi bộ nhớ tham số của backbone [[Large Language Model|LLM]] là một yếu tố nhiễu loạn.

LLM-as-Judge Evaluation là một công cụ mạnh mẽ nhưng cần được sử dụng cẩn thận, đặc biệt trong các kịch bản mà tri thức mới hoặc thay đổi là yếu tố quan trọng.