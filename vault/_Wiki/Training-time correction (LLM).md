---
source_count: 1
sources:
- '[[2026-07-23_230911495_ChainOfVerification|2026-07-23 230911495 ChainOfVerification]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Nhóm các phương pháp điều chỉnh hoặc huấn luyện lại mô hình để giảm thiểu hallucination và cải thiện độ chính xác của LLM."
aliases: []
---

# Training-time correction (LLM)

Sửa lỗi trong quá trình huấn luyện là một nhóm các phương pháp nhằm cải thiện khả năng tạo sinh của [[Large Language Model]] (LLM) bằng cách điều chỉnh hoặc huấn luyện lại mô hình để giảm thiểu [[Hallucination (LLM)|hallucination]] và các lỗi khác. Mục tiêu là làm cho các thế hệ "raw left-to-right" của mô hình (encoder-decoder hoặc decoder-only) chính xác hơn ngay từ đầu.

**Các kỹ thuật phổ biến:**
*   **[[Học tăng cường]] ([[Học tăng cường|Reinforcement Learning]] - RL):** Sử dụng phản hồi từ một phần thưởng (reward model) để tinh chỉnh mô hình. Mô hình được khuyến khích tạo ra các phản hồi chính xác và bị phạt khi tạo ra [[Hallucination (LLM)|hallucination]]. Ví dụ: Roit et al. (2023), Wu et al. (2023).
*   **Contrastive Learning:** Huấn luyện mô hình để phân biệt giữa các thế hệ đúng và sai, hoặc giữa các thông tin thực tế và không thực tế. Điều này giúp mô hình học cách tránh tạo ra các [[Hallucination (LLM)|hallucination]]. Ví dụ: Chern et al. (2023b), Sun et al. (2023b).
*   **Điều chỉnh trọng số mô hình (Weight Adjustment):** Các phương pháp khác tập trung vào việc điều chỉnh trực tiếp các trọng số của mô hình để giảm xác suất tạo ra các thế hệ bị ảo giác. Ví dụ: Li et al. (2023).

**So với các phương pháp khác:**
Sửa lỗi trong quá trình huấn luyện khác với [[Generation-time correction (LLM)|sửa lỗi trong quá trình tạo sinh]] (như [[Chain-of-Verification (CoVe)]]) và [[Augmentation (LLM)|sử dụng công cụ hỗ trợ]] ở chỗ nó cố gắng giải quyết vấn đề tại nguồn gốc, tức là trong quá trình học của mô hình, thay vì thêm các bước xử lý sau hoặc sử dụng tài nguyên bên ngoài trong quá trình tạo sinh.

Mặc dù các phương pháp này có thể cải thiện đáng kể hiệu suất, chúng thường đòi hỏi tài nguyên tính toán lớn và dữ liệu huấn luyện đặc biệt để đạt được hiệu quả tối ưu.

## Liên quan
- [[Nén mô hình ngôn ngữ lớn]]
- [[Huấn luyện tiền liên tục (Continual Pre-training)]]
- [[LLMLingua]]
- [[LoRA (Low-Rank Adaptation)]]
- [[Test-Time Training (TTT)]]
- [[Test-Time Adaptation (TTA)]]
- [[Amortized Compression]]
- [[LLM Serving]]
- [[Self-verification (LLM)]]
- [[LM vs LM]]