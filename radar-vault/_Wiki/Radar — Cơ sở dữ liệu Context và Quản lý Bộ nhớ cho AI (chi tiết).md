---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-08-22
status: draft
source_count: 3
---

# Cơ sở dữ liệu Context và Quản lý Bộ nhớ cho AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ sở dữ liệu Context và Quản lý Bộ nhớ cho AI]] · 3 nguồn · 🗓 2026-08-22

## Tổng hợp đầy đủ

- **OpenViking (Volcengine)**: Cơ sở dữ liệu ngữ cảnh mã nguồn mở cho AI agent. Thay vì truy vấn một vector store dạng hộp đen, agent duyệt ngữ cảnh của chính nó bằng các lệnh quen thuộc như `ls`, `tree`, `find` thông qua giao thức `viking://`. Dữ liệu được chia làm 3 tầng: L0 (tóm tắt), L1 (tổng quan), L2 (chi tiết) để tải theo nhu cầu, giúp cắt giảm chi phí token.
- **OpenMetadata**: Nền tảng quản lý siêu dữ liệu và catalog dữ liệu, kết nối các tín hiệu chất lượng dữ liệu, lineage (nguồn gốc dữ liệu), quyền sở hữu, chính sách và hợp đồng dữ liệu thành một đồ thị tri thức siêu dữ liệu thống nhất. Cung cấp MCP server để AI agent có được ngữ cảnh quản trị cần thiết.
- **LightRAG (HKUDS)**: Đề xuất giải pháp Retrieval-Augmented Generation đơn giản và nhanh chóng. Các tính năng mới (cập nhật đến giữa 2026) bao gồm nhận diện tiêu đề thông minh cho tài liệu Word, tích hợp RagAnything để trích xuất nội dung đa phương thức (qua MinerU/Docling), hỗ trợ 4 chiến lược chia nhỏ văn bản (Fix, Recursive, Vector, Paragraph) và cấu hình LLM theo vai trò cụ thể.

## Nguồn (3)
- [[2026-08-22_radar_open-metadataOpenMetadata|open-metadata/OpenMetadata]] · [link](https://github.com/open-metadata/OpenMetadata)
- [[2026-08-22_radar_volcengineOpenViking|volcengine/OpenViking]] · [link](https://github.com/volcengine/OpenViking)
- [[2026-08-21_radar_HKUDSLightRAG|HKUDS/LightRAG]] · [link](https://github.com/HKUDS/LightRAG)
