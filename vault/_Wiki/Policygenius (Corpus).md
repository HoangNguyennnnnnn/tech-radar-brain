---
source_count: 2
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
summary: "Tập hợp 30 bài viết về tài chính, bảo hiểm được dùng làm kịch bản đánh giá hiệu suất Full-context KV cache inference so với RAG."
aliases: []
---

# Policygenius (Corpus)

Policygenius (Corpus) là một tập hợp gồm 30 bài viết được tuyển chọn từ trang web Policygenius.com, một nguồn thông tin về bảo hiểm và tài chính. Các bài viết này bao gồm các chủ đề như bảo hiểm nhân thọ, bảo hiểm tàn tật và lập kế hoạch tài sản.

**Đặc điểm:**
*   **Kích thước:** Tổng cộng khoảng 67.000 token (trung bình khoảng 2.250 token/bài viết).
*   **Phù hợp với ngữ cảnh LLM:** Kích thước này chiếm khoảng 70% cửa sổ ngữ cảnh 96K token của một [[Large Language Model]].
*   **Tri thức được tuyển chọn:** Các bài viết này đã được biên tập và tuyển chọn kỹ lưỡng, do đó chúng được coi là một "wiki đã biên dịch" (compiled wiki) theo phân loại của [[LLM Wiki Pattern by Andrej Karpathy]].

**Vai trò trong nghiên cứu WiCER:**
Trong nghiên cứu về [[WiCER]], Policygenius (Corpus) được sử dụng làm kịch bản tốt nhất (best-case scenario) để đánh giá [[Full-context KV cache inference]]. Trên tập dữ liệu được tuyển chọn này, [[Full-context KV cache inference]] đã chứng minh hiệu suất vượt trội so với [[Retrieval Augmented Generation]] về chất lượng (4.38 so với 4.08/5) và tốc độ (nhanh hơn 7.3 lần TTFT). Điều này cho thấy tiềm năng của phương pháp LLM Wiki khi tri thức đã được tối ưu hóa trước.

**Liên quan:** [[Full-context KV cache inference]], [[Retrieval Augmented Generation]], [[RepLiQA]], [[LLM Wiki Pattern by Andrej Karpathy]], [[Large Language Model]].

## Cập nhật [2026-07-23]

Predictive CEGAR là một sự mở rộng của mô hình [[CEGAR (Counterexample-Guided Abstraction Refinement)]] truyền thống, chuyển đổi từ tinh chỉnh phản ứng sang tinh chỉnh chủ động, dựa trên dự đoán. Khái niệm này được giới thiệu trong khuôn khổ [[Streaming Knowledge Compilation]] và thuật toán [[Online WiCER]].

**CEGAR truyền thống:**
Trong [[CEGAR (Counterexample-Guided Abstraction Refinement)]] gốc và thuật toán [[WiCER (Wiki-memory Compile, Evaluate, Refine)]], vòng lặp tinh chỉnh hoạt động theo cách phản ứng:
1.  Biên dịch một wiki.
2.  Đánh giá nó bằng các câu hỏi thăm dò (probe questions).
3.  Chẩn đoán các sự kiện/thông tin bị thiếu (missing facts) thông qua các "counterexample" (ví dụ phản bác) hoặc lỗi QA.
4.  Ghim (pin) các sự kiện bị thiếu đó.
5.  Biên dịch lại.

**Sự mở rộng của Predictive CEGAR:**
Predictive CEGAR thay đổi cách tiếp cận này bằng cách không chờ đợi các "counterexample" được phát hiện một cách phản ứng thông qua các lỗi QA. Thay vào đó, nó sử dụng một [[Materiality Signal (ϕt)]] để dự đoán các khoảng trống tri thức tiềm ẩn trước khi chúng được bộc lộ bởi các truy vấn.
*   **Chủ động (Proactive):** Thay vì phản ứng với các lỗi đã xảy ra, hệ thống chủ động xác định các thông tin quan trọng có khả năng gây ra khoảng trống tri thức trong tương lai.
*   **Dựa trên dự đoán (Prediction-driven):** Việc tinh chỉnh được thúc đẩy bởi các dự đoán từ [[Materiality Signal (ϕt)]] về tầm quan trọng thông tin của các tài liệu mới.

**Cách thức hoạt động trong [[Online WiCER]]:**
Trong [[Online WiCER]], Predictive CEGAR được thực hiện thông qua các bước "Mine", "Score", "Pin" và "Compile":
1.  **Mine:** Trích xuất các sự kiện ứng cử viên từ luồng tin tức.
2.  **Score:** Đánh giá giá trị biên của chúng bằng cách sử dụng [[Materiality Signal (ϕt)]] và [[State-aware Marginal Regret Scorer]].
3.  **Pin:** Ghim các sự kiện được dự đoán là quan trọng một cách chủ động.
4.  **Compile:** Cập nhật wiki.

**Ý nghĩa:**
Predictive CEGAR cho phép các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] duy trì tính cập nhật và chính xác trong các môi trường thông tin thay đổi liên tục, nơi giả định về một corpus tĩnh không còn đúng. Nó áp dụng cho bất kỳ miền nào mà các khoảng trống tri thức có thể được dự đoán từ các tín hiệu streaming.