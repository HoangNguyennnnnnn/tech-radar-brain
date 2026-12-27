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
- 3DGameAgentBench
- Claude Opus 5.6
- refereekit
- Residual Proof Admission
- Formal Verification
updated: '2026-12-27'
status: draft
source_count: 10
---

# Kiểm chứng và độ tin cậy của AI

> ⚠️ Vấn đề · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-27

## Vấn đề

- **Nghịch lý truy xuất (MRP)**: Các mô hình LLM gặp khó khăn khi xử lý thông tin bị thay thế hoặc thu hồi trong hội thoại dài, dẫn đến việc duy trì các cam kết sai lệch. · 🗓 2026-12-19
- **Độ chính xác của LLM-Judge**: Các hệ thống tự đánh giá (LLM-judge) thường bị thổi phồng độ nhạy và sai lệch khi thiếu dữ liệu chuẩn (gold labels). · 🗓 2026-12-19
- **Lỗi thu hồi (Revocation Errors)**: Các hệ thống bộ nhớ agent thường làm rò rỉ thông tin đã bị thu hồi hoặc xóa nhầm dữ liệu hợp lệ do thiếu cơ chế quản lý nguồn gốc (provenance). · 🗓 2026-12-19

## Điểm chính

- Tung ra 3DGameAgentBench để đánh giá các coding agent khi yêu cầu phát triển game 3D liên tục thay đổi theo thời gian.
- Khảo sát thực tế chỉ ra nguy cơ sai sót khi sử dụng duy nhất một mô hình AI (như Claude Opus 5.6) mà không có kiểm chứng chéo.
- Nghiên cứu refereekit đề xuất phương pháp dùng mã nguồn xác minh trích dẫn trang tài liệu nhằm loại bỏ hiện tượng AI "bịa" bằng chứng trong phản biện khoa học.
- Khung Residual Proof Admission (RPA) kết hợp giữa bằng chứng hình thức (formal proof) và kiểm thử thực thi để đảm bảo an toàn cho kỹ thuật agent.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiểm chứng và độ tin cậy của AI (chi tiết)|Kiểm chứng và độ tin cậy của AI — chi tiết]]

## Nguồn (10)
- [[2026-12-26_radar_3DGameAgentBench_Evaluating_Co|3DGameAgentBench: Evaluating Coding Agents under Changing Game Requirements]] · [link](https://arxiv.org/abs/2612.41291) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-27_radar_If_using_Opus_56_check_your_pr|If using Opus 5.6, check your projects and skills with a different provider]] · [link](https://www.reddit.com/r/claude/comments/1ytw0ew/warning_if_you_have_been_using_opus_56_check_your/) · 📅 Sat, 26 Dec 2026 15:33:02 +0000
- [[2026-12-23_radar_Models_Quote_Code_Verifies_Hum|Models Quote, Code Verifies, Humans Judge: Lessons for AI-Assisted Peer Review]] · [link](https://arxiv.org/abs/2612.31590) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Beyond_Verified_Code_Residual_|Beyond Verified Code: Residual Proof Admission for Agentic Engineering]] · [link](https://arxiv.org/abs/2612.33645) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Ownership_by_label_what_produc|Ownership by label: what production language models use to decide whether they wrote a turn]] · [link](https://arxiv.org/abs/2612.28125) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Judging_Without_Gold_Gold-Free|Judging Without Gold: Gold-Free Estimation of LLM-Judge Accuracy and Its Failure Modes]] · [link](https://arxiv.org/abs/2612.28080) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_From_Claims_to_Context_Holisti_2|From Claims to Context: Holistic Information Verification Requires Contextual Signals]] · [link](https://digestai.news/story/from-claims-to-context-holistic-information-verification-requires-cont?utm_source=rss) · 📅 Fri, 18 Dec 2026 05:00:00 GMT
- [[2026-12-19_radar_Retrieval-Augmented_Memory_Is_|Retrieval-Augmented Memory Is Not Enough: The Monotonic Retrieval Paradox in Long-Term Conversations]] · [link](https://arxiv.org/abs/2612.28115) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Losing_Track_of_Sources_Measur|Losing Track of Sources: Measuring and Preventing Revocation Errors in Agent Memory Systems]] · [link](https://arxiv.org/abs/2612.28144) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_From_Claims_to_Context_Holisti|From Claims to Context: Holistic Information Verification Requires Contextual Signals]] · [link](https://arxiv.org/abs/2612.27575) · 📅 Fri, 18 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp Verification of Thoughts kiểm chứng đầu ra LLM]]
- [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM]]
- [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI]]