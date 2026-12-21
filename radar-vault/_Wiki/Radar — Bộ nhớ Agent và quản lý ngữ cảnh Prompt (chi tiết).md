---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-18
---

# Bộ nhớ Agent và quản lý ngữ cảnh Prompt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ nhớ Agent và quản lý ngữ cảnh Prompt]] · 5 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Hệ thống bộ nhớ ([[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|Memory]]) và ngữ cảnh (Context) là nền tảng cho [[AI Agent]] hoạt động dài hạn nhưng tồn tại nhiều bất cập. Nghiên cứu thực nghiệm trên các hệ thống [[Radar — Bộ nhớ Agent và quản lý ngữ cảnh Prompt|Graphiti]], Cognee, Mem0 cho thấy khi lưu trữ thông tin xưng hô phụ thuộc người nói ("my mom", "my brother"), các agent bị lỗi gộp sai thực thể (false merges) với tỷ lệ cao vượt trội so với câu văn nêu rõ tên thực thể. Để định hình lại mảng này, DORY xây dựng bộ từ điển SKOS phân loại khái niệm bộ nhớ; hệ thống KG-Memory chuyển đổi tri thức bảo trì truyền miệng của kỹ thuật viên thành đồ thị tri thức để tránh thất thoát khi thay đổi nhân sự; và [[Radar — Quản lý chi phí token AI và giải pháp tự động hóa của Ramp|RAMP]] tổ chức thẻ nhớ [[Radar — Quản trị và an toàn AI|rủi ro]] (risk [[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|memory]] cards) giúp agent di chuyển tránh được 78% mối nguy ẩn. Nhằm giải quyết chi phí vận hành [[Radar — Bộ nhớ Agent và quản lý ngữ cảnh Prompt|prompt cache]] (nơi các đợt ghi lại cache chiếm tới 68% chi phí đầu vào), đề xuất [[Radar — Bộ nhớ Agent và quản lý ngữ cảnh Prompt|Frames]] bổ sung một lớp ngữ cảnh mới bằng cách khai báo các file `FRAME.md` có định danh và phiên bản cố định, giúp ổn định vị trí token và ngăn chặn tình trạng lãng phí ngân sách do ghi lại prompt.

---

## Nguồn (5)
- [[2026-12-18_radar_RAMP_Risk-Aware_Memory-Guided_|RAMP: Risk-Aware Memory-Guided Planning for Embodied Agents]] · [link](https://arxiv.org/abs/2612.25795) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_The_Duty_to_Remember_Memory_th|The Duty to Remember Memory: the DORY Unified SKOS Thesaurus of Memory Definitions]] · [link](https://arxiv.org/abs/2612.26458) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_My_Mom_Is_Not_Your_Mom_Measuri|My Mom Is Not Your Mom: Measuring False Merges of Context-Dependent Reference in Agent Memory]] · [link](https://arxiv.org/abs/2612.25673) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_KG-Based_Memory_of_Interventio|KG-Based Memory of Intervention Scenarios and Decisions for Agents Assisting Industrial Maintenance]] · [link](https://arxiv.org/abs/2612.26456) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Frames_The_Prompt_Cache_as_a_T|Frames: The Prompt Cache as a Third Category of Agent Context, Beside Memory and Skills]] · [link](https://arxiv.org/abs/2612.25352) · 📅 Thu, 17 Dec 2026 00:00:00 -0500