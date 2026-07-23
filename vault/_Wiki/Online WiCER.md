---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
---

# Online WiCER

[[Online WiCER]] là một thuật toán được thiết kế để triển khai khuôn khổ [[Streaming Knowledge Compilation]], mở rộng [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] sang môi trường dữ liệu streaming. Nó chuyển đổi vòng lặp tinh chỉnh của [[WiCER]] từ chẩn đoán phản ứng sang bảo trì tri thức chủ động, dựa trên dự đoán.

**Mục tiêu:**
Duy trì một wiki đã biên dịch (compiled wiki) trong một ngân sách token cố định, giảm thiểu "cumulative regret" (tổn thất tích lũy) so với một oracle có khả năng nhìn trước hoàn hảo, bằng cách sử dụng một [[Materiality Signal (ϕt)]] để ghim (pin) chủ động các thông tin quan trọng.

**Các bước của thuật toán:**
1.  **Mine (Khai thác):** Trích xuất các sự kiện/thông tin ứng cử viên từ các bài báo tin tức đến liên tục.
2.  **Score (Chấm điểm):** Đánh giá "marginal value" (giá trị biên) của mỗi sự kiện/thông tin bằng cách sử dụng một [[State-aware Marginal Regret Scorer]]. Scorer này là một regression head trên một backbone [[Large Language Model|LLM]] đã đóng băng, ước tính mức giảm regret dự kiến của mỗi ứng cử viên dựa trên những gì đã được ghim.
3.  **Pin (Ghim):** Chọn các sự kiện/thông tin một cách tham lam (greedily) để tối đa hóa mức giảm regret biên trong ngân sách token. Các ghim cũ bị loại bỏ thông qua một hàng đợi ưu tiên có trọng số phân rã (decay-weighted priority queue).
4.  **Compile (Biên dịch):** Thực hiện cập nhật wiki tăng dần hàng ngày và biên dịch lại [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] hoàn chỉnh định kỳ sau mỗi Tr bước.

**Đóng góp chính:**
*   **Ghim chủ động dựa trên [[Materiality Signal (ϕt)]]:** Sử dụng tín hiệu ϕt để dự đoán các khoảng trống tri thức và ghim thông tin trước khi có truy vấn.
*   **[[State-aware Marginal Regret Scorer]]:** Một thành phần quan trọng cho phép lựa chọn ghim tham lam với đảm bảo xấp xỉ cận mô-đun (submodular approximation guarantee) (1−1/e).
*   **Đảm bảo hội tụ chính thức:** Thuật toán có đảm bảo regret tích lũy O(√TlogK), trong đó sai số dự đoán ε=E[|ϕ t − ˆϕt|] là thuật ngữ duy nhất phụ thuộc vào miền.
*   **[[Predictive CEGAR]] formalization:** Mở rộng mô hình [[CEGAR (Counterexample-Guided Abstraction Refinement)]] phản ứng sang tinh chỉnh chủ động, dựa trên dự đoán.

**Mối quan hệ với các khái niệm khác:**
*   **[[WiCER (Wiki-memory Compile, Evaluate, Refine)]]:** [[Online WiCER]] là một phiên bản mở rộng của [[WiCER]] cho môi trường streaming.
*   **[[Retrieval Augmented Generation|RAG]] và [[Cache-Augmented Generation (CAG)]]:** [[Online WiCER]] và các hệ thống wiki LLM khác cung cấp một giải pháp thay thế cho [[RAG]] bằng cách biên dịch tri thức vào [[KV Cache]] để suy luận nhanh hơn mà không có độ trễ truy xuất.
*   **[[GraphRAG]] và [[RAPTOR (RAG)]]:** Các phương pháp biên dịch tri thức khác, nhưng [[Online WiCER]] tập trung vào môi trường streaming.

**Ứng dụng thực tế:**
[[Online WiCER]] đã được minh họa thành công trong lĩnh vực tài chính (sử dụng [[Abnormal Stock Volatility]] làm tín hiệu) và Wikipedia (sử dụng [[Abnormal Edit Ratio (AER)]] làm tín hiệu), chứng minh khả năng tổng quát hóa của nó.

## Liên quan
- [[Wiki Compiler]]
- [[Wiki Compiler Implementations (Insight)]]
- [[Fact Pinning]]