---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
---

# CEGAR (Counterexample-Guided Abstraction Refinement)

[[CEGAR (Counterexample-Guided Abstraction Refinement)]] là một kỹ thuật lặp lại được sử dụng rộng rãi trong kiểm chứng hình thức (formal verification) và tổng hợp chương trình (program synthesis). Nguyên lý cơ bản của CEGAR là tinh chỉnh một mô hình trừu tượng (abstract model) mỗi khi một "phản ví dụ giả" (spurious counterexample) được tìm thấy, cho thấy sự thiếu chính xác của mô hình.

**Cơ chế hoạt động:**
1.  **Trừu tượng hóa (Abstraction):** Bắt đầu với một mô hình đơn giản hóa (trừu tượng) của hệ thống.
2.  **Kiểm chứng (Verification):** Kiểm tra mô hình trừu tượng để tìm lỗi hoặc vi phạm thuộc tính.
3.  **Phân tích phản ví dụ (Counterexample Analysis):** Nếu một phản ví dụ được tìm thấy, nó sẽ được phân tích để xác định xem nó có phải là một lỗi thực sự trong hệ thống gốc hay chỉ là một lỗi do sự trừu tượng hóa (phản ví dụ giả).
4.  **Tinh chỉnh (Refinement):** Nếu phản ví dụ là giả, mô hình trừu tượng sẽ được tinh chỉnh để trở nên chính xác hơn, loại bỏ phản ví dụ giả đó. Quá trình này lặp lại cho đến khi không còn phản ví dụ giả nào hoặc đạt được độ chính xác mong muốn.

**Ứng dụng trong AI:**
Thuật toán [[WiCER]] được lấy cảm hứng trực tiếp từ CEGAR. Trong bối cảnh của [[WiCER]]:
*   "Mô hình trừu tượng" là wiki đã biên dịch.
*   "Phản ví dụ" là các truy vấn chẩn đoán mà wiki không thể trả lời chính xác do [[Information Loss (Compilation)]].
*   "Tinh chỉnh" là quá trình [[Fact Pinning]] các sự kiện bị mất để đảm bảo chúng được bảo toàn trong các lần biên dịch tiếp theo, làm cho wiki chính xác hơn.

**Liên quan:** [[WiCER]], [[Fact Pinning]], [[Information Loss (Compilation)]].