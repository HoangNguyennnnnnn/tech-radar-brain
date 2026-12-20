---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Cơ chế Chú ý Thưa CubeSA cho Diffusion Transformer Đa phương thức — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ chế Chú ý Thưa CubeSA cho Diffusion Transformer Đa phương thức]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Mô hình [[Radar — Cơ chế Chú ý Thưa CubeSA cho Diffusion Transformer Đa phương thức|Diffusion Transformers]] (DiT) tạo video và âm thanh độ phân giải cao bị hạn chế bởi chi phí tính toán tăng theo bình phương độ dài chuỗi token. Kỹ thuật chú ý thưa truyền thống thường chọn các khối token (blocks) thô, gây lãng phí tính toán vào các vùng lân cận không liên quan hoặc bỏ sót các chi tiết nhỏ lẻ. 
**[[Radar — Cơ chế Chú ý Thưa CubeSA cho Diffusion Transformer Đa phương thức|CubeSA]]** giải quyết triệt để vấn đề này bằng cơ chế chú ý thưa cấp token được tối ưu cho phần cứng GPU. Bằng cách nhóm các query lân cận trong không gian-thời gian thành một khối "cube", các query này có thể chia sẻ cùng một danh sách các key quan trọng được chọn lọc động, từ đó phân bổ lại chi phí đọc bộ nhớ Key-Value và tính điểm. Thử nghiệm trên các tác vụ tạo video/âm thanh hỗn hợp và tạo ảnh theo điều kiện chứng minh [[Radar — Cơ chế Chú ý Thưa CubeSA cho Diffusion Transformer Đa phương thức|CubeSA]] cải thiện cả tốc độ xử lý thực tế trên GPU lẫn chất lượng tín hiệu hình ảnh/âm thanh đầu ra.

---

## Nguồn (1)
- [[2026-12-18_radar_CubeSA_Token-Level_Sparse_Atte|CubeSA: Token-Level Sparse Attention for Multimodal Diffusion Transformers]] · [link](https://arxiv.org/abs/2612.25814) · 📅 Thu, 17 Dec 2026 00:00:00 -0500