---
source_count: 1
sources:
- '[[2026-07-23_230911495_ChainOfVerification|2026-07-23 230911495 ChainOfVerification]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
---

# Chain-of-Verification (CoVe)

[[Chain-of-Verification (CoVe)]] là một phương pháp được phát triển bởi Meta AI và ETH Zürich nhằm giảm thiểu [[Hallucination (LLM)|hallucination]] (ảo giác) trong các [[Large Language Model]] (LLM). Phương pháp này khuyến khích mô hình tự suy xét và điều chỉnh các phản hồi của mình để sửa chữa lỗi.

**Vấn đề Hallucination:**
[[Hallucination (LLM)|Hallucination]] là hiện tượng [[Large Language Model]] tạo ra thông tin thực tế nghe có vẻ hợp lý nhưng lại không chính xác. Đây là một vấn đề chưa được giải quyết triệt để, đặc biệt là với các sự kiện ít được biết đến (tail distribution facts) hoặc trong các tác vụ tạo văn bản dài (longform text generation) do vấn đề [[Exposure Bias]].

**Phương pháp CoVe:**
CoVe hoạt động dựa trên giả định rằng một [[Large Language Model]], khi được nhắc nhở phù hợp, có khả năng tự tạo và thực hiện một kế hoạch để kiểm tra công việc của chính nó, sau đó kết hợp phân tích này vào một phản hồi đã được cải thiện. Quá trình CoVe bao gồm bốn bước cốt lõi:

1.  **Generate Baseline Response (Tạo phản hồi cơ sở):** [[Large Language Model]] tạo ra một phản hồi ban đầu cho truy vấn của người dùng theo cách thông thường. Phản hồi này có thể chứa các thông tin không chính xác.
2.  **Plan Verifications (Lập kế hoạch xác minh):** Dựa trên truy vấn ban đầu và phản hồi cơ sở, mô hình được nhắc nhở để tạo ra một danh sách các câu hỏi xác minh. Các câu hỏi này được thiết kế để kiểm tra các tuyên bố thực tế trong phản hồi cơ sở.
3.  **Execute Verifications (Thực hiện xác minh):** Mô hình lần lượt trả lời từng câu hỏi xác minh một cách độc lập. Việc trả lời độc lập giúp đảm bảo các câu trả lời không bị thiên vị bởi các phản hồi khác hoặc thông tin sai lệch trong phản hồi cơ sở. Sau đó, các câu trả lời này được so sánh với phản hồi gốc để tìm ra sự không nhất quán hoặc lỗi.
4.  **Generate Final Verified Response (Tạo phản hồi đã xác minh cuối cùng):** Dựa trên những điểm không nhất quán đã được phát hiện (nếu có), mô hình tạo ra một phản hồi đã sửa đổi, tích hợp các kết quả xác minh.

Mỗi bước này được thực hiện bằng cách nhắc nhở cùng một [[Large Language Model]] theo những cách khác nhau.

**Các biến thể của CoVe:**
Nghiên cứu CoVe cũng khám phá các biến thể trong bước "Execute Verifications":
*   **Joint approach:** Tạo toàn bộ chuỗi xác minh từ trái sang phải.
*   **Factored variants:** Tách biệt các bước trong chuỗi xác minh, đặc biệt là về ngữ cảnh được chú ý. Các biến thể này cho thấy hiệu suất tốt hơn vì chúng tránh được việc mô hình lặp lại các [[Hallucination (LLM)|hallucination]] đã có trong ngữ cảnh từ các thế hệ của chính nó.

**Hiệu quả:**
Các thử nghiệm cho thấy CoVe làm giảm đáng kể [[Hallucination (LLM)|hallucination]] trên nhiều tác vụ khác nhau, bao gồm các câu hỏi dựa trên danh sách từ Wikidata, MultiSpanQA dạng "closed book" và tạo văn bản dài. Các câu hỏi xác minh độc lập có xu hướng cung cấp thông tin chính xác hơn so với các sự kiện trong câu trả lời dài ban đầu, từ đó cải thiện độ chính xác tổng thể của phản hồi.

**Liên quan đến các công trình khác:**
CoVe thuộc nhóm các phương pháp [[Generation-time correction (LLM)|sửa lỗi trong quá trình tạo sinh]] và [[Self-verification (LLM)|tự xác minh]] cho [[Large Language Model]]. Nó có liên quan đến các kỹ thuật như [[Chain-of-Thought]] (CoT) và self-critique nhưng tập trung vào việc lập kế hoạch và thực hiện các bước xác minh cụ thể. Mặc dù CoVe sử dụng cách tiếp cận tự nhất quán tương tự như [[LM vs LM]], nó không sử dụng khái niệm tranh luận đa tác nhân (multi-LLM).

[[Chain-of-Verification (CoVe)]] là một bước tiến quan trọng trong việc nâng cao độ tin cậy và giảm thiểu [[Hallucination (LLM)|hallucination]] của [[Large Language Model]] thông qua khả năng tự suy luận và kiểm tra.

## Liên quan
- [[Cache-Augmented Generation (CAG)]]