---
source_count: 1
sources:
- '[[2026-07-23_230911495_ChainOfVerification|2026-07-23 230911495 ChainOfVerification]]'
status: draft
summary: Hiện tượng mô hình ngôn ngữ lớn tạo ra thông tin nghe có vẻ hợp lý nhưng
  sai lệch thực tế hoặc không có căn cứ.
tags:
- type/concept
type: concept
updated: '2026-09-18'
aliases: ["Ảo giác (LLM)"]
---

# Hallucination (LLM)

Hallucination trong ngữ cảnh của [[Large Language Model]] (LLM) là hiện tượng mô hình tạo ra thông tin thực tế nghe có vẻ hợp lý nhưng lại không chính xác hoặc không có căn cứ. Đây là một vấn đề nan giải và chưa được giải quyết hoàn toàn trong lĩnh vực [[Large Language Model]].

**Đặc điểm:**
*   **Plausible yet incorrect:** Thông tin được tạo ra thường có vẻ đáng tin cậy, phù hợp với ngữ cảnh và phong cách của phần còn lại của văn bản, nhưng lại sai về mặt thực tế.
*   **Unsolved issue:** Dù các mô hình ngày càng lớn và được huấn luyện trên lượng dữ liệu khổng lồ, vấn đề này vẫn tồn tại.

**Nguyên nhân:**
*   **Lesser known facts (Torso and Tail Distribution Facts):** Các mô hình thường gặp khó khăn với những sự kiện ít phổ biến, hiếm khi xuất hiện trong dữ liệu huấn luyện. Trong những trường hợp này, mô hình có thể tạo ra một phản hồi thay thế, thường là một thực thể tương tự nhưng không chính xác.
*   **Exposure Bias:** Trong các tác vụ tạo văn bản dài (longform text generation) bao gồm nhiều câu hoặc đoạn văn, vấn đề hallucination có thể trở nên trầm trọng hơn do [[Exposure Bias]]. Điều này xảy ra khi mô hình được huấn luyện để dự đoán từ tiếp theo dựa trên các từ đúng trước đó, nhưng trong quá trình tạo sinh thực tế, nó phải dựa vào các từ mà chính nó đã tạo ra, có thể chứa lỗi.
*   **Inconsistencies in training data:** Dữ liệu huấn luyện khổng lồ có thể chứa các thông tin mâu thuẫn hoặc lỗi thời, dẫn đến việc mô hình học được các thông tin không chính xác.

**Tác động:**
Hallucination làm giảm độ tin cậy của [[Large Language Model]], đặc biệt trong các ứng dụng yêu cầu độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]] như trả lời câu hỏi, tóm tắt tài liệu, hoặc tạo nội dung thông tin.

**Các phương pháp giảm thiểu:**
Các phương pháp giảm thiểu hallucination có thể được chia thành ba loại chính:
1.  **[[Training-time correction (LLM)|Sửa lỗi trong quá trình huấn luyện]]:** Cố gắng cải thiện quá trình tạo sinh từ trái sang phải bằng cách điều chỉnh trọng số mô hình thông qua [[Học tăng cường]], Contrastive Learning, hoặc các phương pháp khác.
2.  **[[Generation-time correction (LLM)|Sửa lỗi trong quá trình tạo sinh]]:** Đưa ra các quyết định suy luận "trên đỉnh" của [[Large Language Model]] cơ sở để làm cho chúng đáng tin cậy hơn. Ví dụ: xem xét xác suất của các token được tạo, lấy mẫu nhiều lần, phát hiện sự không nhất quán (như trong [[LM vs LM]] hoặc [[Chain-of-Verification (CoVe)]]).
3.  **[[Augmentation (LLM)|Sử dụng công cụ hỗ trợ]]:** Sử dụng các công cụ bên ngoài để giúp giảm thiểu hallucination, chẳng hạn như [[Retrieval Augmented Generation]] (RAG) để cung cấp thông tin thực tế, các công cụ kiểm tra thực tế (fact-checking tools), hoặc liên kết đến các tài liệu bên ngoài với attribution.

[[Chain-of-Verification (CoVe)]] là một ví dụ điển hình của phương pháp [[Generation-time correction (LLM)|sửa lỗi trong quá trình tạo sinh]] nhằm giải quyết vấn đề hallucination bằng cách khuyến khích mô hình tự kiểm tra và điều chỉnh.

## Liên quan
- [[Frontier LLMs]]
- [[LM vs LM]]
- [[Bối cảnh và Nền tảng Kỹ thuật giảm Ảo giác LLM]]
- [[Tài liệu tham khảo và Nghiên cứu Liên quan đến LLM Hallucination]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[LLM-as-judge confound]]
- [[Lost in the Middle Problem]]
- [[LLM Serving]]
- [[Attention Dilution]]

## Cập nhật [2026-09-18]

## Đo lường & Đánh giá Hallucination

- [[RAGAS (Retrieval Augmented Generation Assessment)|RAGAS]]: framework reference-free đánh giá RAG, trong đó **Faithfulness metric** đo mức độ câu trả lời grounded trong context (phân rã thành statements → verify từng cái).
- **SelfCheckGPT** (Manakul et al., 2023): phát hiện hallucination bằng cách so sánh nhiều câu trả lời sampled — factual answers ổn định hơn.
- **FActScore** (Min et al., 2023): đánh giá atomic factual precision bằng cách liên kết claim với external [[Knowledge base]].