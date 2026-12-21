---
aliases:
- Agent Memory
- DORY Thesaurus
- Context-Dependent Reference
- Graphiti
- Frames
- Prompt Cache
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-18'
---

# Bộ nhớ Agent và quản lý ngữ cảnh Prompt

> ⚠️ Vấn đề · 5 nguồn · 🗓 🆕 Mới 2026-12-18

## Vấn đề

- Bộ nhớ của [[AI Agent]] thường xuyên gặp lỗi gộp nhầm đại từ phụ thuộc ngữ cảnh (Context-Dependent Reference Merges), ví dụ gộp "mẹ của tôi" từ hai người nói khác nhau thành một nhân vật duy nhất (Graphiti bị lỗi ở 39/120 kịch bản). · 🗓 2026-12-18
- Chi phí ghi cache (cache writes) chiếm 54-68% ngân sách input prompt của agent dù tỷ lệ hit-rate báo cáo cao, do thiếu cơ chế quản lý cấu trúc prompt ổn định. · 🗓 2026-12-18

## Điểm chính

- Từ điển DORY chuẩn hóa các định nghĩa về bộ nhớ (con người, doanh nghiệp, AI agent) dựa trên chuẩn SKOS.
- [[Radar — Quản lý chi phí token AI và giải pháp tự động hóa của Ramp|RAMP]] ứng dụng bộ nhớ [[Radar — Quản trị và an toàn AI|rủi ro]] theo phân cấp để điều hướng an toàn cho agent định vị, giảm số tập vi phạm quy tắc từ 13 xuống 0.
- Hệ thống KG-Memory cấu trúc hóa tri thức bảo trì công nghiệp thành Đồ thị tri thức (Knowledge Graph) phục vụ tác vụ bảo dưỡng thiết bị.
- Khai báo Frames - danh mục ngữ cảnh thứ 3 (bên cạnh [[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|Memory]] và [[Radar — Tùy chỉnh và Mở rộng Khả năng AI|Skills]]), sử dụng file `FRAME.md` ổn định theo byte để tối ưu hóa chi phí Prompt Cache.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bộ nhớ Agent và quản lý ngữ cảnh Prompt (chi tiết)|Bộ nhớ Agent và quản lý ngữ cảnh Prompt — chi tiết]]

## Nguồn (5)
- [[2026-12-18_radar_RAMP_Risk-Aware_Memory-Guided_|RAMP: Risk-Aware Memory-Guided Planning for Embodied Agents]] · [link](https://arxiv.org/abs/2612.25795) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_The_Duty_to_Remember_Memory_th|The Duty to Remember Memory: the DORY Unified SKOS Thesaurus of Memory Definitions]] · [link](https://arxiv.org/abs/2612.26458) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_My_Mom_Is_Not_Your_Mom_Measuri|My Mom Is Not Your Mom: Measuring False Merges of Context-Dependent Reference in Agent Memory]] · [link](https://arxiv.org/abs/2612.25673) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_KG-Based_Memory_of_Interventio|KG-Based Memory of Intervention Scenarios and Decisions for Agents Assisting Industrial Maintenance]] · [link](https://arxiv.org/abs/2612.26456) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Frames_The_Prompt_Cache_as_a_T|Frames: The Prompt Cache as a Third Category of Agent Context, Beside Memory and Skills]] · [link](https://arxiv.org/abs/2612.25352) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Chẩn đoán sự cố Prompt Cache và nén KV-Cache bằng KVBytePack]]
- [[Radar — Chẩn đoán sự cố Prompt Cache và nén KV-Cache bằng KVBytePack (chi tiết)]]
- [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM]]