---
type: concept
source_count: 1
sources:
- '[[2026-07-23_230911495_ChainOfVerification|2026-07-23 230911495 ChainOfVerification]]'
status: draft
tags:
- type/concept
updated: '2026-09-18'
summary: Kỹ thuật phát hiện ảo giác bằng cách mô phỏng cuộc thẩm vấn chéo giữa một
  LLM tạo sinh và một LLM kiểm tra để đối chiếu tính nhất quán.
aliases:
- LM vs LM (Cohen et al.)
---

# LM vs LM

LM vs LM là một phương pháp được giới thiệu bởi Cohen et al. (2023) nhằm phát hiện và giảm thiểu [[Hallucination (LLM)|hallucination]] trong các [[Large Language Model]] (LLM) thông qua một thiết lập tương tác.

**Cơ chế hoạt động:**
Phương pháp này mô phỏng một cuộc tranh luận hoặc thẩm vấn chéo giữa hai [[Large Language Model]]. Một LLM đóng vai trò là "người tạo sinh" (generator) đưa ra phản hồi, trong khi LLM còn lại đóng vai trò là "người kiểm tra" (examiner). Người kiểm tra sẽ liên tục đặt câu hỏi và thẩm vấn chéo đầu ra của người tạo sinh để kiểm tra tính nhất quán và phát hiện các thông tin không chính xác hoặc bị ảo giác.

**Mục đích:**
Mục tiêu chính của LM vs LM là tận dụng sự không nhất quán trong đầu ra của [[Large Language Model]] để phát hiện [[Hallucination (LLM)|hallucination]]. Bằng cách liên tục kiểm tra và đối chiếu thông tin, hệ thống có thể xác định những điểm mà mô hình tạo sinh không nhất quán với chính nó hoặc với các thông tin khác.

**Hiệu quả:**
Nghiên cứu của Cohen et al. (2023) chỉ ra rằng việc sử dụng sự không nhất quán để phát hiện [[Hallucination (LLM)|hallucination]] trong các tác vụ trả lời câu hỏi (QA tasks) có thể vượt trội hơn so với việc chỉ dựa vào điểm tin cậy (confidence scores) của mô hình.

**So sánh với [[Chain-of-Verification (CoVe)]]:**
LM vs LM và [[Chain-of-Verification (CoVe)]] đều sử dụng cách tiếp cận dựa trên sự tự nhất quán (self-consistency) để giảm thiểu [[Hallucination (LLM)|hallucination]]. Tuy nhiên, có một điểm khác biệt chính:
*   **LM vs LM:** Sử dụng một thiết lập đa tác nhân (multi-agent) hoặc đa LLM, nơi hai mô hình tương tác và tranh luận với nhau.
*   **[[Chain-of-Verification (CoVe)]]:** Sử dụng một cách tiếp cận tự nhất quán nhưng không có khái niệm tranh luận đa tác nhân. Thay vào đó, một LLM duy nhất tự lập kế hoạch các câu hỏi xác minh, tự trả lời chúng một cách độc lập, và sau đó tự sửa đổi phản hồi của mình.

Cả hai phương pháp đều thể hiện tiềm năng lớn trong việc nâng cao độ tin cậy của [[Large Language Model]] bằng cách khai thác khả năng tự kiểm tra và suy luận của chúng.

## Liên quan
- [[LLM-as-Judge Evaluation and Kripke Structure M]]
- [[Tài liệu tham khảo và Nghiên cứu Liên quan đến LLM Hallucination]]
- [[Bối cảnh và Nền tảng Kỹ thuật giảm Ảo giác LLM]]
- [[arXiv-2309.11495]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[GLM 5.2 vs. Opus]]
- [[Qwen3-4B-Instruct-2507]]
- [[LLM-as-judge confound]]
- [[Chain-of-Thought]]
- [[LLM Serving]]
- [[LLM-as-Judge Evaluation]]
- [[Self-verification (LLM)]]
- [[Augmentation (LLM)]]
- [[Training-time correction (LLM)]]

## Cập nhật [2026-09-18]

Phương pháp kiểm tra tính nhất quán đầu ra giữa hai mô hình ngôn ngữ lớn để phát hiện ảo giác.