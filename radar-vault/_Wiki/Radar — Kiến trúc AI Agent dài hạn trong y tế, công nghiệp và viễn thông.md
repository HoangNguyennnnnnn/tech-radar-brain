---
type: note
aliases:
- VENOM
- MedAgentBench
- Progressive Autonomy
- ISTO
- LENS 5G
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-28'
---

# Kiến trúc AI Agent dài hạn trong y tế, công nghiệp và viễn thông

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- VENOM là agent embodied vận hành liên tục với kiến trúc đa não (multi-brain), duy trì bộ nhớ phân tầng và quản lý tác vụ đa thời hạn (standing duties, missions, reminders, tasks).
- Nghiên cứu quy trình EHR đa agent (Bài 35) cho thấy việc không chia sẻ lịch sử đơn thuốc của bệnh nhân khiến 100% các vụ thử nghiệm bỏ sót đơn trùng lặp, nhưng cấp quyền xem hồ sơ giúp ngăn chặn 100% lỗi này.
- Khung quản trị tự chủ tiệm tiến (Bài 36) rút lại quyền tự động của agent thị giác khi phát hiện độ tin cậy suy giảm, giúp giảm 38% số lượng quyết định tự động lỗi trong thực nghiệm MVTec LOCO AD.
- Kiến trúc ontology [[ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)|ISTO]] + [[ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)|SEELE]] (Bài 39) giúp agent quản lý tài sản công nghiệp đạt tỷ lệ truy xuất dữ liệu 98.72% và trả lời đúng 93.59% trên IBM AssetOpsBench.
- LENS áp dụng tiếp cận Neuro-Symbolic và SQL trên [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|DuckDB]] để phân tích log 5G hàng triệu dòng, nâng độ chính xác hiểu ngôn ngữ tự nhiên từ 41.3% lên 87.7% và giảm 90% số token tiêu thụ.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiến trúc AI Agent dài hạn trong y tế, công nghiệp và viễn thông (chi tiết)|Kiến trúc AI Agent dài hạn trong y tế, công nghiệp và viễn thông — chi tiết]]

## Nguồn (5)
- [[2026-12-15_radar_VENOM_A_Persistent_Embodied_Ag|VENOM: A Persistent Embodied Agent with Continuous Presence, Multi-Horizon Tasks, and Evidence-Preserving Memory]] · [link](https://arxiv.org/abs/2612.18131) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Policy_Placement_and_Evidence_|Policy Placement and Evidence Access in Multi-Agent EHR Workflows]] · [link](https://arxiv.org/abs/2612.17996) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Policy-Governed_Progressive_Au|Policy-Governed Progressive Autonomy for Vision Agents]] · [link](https://arxiv.org/abs/2612.17843) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Ontology-Driven_Agents_for_Ind|Ontology-Driven Agents for Industrial Asset Operations]] · [link](https://arxiv.org/abs/2612.18004) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_LENS_A_Log-Evidence-Grounded_N|LENS: A Log-Evidence-Grounded Neuro-Symbolic Agent for Large-Scale Analytics over 5G Log Traces]] · [link](https://arxiv.org/abs/2612.17584) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tác nhân AI (AI Agents) và Tự động hóa quy trình]]