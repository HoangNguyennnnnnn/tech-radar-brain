---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["CubeSA", "Diffusion Transformers", "Token-Level Sparse Attention", "Audiovisual Generation", "DiT Acceleration"]
updated: 2026-12-18
status: draft
source_count: 1
---

# Cơ chế Chú ý Thưa CubeSA cho Diffusion Transformer Đa phương thức

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- CubeSA cung cấp khung chú ý thưa ở cấp độ token (token-level sparse attention) cho mô hình Diffusion Transformer (DiT) đã tiền huấn luyện.
- Gom nhóm các query không gian-thời gian cục bộ thành các khối lập phương (cubes) dùng chung danh sách key chọn lọc động, giúp giảm tải băng thông GPU.
- Sử dụng bộ đánh chỉ số hạng thấp (low-rank indexer) để chọn key trực tuyến mà không cần lan truyền ngược trên mô hình gốc.
- Tăng tốc độ suy luận DiT từ $1.40\times$ đến $1.63\times$ thực tế và tăng chất lượng tín hiệu audiovisual PSNR thêm $+2.7$ đến $+5.7$ dB.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Cơ chế Chú ý Thưa CubeSA cho Diffusion Transformer Đa phương thức (chi tiết)|Cơ chế Chú ý Thưa CubeSA cho Diffusion Transformer Đa phương thức — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_CubeSA_Token-Level_Sparse_Atte|CubeSA: Token-Level Sparse Attention for Multimodal Diffusion Transformers]] · [link](https://arxiv.org/abs/2612.25814) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
