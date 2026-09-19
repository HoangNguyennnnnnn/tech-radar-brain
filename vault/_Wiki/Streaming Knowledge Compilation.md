---
source_count: 10
sources:
- '[[Retrieval_augmented_generation]]'
- '[[Knowledge_graph]]'
- '[[PageRank]]'
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- 00_Inbox/2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG.md
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Khung phương pháp biên dịch tri thức từ luồng tài liệu liên tục vào KV Cache để tối ưu suy luận mà không bị độ trễ như RAG truyền thống."
aliases: []
---

# Streaming Knowledge Compilation

**Streaming Knowledge Compilation** là một khung phương pháp luận giải quyết bài toán biên dịch tri thức từ một luồng tài liệu liên tục thay đổi vào các [[KV Cache]] được điền sẵn (pre-filled KV caches) của LLM nhằm tối ưu hóa hiệu năng suy luận mà không gặp phải độ trễ truy xuất như [[RAG truyền thống]].

Khung làm việc này giải quyết hạn chế của các phương pháp như [[GraphRAG]], RAPTOR, hoặc WiCER truyền thống vốn giả định một corpus tĩnh (static corpus) — một giả định thường thất bại trong các môi trường thông tin biến động liên tục.

## Phát biểu bài toán (Formalization)
Cho một luồng tài liệu (document stream), một ngân sách token cố định (fixed token budget), và các truy vấn tương lai chưa biết trước tại thời điểm nạp dữ liệu (ingestion time), hệ thống cần duy trì một wiki đã biên dịch sao cho giảm thiểu hối tiếc tích lũy (cumulative regret) so với một oracle ngoại tuyến có khả năng tiên tri hoàn hảo (offline oracle with perfect foresight).

## Tín hiệu Materiality (Informational Importance)
Trọng tâm của phương pháp là một tín hiệu materiality:
$$\phi_t(k, n) \in [0, 1]$$
Tín hiệu này đánh giá tầm quan trọng thông tin của tài liệu $n$ đối với thực thể $k$ tại thời điểm $t$. Nó đóng vai trò là một đại diện (surrogate) cho độ liên quan của truy vấn, cho phép chủ động ghim (proactive pinning) thông tin vào [[KV Cache]] trước khi truy vấn thực tế đến.

### Giới hạn hối tiếc (Regret Bound)
Hệ thống đạt được giới hạn hối tiếc lý thuyết:
$$O(\sqrt{T \log K})$$
Trong đó sai số dự đoán $\epsilon = \mathbb{E}[|\phi_t - \hat{\phi}_t|]$ là đại lượng đặc thù duy nhất của miền dữ liệu.

## Các miền thực nghiệm và kết quả benchmark

### 1. Miền Tài chính (Finance)
- **Tín hiệu $\phi_t$**: Biến động cổ phiếu bất thường ([[Abnormal Stock Volatility]]) được dự đoán bởi một đầu phân loại đóng băng [[Llama 3.1 8B]].
- **Hiệu năng**: Đạt AUROC = 0.728 trên 76K bài báo (phân tách thời gian nghiêm ngặt). Các bài báo được dự đoán là quan trọng (material) có biến động thực tế phía trước cao hơn 1.49 lần.
- **Đánh giá QA**: Trên 173 cặp khớp, hối tiếc tích lũy tài chính hội tụ về $-20.0$ ($-0.12$/bước).

### 2. Miền Wikipedia
- **Tín hiệu $\phi_t$**: Tỷ lệ Chỉnh sửa Bất thường ([[Abnormal Edit Ratio (AER)]]), đại diện cho tốc độ chỉnh sửa được chuẩn hóa chéo.
- **Đánh giá QA**: Trên 119 cặp khớp, hối tiếc Wikipedia là $+16.0$ ($+0.13$/bước). Dấu dương xác nhận nội dung chỉnh sửa của Wikipedia thực sự là thông tin sau huấn luyện (post-training) — ngữ cảnh phong phú hơn liên tục cải thiện điểm số (No Wiki đạt 3.80 so với Oracle đạt 4.74).

## Đóng góp khoa học
Nghiên cứu thiết lập rằng phân tích hối tiếc (regret analysis) — chứ không phải điểm QA tuyệt đối — mới là số liệu đánh giá đáng tin cậy cho các hệ thống tri thức biên dịch, do sự nhiễu loạn của phương pháp LLM-as-judge đối với các sự thật sau huấn luyện. Phương pháp này sử dụng hình thức hóa dự đoán dựa trên [[CEGAR (Counterexample-Guided Abstraction Refinement)]].

## Tài liệu tham khảo
- *Streaming Knowledge Compilation: Proactive Materiality-Scored Pinning for Time-Evolving LLM Wikis* (arXiv:2606.09877).

## Liên quan
- [[Online WiCER framework]]
- [[Knowledge base]]
- [[Embedding Cache]]
- [[Full-Context KV cache inference vs RAG Benchmarks]]
- [[Knowledge Graph]]
- [[LLM Wiki Pattern by Andrej Karpathy]]