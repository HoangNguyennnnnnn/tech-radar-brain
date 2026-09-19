---
source_count: 1
sources:
- '[[2026-07-23_230911495_ChainOfVerification|2026-07-23 230911495 ChainOfVerification]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Kỹ thuật Prompt engineering khuyến khích LLM suy luận từng bước để cải thiện độ chính xác trong các tác vụ phức tạp."
aliases: ["CoT"]
---

# Chain-of-Thought

Chain-of-Thought (CoT) là một kỹ thuật [[Prompt engineering]] được giới thiệu để cải thiện khả năng suy luận của [[Large Language Model]] (LLM) bằng cách khuyến khích mô hình tạo ra một chuỗi các bước suy nghĩ trung gian trước khi đưa ra câu trả lời cuối cùng.

**Cơ chế hoạt động:**
Thay vì chỉ cung cấp câu hỏi và mong đợi câu trả lời trực tiếp, CoT hướng dẫn mô hình "tư duy từng bước" thông qua các ví dụ trong prompt (few-shot prompting) hoặc bằng cách thêm các cụm từ như "Let's think step by step" (zero-shot CoT). Điều này khiến mô hình giải thích quá trình suy luận của nó, chia nhỏ vấn đề phức tạp thành các bước nhỏ hơn và dễ quản lý hơn.

**Lợi ích:**
*   **Cải thiện khả năng suy luận:** Đặc biệt hiệu quả trong các tác vụ suy luận phức tạp như toán học, logic, và các câu hỏi [[Thuật toán — Multi-hop & Bandit|đa bước]].
*   **Tính minh bạch:** Cho phép người dùng hiểu được cách mô hình đi đến câu trả lời, giúp gỡ lỗi và đánh giá tốt hơn.
*   **Giảm lỗi:** Bằng cách suy nghĩ từng bước, mô hình có thể tự phát hiện và sửa chữa lỗi trong quá trình suy luận.

**Mối liên hệ với các kỹ thuật khác:**
Chain-of-Thought là nền tảng cho nhiều kỹ thuật suy luận nâng cao khác, bao gồm [[Self-verification (LLM)|self-verification]] và các phương pháp tự sửa lỗi. Nó cũng có thể được kết hợp với [[Retrieval Augmented Generation]] (RAG) để xác minh các bước suy luận bằng thông tin truy xuất từ bên ngoài.

[[Chain-of-Verification (CoVe)]] là một phương pháp liên quan, cũng tập trung vào việc cải thiện độ chính xác thông qua các bước trung gian, nhưng cụ thể hơn là vào việc lập kế hoạch và thực hiện các xác minh thực tế.

## Liên quan
- [[LangChain]]
- [[Generation-time correction (LLM)]]
- [[LM vs LM]]
- [[LLM Serving]]