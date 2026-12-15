---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Phương pháp lấy mẫu đầu cơ TESS tăng tốc suy luận LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp lấy mẫu đầu cơ TESS tăng tốc suy luận LLM]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Các kỹ thuật lấy mẫu đầu cơ ([[Radar — Phương pháp lấy mẫu đầu cơ TESS tăng tốc suy luận LLM|Speculative Sampling]]) truyền thống thường yêu cầu một [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]] (draft model) chạy song song, gây tốn bộ nhớ VRAM. Nghiên cứu TESS phát hiện trong nhiều lĩnh vực chuyên ngành, văn bản đầu ra chứa tỷ lệ lớn các mẫu câu cố định. TESS sử dụng ngay các đoạn mẫu này làm token dự đoán và bắt mô hình chính xác nhận trong một bước duy nhất. Phương pháp này tích hợp dễ dàng vào vLLM, giúp tăng tốc độ tổng thể từ 1.1 đến 4.6 lần tùy thuộc vào tỷ lệ văn bản mẫu có trong đầu ra.

---

## Nguồn (1)
- [[2026-12-10_radar_TESS_Template-Enhanced_Specula|TESS: Template-Enhanced Speculative Sampling for High-Performance LLM Inference]] · [link](https://arxiv.org/abs/2612.14213) · 📅 Thu, 10 Dec 2026 00:00:00 -0500