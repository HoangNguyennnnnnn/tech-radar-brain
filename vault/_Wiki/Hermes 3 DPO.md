---
type: concept
tags:
- type/concept
sources:
- 2026-09-23_arxiv_240811857_Hermes_3_Technical_Report
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Direct Preference Optimization for Hermes 3
summary: "Giai đoạn tinh chỉnh Direct Preference Optimization (DPO) cho Hermes 3 sử dụng adapter LoRA và optimizer RMSProp."
---

# Hermes 3 DPO

Giai đoạn huấn luyện Direct Preference Optimization (DPO) cho Hermes 3, sử dụng adapter LoRA và optimizer RMSProp, mang lại cải thiện vừa phải cho biến thể 8B nhưng không đáng kể cho các biến thể lớn hơn.

## Tổng quan và Vai trò

**Hermes 3 DPO** là giai đoạn tinh chỉnh (fine-tuning) tiếp theo trong quy trình phát triển của [[Hermes 3 (LLM)]], được thực hiện sau giai đoạn Supervised Fine-Tuning (SFT) dựa trên [[Hermes 3 SFT Dataset]]. Mục tiêu của giai đoạn này là tối ưu hóa hành vi của mô hình bằng cách sử dụng kỹ thuật Direct Preference Optimization (DPO), một phương pháp phổ biến trong việc điều chỉnh các [[Large Language Model|mô hình ngôn ngữ lớn]] (LLM) để phù hợp hơn với sở thích của con người. Quá trình này là một phần không thể thiếu trong [[Huấn luyện và Quy trình Đào tạo Hermes 3]], đảm bảo rằng các biến thể như [[Hermes 3 8B]], [[Hermes 3 70B]] và [[Hermes 3 405B]] đạt được chất lượng phản hồi cao nhất trước khi được triển khai.

## Cấu hình Kỹ thuật và Siêu tham số

Để thực hiện DPO, các kỹ sư của [[AI Hermes (Nous Research)|Nous Research]] đã áp dụng một adapter [[LoRA (Low-Rank Adaptation)]] thay vì huấn luyện toàn bộ trọng số mô hình. Cấu hình cụ thể của adapter LoRA được thiết kế để nhắm vào tất cả các lớp tuyến tính (linear layers) trong [[Transformer (deep learning)|kiến trúc Transformer]], với các siêu tham số sau:

*   **Rank ($r$):** 32
*   **Alpha ($\alpha$):** 16
*   **Dropout:** 0.05

Việc chọn các tham số này nhằm cân bằng giữa khả năng thích ứng của adapter và độ phức tạp tính toán, giúp quá trình huấn luyện hiệu quả hơn mà vẫn duy trì được sự ổn định của mô hình gốc.

Về mặt tối ưu hóa, quá trình DPO sử dụng optimizer **RMSProp**. Lịch trình learning rate được thiết lập với peak learning rate là $3 \times 10^{-6}$, áp dụng lịch trình suy giảm tuyến tính (linear decay schedule) sau 9 bước warmup. Ngoài ra, kỹ thuật **NEFTune** được tích hợp với tham số $\alpha=5$ để tăng cường tính đa dạng và giảm thiểu overfitting trong quá trình huấn luyện.

## Kết quả Thực nghiệm và Tác động Hiệu suất

Kết quả đánh giá sau khi áp dụng DPO cho thấy sự khác biệt rõ rệt giữa các quy mô mô hình:

1.  **Mô hình 8B:** DPO mang lại tác động vừa phải nhưng tích cực trên các benchmark đánh giá. Điều này cho thấy việc tinh chỉnh bằng DPO có hiệu quả nhất định trong việc cải thiện chất lượng phản hồi của [[Hermes 3 8B]].
2.  **Mô hình lớn hơn (70B, 405B):** Đối với các biến thể có tham số lớn hơn, cải thiện hiệu suất từ DPO là không đáng kể. Do đó, quyết định được đưa ra là giữ lại checkpoint từ giai đoạn SFT cho các mô hình này thay vì sử dụng checkpoint DPO.

Sự khác biệt này có thể liên quan đến việc các mô hình lớn hơn đã đạt được mức độ hội tụ tốt hơn ở giai đoạn SFT, khiến các điều chỉnh thêm từ DPO không tạo ra sự khác biệt có ý nghĩa thống kê. Các số liệu chi tiết về hiệu suất trước và sau DPO có thể được tham khảo tại [[Hermes 3 (LLM) — Bảng số liệu (nguồn)]].

## Tham khảo

*   [[Hermes 3 (LLM)]]
*   [[Hermes 3 SFT Dataset]]
*   [[Huấn luyện và Quy trình Đào tạo Hermes 3]]
*   [[LoRA (Low-Rank Adaptation)]]
*   [[Hermes 3 8B]]
*   [[Hermes 3 70B]]
*   [[Hermes 3 405B]]
*   [[Hermes 3 (LLM) — Bảng số liệu (nguồn)]]