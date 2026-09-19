---
source_count: 1
sources:
- '[[2026-07-23_251018633_QueryDecomp-Bandit|2026-07-23 251018633 QueryDecomp-Bandit]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
summary: "Thuật toán Multi-Armed Bandit dựa trên Bayes giúp giải quyết bài toán cân bằng giữa khai thác (exploitation) và khám phá (exploration)."
aliases: []
---

# Thompson Sampling

**Thompson Sampling** là một thuật toán [[Multi-Armed Bandit (MAB)]] dựa trên phương pháp Bayes, được sử dụng để giải quyết [[Exploitation-Exploration Dilemma]]. Nó hoạt động bằng cách duy trì một phân phối xác suất (posterior belief) về giá trị trung bình của phần thưởng cho mỗi "arm" (cánh tay).

**Cơ chế hoạt động (trong không gian rời rạc, ví dụ với phân phối Bernoulli):**
1.  **Khởi tạo**: Gán các prior không thông tin (ví dụ: Beta priors với α=1, β=1) cho mỗi arm (sub-query). Các prior này đại diện cho niềm tin ban đầu về khả năng thành công của mỗi arm.
2.  **Lặp lại (trong ngân sách giới hạn)**:
    *   Đối với mỗi arm `i`, lấy mẫu một giá trị `θ_i` từ phân phối posterior hiện tại của nó (ví dụ: lấy mẫu `θ_i ~ Beta(α_i, β_i)`). Giá trị mẫu này đại diện cho một ước tính về giá trị trung bình của phần thưởng của arm đó.
    *   Chọn arm `a_t` có giá trị mẫu `θ_i` cao nhất. Đây là bước cân bằng giữa exploration và exploitation: các arm có độ không chắc chắn cao (phân phối rộng) có khả năng được lấy mẫu giá trị cao để khám phá, trong khi các arm đã biết là tốt (phân phối tập trung vào giá trị cao) có khả năng được khai thác.
    *   Truy xuất tài liệu tiếp theo từ danh sách xếp hạng của arm đã chọn.
    *   Quan sát phần thưởng `r(a_t, n)` (ví dụ: mức độ liên quan của tài liệu, thường là 1 cho liên quan, 0 cho không liên quan).
    *   **Cập nhật posterior**: Dựa trên phần thưởng quan sát được, cập nhật các tham số của phân phối posterior cho arm đó. Đối với phân phối Beta:
        *   Nếu phần thưởng là 1 (thành công), tăng `α` của arm đó lên 1 (`α_at ← α_at + 1`).
        *   Nếu phần thưởng là 0 (thất bại), tăng `β` của arm đó lên 1 (`β_at ← β_at + (1 - 0)`).
    *   Lưu lại quan sát để tránh truy xuất lại cùng một tài liệu.

**Ưu điểm:**
*   Tự nhiên cân bằng giữa exploration và exploitation bằng cách lấy mẫu từ phân phối posterior.
*   Hiệu quả trong việc tối đa hóa tổng phần thưởng theo thời gian.
*   Dễ dàng triển khai và hiểu.

**Trong bối cảnh [[Bandit Learning and Sub-Query Decomposition for Retrieval]]**:
*   Thompson Sampling được sử dụng để động lực chọn sub-query nào để truy xuất tài liệu tiếp theo.
*   Mỗi lần truy xuất một tài liệu và đánh giá mức độ liên quan của nó sẽ cập nhật niềm tin về tiện ích của sub-query tương ứng, giúp hệ thống đưa ra quyết định tốt hơn trong các bước tiếp theo.

**Liên quan đến:** [[Multi-Armed Bandit (MAB)]], [[Exploitation-Exploration Dilemma]], [[Bandit Learning and Sub-Query Decomposition for Retrieval]], [[Probabilistic Models]], [[Học tăng cường]].

## Liên quan
- [[Thuật toán — Multi-hop & Bandit]]