---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Thành phần trong Online WiCER sử dụng regression head để đánh giá giá trị biên của thông tin trước khi ghim vào wiki."
aliases: []
---

# State-aware Marginal Regret Scorer

State-aware Marginal Regret Scorer là một thành phần quan trọng của thuật toán [[Online WiCER]], chịu trách nhiệm đánh giá giá trị biên của các sự kiện/thông tin ứng cử viên để quyết định xem chúng có nên được ghim (pin) vào wiki hay không.

**Chức năng:**
*   **Đánh giá giá trị biên:** Scorer này ước tính mức giảm "regret" (tổn thất) dự kiến mà việc ghim một sự kiện/thông tin ứng cử viên cụ thể sẽ mang lại, dựa trên trạng thái hiện tại của wiki (tức là những gì đã được ghim).
*   **Điều kiện theo tập hợp ghim hiện tại:** Nó "conditions on the current pin set" (điều kiện theo tập hợp ghim hiện tại), nghĩa là nó xem xét tri thức đã có sẵn trong wiki khi đánh giá một ứng cử viên mới. Điều này giúp tránh ghim các thông tin trùng lặp hoặc ít giá trị.

**Kiến trúc:**
*   **Regression Head:** Scorer được triển khai dưới dạng một regression head nhẹ.
*   **Frozen Backbone:** Regression head này được đặt trên đỉnh của một backbone [[Large Language Model|LLM]] đã đóng băng (frozen backbone). Điều này có nghĩa là các trọng số của [[Large Language Model|LLM]] cơ sở không được huấn luyện lại, chỉ có regression head là được tinh chỉnh.
*   **Unified Single-Model Architecture:** Thiết kế này cho phép một kiến trúc mô hình thống nhất, nơi cùng một [[Large Language Model|LLM]] được sử dụng cho cả việc biên dịch wiki và chấm điểm tầm quan trọng của tài liệu. Ví dụ, trong ứng dụng tài chính, một classification head được huấn luyện trên đỉnh của [[Llama 3.1 8B]].

**Vai trò trong quy trình "Pin":**
State-aware Marginal Regret Scorer cho phép một quy tắc lựa chọn ghim tham lam (greedy pin selection rule). Các sự kiện/thông tin được chọn để ghim là những sự kiện tối đa hóa mức giảm regret biên dưới ngân sách token cho phép.

**Đảm bảo:**
Việc sử dụng scorer này với quy tắc lựa chọn tham lam mang lại một đảm bảo xấp xỉ cận mô-đun (submodular approximation guarantee) là (1−1/e). Điều này có nghĩa là hiệu suất của thuật toán sẽ ít nhất là một phần nhất định của hiệu suất tối ưu mà một thuật toán tham lam có thể đạt được cho các hàm cận mô-đun.

**Ý nghĩa:**
State-aware Marginal Regret Scorer là chìa khóa để [[Online WiCER]] thực hiện "proactive, prediction-driven knowledge maintenance" (bảo trì tri thức chủ động, dựa trên dự đoán). Nó cho phép hệ thống đưa ra các quyết định thông minh về việc tài liệu nào cần được ưu tiên và tích hợp vào wiki để duy trì tính cập nhật và hiệu quả của nó trong môi trường streaming.

## Liên quan
- [[Wikipedia Domain Instantiation and Evaluation]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[Fact Pinning]]
- [[Regret Analysis (Online WiCER)]]