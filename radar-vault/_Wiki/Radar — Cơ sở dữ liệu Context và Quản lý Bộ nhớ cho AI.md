---
aliases:
- OpenMetadata
- OpenViking
- LightRAG
- Context Database
- RAG
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-08-23'
---

# Cơ sở dữ liệu Context và Quản lý Bộ nhớ cho AI

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-08-22

## Điểm chính

- AI không chỉ cần cơ sở dữ liệu thô mà cần ngữ cảnh (context) và bộ nhớ ([[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|memory]]) được cấu trúc hóa.
- **[[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent|OpenViking]] (15)** của Volcengine lưu trữ bộ nhớ, tài nguyên và kỹ năng của agent dưới dạng một hệ thống tệp ảo (`viking://`) với cơ chế tải phân tầng (L0, L1, L2).
- **OpenMetadata (5)** đóng vai trò là lớp ngữ cảnh mở (Open Context Layer) kết nối siêu dữ liệu kỹ thuật và chất lượng dữ liệu thành một đồ thị tri thức.
- **LightRAG (51)** (nghiên cứu từ HKU tại EMNLP 2025) tối ưu hóa RAG nhanh và đơn giản, tích hợp OpenSearch và các chiến lược chia nhỏ văn bản mới.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Cơ sở dữ liệu Context và Quản lý Bộ nhớ cho AI (chi tiết)|Cơ sở dữ liệu Context và Quản lý Bộ nhớ cho AI — chi tiết]]

## Nguồn (3)
- [[2026-08-22_radar_open-metadataOpenMetadata|open-metadata/OpenMetadata]] · [link](https://github.com/open-metadata/OpenMetadata)
- [[2026-08-22_radar_volcengineOpenViking|volcengine/OpenViking]] · [link](https://github.com/volcengine/OpenViking)
- [[2026-08-21_radar_HKUDSLightRAG|HKUDS/LightRAG]] · [link](https://github.com/HKUDS/LightRAG)

## Liên quan
- [[Radar — Quản lý ngữ cảnh, bộ nhớ và điều phối AI Agent (Context, Memory & Orchestration)]]
- [[Radar — Quản lý dữ liệu, Metadata và Phân tích cho AI (chi tiết)]]
- [[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent]]
- [[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent (chi tiết)]]