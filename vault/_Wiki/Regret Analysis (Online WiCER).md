---
type: concept
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
updated: '2026-09-18'
summary: Phương pháp đánh giá hiệu suất hệ thống bằng cách đo lường tổn thất tích
  lũy so với một oracle ngoại tuyến lý tưởng.
aliases: []
---

# Regret Analysis (Online WiCER)

Regret Analysis (Online WiCER) là một phương pháp đánh giá đáng tin cậy được sử dụng trong khuôn khổ [[Streaming Knowledge Compilation]] và thuật toán [[Online WiCER]]. Nó được đề xuất như một thước đo hiệu suất chính xác hơn so với các điểm QA tuyệt đối, đặc biệt khi [[LLM-as-judge confound]] xuất hiện với các sự kiện "post-training facts" (sự kiện sau huấn luyện).

**Mục tiêu:**
Đo lường sự khác biệt về hiệu suất giữa thuật toán [[Online WiCER]] (hoặc bất kỳ hệ thống tri thức đã biên dịch nào) và một "offline oracle" (oracle ngoại tuyến) có khả năng nhìn trước hoàn hảo. Mục tiêu của [[Streaming Knowledge Compilation]] là giảm thiểu "cumulative regret" (tổn thất tích lũy) này.

**Định nghĩa Regret:**
Regret tại một thời điểm t được định nghĩa là sự khác biệt giữa hiệu suất của oracle (biết trước tất cả các truy vấn và tài liệu quan trọng trong tương lai) và hiệu suất của thuật toán trực tuyến (phải đưa ra quyết định dựa trên thông tin hiện có). Cumulative regret là tổng regret qua thời gian T.

**Công thức và Đảm bảo:**
Nghiên cứu chứng minh một định lý phân rã regret, cho thấy regret tích lũy là O(√TlogK), trong đó:
*   T là số bước thời gian.
*   K là số lượng thực thể.
*   Thuật ngữ duy nhất phụ thuộc vào miền là sai số dự đoán ε=E[|ϕ t − ˆϕt|], là sai số giữa [[Materiality Signal (ϕt)]] thực tế và tín hiệu dự đoán. Điều này khẳng định rằng khuôn khổ áp dụng cho bất kỳ tín hiệu quan trọng nào có giới hạn.

**Tại sao Regret Analysis (Online WiCER) lại đáng tin cậy hơn:**
*   **Khắc phục [[LLM-as-judge confound]]:** Khi sử dụng [[Large Language Model|LLM]] làm trọng tài để đánh giá câu trả lời, tri thức tham số của [[Large Language Model|LLM]] có thể làm sai lệch kết quả. Regret Analysis (Online WiCER) tập trung vào việc so sánh với một oracle lý tưởng, giúp cô lập hiệu suất thực sự của hệ thống trong việc xử lý thông tin mới.
*   **Đo lường khả năng thích ứng:** Nó đánh giá khả năng của hệ thống trong việc thích ứng với một corpus thay đổi liên tục và đưa ra các quyết định ghim chủ động để duy trì tính cập nhật của tri thức.
*   **Đánh giá trên "matched pairs":** Việc đánh giá được thực hiện trên các cặp đối sánh (matched pairs) để so sánh hiệu suất của hệ thống với và không có thông tin mới được biên dịch, hoặc so sánh với một oracle biết trước thông tin đó.

**Kết quả trong nghiên cứu:**
*   **Tài chính:** Regret tích lũy hội tụ về −20.0 (trung bình −0.12/step), cho thấy hiệu suất tốt hơn oracle.
*   **Wikipedia:** Regret là +16.0 (trung bình +0.13/step), với dấu dương xác nhận rằng nội dung chỉnh sửa của Wikipedia thực sự là "post-training". Điều này cho thấy ngữ cảnh phong phú hơn từ wiki cập nhật liên tục cải thiện điểm số (No Wiki 3.80 so với Oracle 4.74), loại bỏ sự nhiễu loạn có mặt trong đánh giá tài chính.

Regret Analysis (Online WiCER) cung cấp một khung đánh giá mạnh mẽ và minh bạch cho các hệ thống tri thức động, đảm bảo rằng các cải tiến được đo lường là do khả năng của hệ thống trong việc quản lý tri thức streaming, chứ không phải do các yếu tố nhiễu loạn bên ngoài.

## Liên quan
- [[Scoring and Regret Optimization Formulas]]
- [[Comparative Benchmarks and Execution Performance of Online WiCER]]
- [[Wikipedia Domain Instantiation and Evaluation]]
- [[Online WiCER framework]]
- [[Realized Volatility]]
- [[Retrieval Augmented Generation]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[State-aware Marginal Regret Scorer]]