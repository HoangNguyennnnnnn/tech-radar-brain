---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-31
status: draft
source_count: 1
---

# Phát hiện lỗ hổng bảo mật trên MCP Server với MCP-TRIDENT — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phát hiện lỗ hổng bảo mật trên MCP Server với MCP-TRIDENT]] · 1 nguồn · 🗓 2026-12-31

## Tổng hợp đầy đủ

Giao thức Model Context Protocol (MCP) giúp kết nối AI Agent với các hệ thống bên ngoài nhưng tiềm ẩn rủi ro lộ thao tác nhạy cảm do đầu vào không tin cậy. Đội ngũ nghiên cứu giới thiệu MCP-TRIDENT, giải pháp tự điều chỉnh theo kho mã nguồn để phát hiện lỗ hổng trên MCP Server. Phương pháp này kết hợp mô hình CodeQL có thể tái sử dụng với việc truy vấn tự động theo từng kho mã để khôi phục luồng dữ liệu khả nghi. Đánh giá trên MCP-RepoCVE (129 CVEs), MCP-TRIDENT đạt Recall 91,47% và F1-score 79,46%, vượt trội trong việc phân định bản mã có lỗi và bản mã đã vá.

---

## Nguồn (1)
- [[2026-12-31_radar_MCP-TRIDENT_Finding_MCP_Server|MCP-TRIDENT: Finding MCP Server Vulnerabilities through Repository-Adaptive Query Synthesis]] · [link](https://arxiv.org/abs/2612.46434) · 📅 Wed, 30 Dec 2026 00:00:00 -0500
