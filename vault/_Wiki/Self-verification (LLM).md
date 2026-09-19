---
source_count: 1
sources:
- '[[2026-07-23_230911495_ChainOfVerification|2026-07-23 230911495 ChainOfVerification]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Nhóm kỹ thuật cho phép LLM tự kiểm tra, đánh giá và sửa đổi phản hồi của chính mình nhằm nâng cao độ chính xác và giảm thiểu Hallucination."
aliases: ["Tự xác minh"]
---

# Self-verification (LLM)

Self-verification (tự xác minh) là một nhóm các kỹ thuật trong lĩnh vực [[Large Language Model]] (LLM) nhằm cho phép mô hình tự kiểm tra và đánh giá tính đúng đắn của các phản hồi hoặc suy luận của chính nó. Mục tiêu là nâng cao độ chính xác và giảm thiểu [[Hallucination (LLM)|hallucination]] mà không cần sự can thiệp liên tục từ bên ngoài.

**Cơ chế hoạt động:**
Các phương pháp self-verification thường bao gồm việc:
1.  **Tạo ra một phản hồi ban đầu:** Mô hình tạo ra một câu trả lời hoặc giải pháp cho một truy vấn.
2.  **Tạo ra các bước kiểm tra:** Mô hình tự tạo ra các câu hỏi, các bước suy luận ngược, hoặc các tiêu chí để đánh giá phản hồi ban đầu.
3.  **Thực hiện kiểm tra:** Mô hình sử dụng các bước kiểm tra này để đánh giá phản hồi của mình, tìm kiếm sự không nhất quán, lỗi logic hoặc thông tin sai lệch.
4.  **Sửa đổi phản hồi:** Dựa trên kết quả kiểm tra, mô hình sửa đổi hoặc cải thiện phản hồi ban đầu.

**Ví dụ và liên hệ:**
*   **[[Chain-of-Verification (CoVe)]]:** Là một ví dụ điển hình của self-verification, nơi mô hình lập kế hoạch các câu hỏi xác minh, trả lời chúng độc lập và sau đó tạo ra một phản hồi đã được xác minh.
*   **Deductive Verification:** Một phương pháp khác sử dụng các nguyên tắc suy luận logic để xác minh các bước giải pháp.
*   **Self-critique:** Mô hình tự đánh giá và phê bình phản hồi của mình để tìm ra điểm yếu.
*   **Predicting (masked) question given the answer:** Trong các bài toán toán học, mô hình có thể cố gắng dự đoán câu hỏi (đã được che) dựa trên câu trả lời mà nó đưa ra, sử dụng điều đó làm bằng chứng cho thấy đây là giải pháp đúng. Ví dụ: Miao et al. (2023), Jiang et al. (2023a), Weng et al. (2022).

**Lợi ích:**
*   **Giảm [[Hallucination (LLM)|hallucination]]:** Bằng cách tự kiểm tra, mô hình có thể phát hiện và loại bỏ các thông tin sai lệch.
*   **Cải thiện độ chính xác:** Đặc biệt trong các tác vụ suy luận phức tạp.
*   **Tăng cường độ tin cậy:** Người dùng có thể tin tưởng hơn vào các phản hồi đã được mô hình tự xác minh.

Self-verification thường được coi là một phần của nhóm các phương pháp [[Generation-time correction (LLM)|sửa lỗi trong quá trình tạo sinh]], vì nó diễn ra sau khi mô hình đã bắt đầu tạo ra đầu ra. Nó cũng có mối liên hệ chặt chẽ với [[Chain-of-Thought]] vì cả hai đều liên quan đến việc tạo ra các bước suy luận trung gian.

## Liên quan
- [[LLM-as-Judge Evaluation and Kripke Structure M]]
- [[LM vs LM]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Self-RAG]]
- [[Reflection Tokens (Self-RAG)]]
- [[Retrieval Augmented Generation]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[LLM-as-Judge Evaluation]]
- [[LLM Serving]]
- [[LM vs LM]]
- [[Augmentation (LLM)]]
- [[Training-time correction (LLM)]]