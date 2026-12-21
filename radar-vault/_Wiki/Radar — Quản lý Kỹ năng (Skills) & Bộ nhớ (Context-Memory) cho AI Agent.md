---
aliases:
- OpenViking
- OpenSpace
- AAS Core
- AG Kit
- Cangjie Skill
- last30days-skill
- OpenMetadata
- LightRAG
- Context Database
- RAG
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-09-19
---

# Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent

> 🔬 Nghiên cứu · 9 nguồn · 🗓 🔄 Cập nhật 2026-09-19

## Điểm chính

- OpenViking là cơ sở dữ liệu ngữ cảnh mã nguồn mở cho AI Agent, tổ chức bộ nhớ và kỹ năng dưới dạng hệ thống tệp ảo `viking://`.
- OpenSpace đóng vai trò là lớp quản lý kỹ năng ([[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|Skill Management]] Layer) giúp [[AI Agent]] tìm kiếm, đánh giá và tiến hóa kỹ năng qua mỗi lần chạy.
- AAS Core cung cấp bảng điều khiển cục bộ chứa hơn 1.987 kỹ năng để các coding agent tự động lựa chọn và lập kế hoạch.
- AG Kit là bộ công cụ kỹ thuật agent tối ưu cho Google Antigravity, tích hợp sẵn các quy tắc, định tuyến chuyên gia và cơ chế an toàn.
- Cangjie Skill chắt lọc các phương pháp luận từ sách, video dài và [[Radar — Danh sách podcast AI đáng chú ý năm 2026|podcast]] thành các kỹ năng AI có thể thực thi được.
- last30days-skill là kỹ năng [[AI Agent]] giúp tìm kiếm và tổng hợp thông tin từ Reddit, X, YouTube, HN và [[Radar — Agent Giao dịch Tài chính & Thị trường Dự đoán|Polymarket]] dựa trên tương tác thực tế của người dùng.
- AI không chỉ cần cơ sở dữ liệu thô mà cần ngữ cảnh (context) và bộ nhớ ([[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|memory]]) được cấu trúc hóa.
- **OpenViking (15)** của Volcengine lưu trữ bộ nhớ, tài nguyên và kỹ năng của agent dưới dạng một hệ thống tệp ảo (`viking://`) với cơ chế tải phân tầng (L0, L1, L2).
- **OpenMetadata (5)** đóng vai trò là lớp ngữ cảnh mở (Open Context Layer) kết nối siêu dữ liệu kỹ thuật và chất lượng dữ liệu thành một đồ thị tri thức.
- **LightRAG (51)** (nghiên cứu từ HKU tại EMNLP 2025) tối ưu hóa RAG nhanh và đơn giản, tích hợp OpenSearch và các chiến lược chia nhỏ văn bản mới.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent (chi tiết)|Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent — chi tiết]]

## Nguồn (9)
- [[2026-07-31_radar_kangarookingcangjie-skill|kangarooking/cangjie-skill]] · [link](https://github.com/kangarooking/cangjie-skill)
- [[2026-07-30_radar_volcengineOpenViking|volcengine/OpenViking]] · [link](https://github.com/volcengine/OpenViking)
- [[2026-07-30_radar_HKUDSOpenSpace|HKUDS/OpenSpace]] · [link](https://github.com/HKUDS/OpenSpace)
- [[2026-07-29_radar_sickn33agentic-awesome-skills|sickn33/agentic-awesome-skills]] · [link](https://github.com/sickn33/agentic-awesome-skills)
- [[2026-07-29_radar_vudovnag-kit|vudovn/ag-kit]] · [link](https://github.com/vudovn/ag-kit)
- [[2026-07-29_radar_mvanhornlast30days-skill|mvanhorn/last30days-skill]] · [link](https://github.com/mvanhorn/last30days-skill)
- [[2026-08-22_radar_open-metadataOpenMetadata|open-metadata/OpenMetadata]] · [link](https://github.com/open-metadata/OpenMetadata)
- [[2026-08-22_radar_volcengineOpenViking|volcengine/OpenViking]] · [link](https://github.com/volcengine/OpenViking)
- [[2026-08-21_radar_HKUDSLightRAG|HKUDS/LightRAG]] · [link](https://github.com/HKUDS/LightRAG)

## Liên quan
- [[Radar — Quản lý ngữ cảnh, bộ nhớ và điều phối AI Agent (Context, Memory & Orchestration)]]
- [[Radar — Nền tảng và Công cụ Phát triển AI Agent]]
- [[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ (chi tiết)]]
- [[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ]]
- [[Radar — Quản lý dữ liệu, Metadata và Phân tích cho AI (chi tiết)]]