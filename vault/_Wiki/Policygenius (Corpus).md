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

# Policygenius (Corpus)

[[Policygenius (Corpus)]] là một tập hợp gồm 30 bài viết được tuyển chọn từ trang web Policygenius.com, một nguồn thông tin về bảo hiểm và tài chính. Các bài viết này bao gồm các chủ đề như bảo hiểm nhân thọ, bảo hiểm tàn tật và lập kế hoạch tài sản.

**Đặc điểm:**
*   **Kích thước:** Tổng cộng khoảng 67.000 token (trung bình khoảng 2.250 token/bài viết).
*   **Phù hợp với ngữ cảnh LLM:** Kích thước này chiếm khoảng 70% cửa sổ ngữ cảnh 96K token của một [[Large Language Model]].
*   **Tri thức được tuyển chọn:** Các bài viết này đã được biên tập và tuyển chọn kỹ lưỡng, do đó chúng được coi là một "wiki đã biên dịch" (compiled wiki) theo phân loại của [[LLM Wiki Pattern by Andrej Karpathy]].

**Vai trò trong nghiên cứu WiCER:**
Trong nghiên cứu về [[WiCER]], [[Policygenius (Corpus)]] được sử dụng làm kịch bản tốt nhất (best-case scenario) để đánh giá [[Full-context KV cache inference]]. Trên tập dữ liệu được tuyển chọn này, [[Full-context KV cache inference]] đã chứng minh hiệu suất vượt trội so với [[Retrieval Augmented Generation]] về chất lượng (4.38 so với 4.08/5) và tốc độ (nhanh hơn 7.3 lần TTFT). Điều này cho thấy tiềm năng của phương pháp LLM Wiki khi tri thức đã được tối ưu hóa trước.

**Liên quan:** [[Full-context KV cache inference]], [[Retrieval Augmented Generation]], [[RepLiQA]], [[LLM Wiki Pattern by Andrej Karpathy]], [[Large Language Model]].