---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Monotonic Retrieval Paradox
- LLM-Judge
- Provenance
- Revocation Errors
updated: '2026-12-25'
status: draft
source_count: 6
---

# Kiểm chứng và độ tin cậy của AI

> ⚠️ Vấn đề · 6 nguồn · 🗓 🆕 Mới 2026-12-19

## Vấn đề

- **Nghịch lý truy xuất (MRP)**: Các mô hình LLM gặp khó khăn khi xử lý thông tin bị thay thế hoặc thu hồi trong hội thoại dài, dẫn đến việc duy trì các cam kết sai lệch. · 🗓 2026-12-19
- **Độ chính xác của LLM-Judge**: Các hệ thống tự đánh giá (LLM-judge) thường bị thổi phồng độ nhạy và sai lệch khi thiếu dữ liệu chuẩn (gold labels). · 🗓 2026-12-19
- **Lỗi thu hồi (Revocation Errors)**: Các hệ thống bộ nhớ agent thường làm rò rỉ thông tin đã bị thu hồi hoặc xóa nhầm dữ liệu hợp lệ do thiếu cơ chế quản lý nguồn gốc (provenance). · 🗓 2026-12-19

## Điểm chính

- Các nghiên cứu nhấn mạnh cần bổ sung tín hiệu ngữ cảnh (thời gian, nguồn gốc) để xác thực thông tin thay vì chỉ dựa vào nội dung văn bản.
- Phương pháp "Dawid-Skene" có thể giúp ước tính độ chính xác của các giám khảo LLM mà không cần dữ liệu chuẩn.
- Việc quản lý nguồn gốc dữ liệu là bắt buộc để tránh lỗi khi cập nhật hoặc thu hồi thông tin trong bộ nhớ của agent.

## Nguồn (6)
- [[2026-12-19_radar_Ownership_by_label_what_produc|Ownership by label: what production language models use to decide whether they wrote a turn]] · [link](https://arxiv.org/abs/2612.28125) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Judging_Without_Gold_Gold-Free|Judging Without Gold: Gold-Free Estimation of LLM-Judge Accuracy and Its Failure Modes]] · [link](https://arxiv.org/abs/2612.28080) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_From_Claims_to_Context_Holisti_2|From Claims to Context: Holistic Information Verification Requires Contextual Signals]] · [link](https://digestai.news/story/from-claims-to-context-holistic-information-verification-requires-cont?utm_source=rss) · 📅 Fri, 18 Dec 2026 05:00:00 GMT
- [[2026-12-19_radar_Retrieval-Augmented_Memory_Is_|Retrieval-Augmented Memory Is Not Enough: The Monotonic Retrieval Paradox in Long-Term Conversations]] · [link](https://arxiv.org/abs/2612.28115) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Losing_Track_of_Sources_Measur|Losing Track of Sources: Measuring and Preventing Revocation Errors in Agent Memory Systems]] · [link](https://arxiv.org/abs/2612.28144) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_From_Claims_to_Context_Holisti|From Claims to Context: Holistic Information Verification Requires Contextual Signals]] · [link](https://arxiv.org/abs/2612.27575) · 📅 Fri, 18 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá, An toàn và Kiểm soát mô hình]]
- [[Radar — Kiểm chứng, đánh giá và an toàn AI]]
- [[Radar — An toàn AI, Khả năng Giám sát & Độ Tin cậy Lý giải]]
- [[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai]]
- [[Radar — Lỗi Nhận thức và Sự Cố Đáng Tin Cậy của AI Agent]]