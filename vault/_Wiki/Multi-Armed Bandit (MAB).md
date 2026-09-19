---
source_count: 1
sources:
- '[[2026-07-23_251018633_QueryDecomp-Bandit|2026-07-23 251018633 QueryDecomp-Bandit]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
summary: "Framework trong Reinforcement Learning giải quyết Exploitation-Exploration Dilemma bằng cách tối ưu hóa lựa chọn giữa các arm có phần thưởng chưa biết."
aliases: ["MAB"]
---

# Multi-Armed Bandit (MAB)

**Multi-Armed Bandit (MAB)** là một khuôn khổ (framework) trong [[Học tăng cường]] ([[Học tăng cường|Reinforcement Learning]]) và lý thuyết ra quyết định, được sử dụng để giải quyết [[Exploitation-Exploration Dilemma]]. Nó giả định có nhiều lựa chọn cố định (gọi là "arms" - cánh tay), mỗi lựa chọn có một phân phối phần thưởng không xác định. Người ra quyết định quan sát các "arm" một cách lặp đi lặp lại, cố gắng tối đa hóa tổng phần thưởng theo thời gian.

**Các thành phần chính:**
*   **Arms**: Các lựa chọn có sẵn để người ra quyết định chọn. Mỗi arm có một phân phối phần thưởng riêng biệt và ban đầu không xác định.
*   **Rewards**: Phần thưởng nhận được sau khi chọn một arm. Phần thưởng này cung cấp thông tin về tiện ích của arm đó.
*   **Belief**: Niềm tin về phân phối phần thưởng của mỗi arm, được tinh chỉnh khi có thêm bằng chứng (quan sát phần thưởng).
*   **Budget**: Ngân sách giới hạn về số lần chọn arm hoặc tổng thời gian ra quyết định.

**Trong bối cảnh [[Bandit Learning and Sub-Query Decomposition for Retrieval]]**:
*   **Arms**: Mỗi sub-query được phân rã từ truy vấn gốc của người dùng.
*   **Rewards**: Mức độ liên quan của tài liệu được truy xuất cho sub-query đó.
*   **Mục tiêu**: Chọn các sub-query và độ sâu truy xuất tài liệu một cách hiệu quả nhất trong một ngân sách giới hạn để tối đa hóa tổng mức độ liên quan của các tài liệu được chọn, từ đó cải thiện chất lượng của [[Retrieval Augmented Generation]].

**Đặc điểm của bài toán MAB trong RAG:**
*   Truy xuất tài liệu là một quá trình tuần tự và bị giới hạn ngân sách.
*   Mức độ liên quan của một sub-query ban đầu không chắc chắn và niềm tin này được xây dựng với mỗi tài liệu được truy xuất.
*   Việc lấy mẫu từ một arm không làm thay đổi phân phối cơ bản của arm đó.

**Thuật toán phổ biến:**
Các thuật toán MAB bao gồm [[Thompson Sampling]], UCB (Upper Confidence Bound), ε-greedy, v.v. Chúng cung cấp các chiến lược khác nhau để cân bằng giữa exploration và exploitation.

**Liên quan đến:** [[Exploitation-Exploration Dilemma]], [[Học tăng cường]], [[Bandit Learning and Sub-Query Decomposition for Retrieval]], [[Thompson Sampling]], [[Retrieval Augmented Generation]].

## Liên quan
- [[Thuật toán — Multi-hop & Bandit]]