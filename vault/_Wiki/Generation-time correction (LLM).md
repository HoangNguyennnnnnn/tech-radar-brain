---
source_count: 1
sources:
- '[[2026-07-23_230911495_ChainOfVerification|2026-07-23 230911495 ChainOfVerification]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Các kỹ thuật suy luận nhằm phát hiện và giảm thiểu lỗi hoặc hallucination sau khi mô hình đã tạo ra phản hồi ban đầu."
aliases: ["Generation-time correction"]
---

# Generation-time correction (LLM)

Sửa lỗi trong quá trình tạo sinh là một nhóm các phương pháp nhằm cải thiện độ tin cậy của [[Large Language Model]] (LLM) bằng cách đưa ra các quyết định suy luận "trên đỉnh" của mô hình cơ sở trong quá trình tạo sinh (inference), thay vì điều chỉnh trọng số mô hình trong quá trình huấn luyện. Mục tiêu là phát hiện và giảm thiểu [[Hallucination (LLM)|hallucination]] hoặc các lỗi khác sau khi mô hình đã tạo ra một phản hồi ban đầu.

**Các kỹ thuật phổ biến:**
1.  **Dựa trên xác suất token (Token Probabilities):** Xem xét xác suất của các token được tạo ra để đánh giá độ tin cậy của phản hồi. Các token có xác suất thấp có thể chỉ ra khả năng xảy ra [[Hallucination (LLM)|hallucination]]. Ví dụ: Mielke et al. (2022), Kadavath et al. (2022).
2.  **Lấy mẫu nhiều lần (Multiple Samples):** Tạo ra nhiều phản hồi khác nhau từ mô hình và so sánh chúng để phát hiện sự không nhất quán hoặc [[Hallucination (LLM)|hallucination]]. Nếu nhiều mẫu đưa ra thông tin khác nhau cho cùng một sự kiện, đó có thể là dấu hiệu của lỗi. Ví dụ: Manakul et al. (2023).
3.  **Phát hiện và giảm thiểu dựa trên độ tin cậy thấp (Low Confidence Scores):** Xác định các phần của phản hồi có độ tin cậy thấp, sau đó kiểm tra tính đúng đắn của chúng thông qua một quy trình xác thực và sửa chữa trước khi tiếp tục tạo sinh. Ví dụ: Varshney et al. (2023).
4.  **Phát hiện sự không nhất quán (Inconsistency Detection):**
    *   **Truy vấn trực tiếp và gián tiếp:** Hỏi các câu hỏi trực tiếp và gián tiếp để kiểm tra các tham chiếu bị ảo giác. Ví dụ: Agrawal et al. (2023).
    *   **[[LM vs LM]]:** Mô phỏng một thiết lập tương tác giữa hai [[Large Language Model]], trong đó một mô hình đóng vai trò là người kiểm tra và kiểm tra tính nhất quán của đầu ra thông qua việc thẩm vấn chéo lặp đi lặp lại. Phương pháp này cho thấy hiệu quả hơn việc sử dụng điểm tin cậy trong việc phát hiện [[Hallucination (LLM)|hallucination]] cho các tác vụ QA. Ví dụ: Cohen et al. (2023).
    *   **[[Chain-of-Verification (CoVe)]]:** Sử dụng cách tiếp cận tự nhất quán bằng cách lập kế hoạch các câu hỏi xác minh, trả lời chúng một cách độc lập và sau đó sửa đổi phản hồi ban đầu dựa trên các điểm không nhất quán được tìm thấy. CoVe là một ví dụ về phương pháp tự nhất quán nhưng không sử dụng khái niệm tranh luận đa tác nhân như [[LM vs LM]].

**So với các phương pháp khác:**
Sửa lỗi trong quá trình tạo sinh khác với [[Training-time correction (LLM)|sửa lỗi trong quá trình huấn luyện]] ở chỗ nó không thay đổi trọng số của mô hình cơ sở mà thay vào đó thêm các bước xử lý logic hoặc suy luận sau khi mô hình đã tạo ra một phần hoặc toàn bộ phản hồi. Nó cũng khác với [[Augmentation (LLM)|sử dụng công cụ hỗ trợ]] ở chỗ nó chủ yếu dựa vào khả năng suy luận của chính [[Large Language Model]] (hoặc nhiều LLM) thay vì các công cụ bên ngoài.

## Liên quan
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Llama 3.1 8B]]
- [[Test-Time Training (TTT)]]
- [[Test-Time Adaptation (TTA)]]
- [[Cache-Augmented Generation (CAG)]]
- [[LLM-as-Judge Evaluation]]
- [[LLM-as-judge confound]]
- [[Chain-of-Thought]]
- [[Retrieval Augmented Generation]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[LLM Serving]]