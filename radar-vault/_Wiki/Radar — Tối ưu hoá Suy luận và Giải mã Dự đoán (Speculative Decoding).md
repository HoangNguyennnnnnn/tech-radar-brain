---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- DStreamer
- CurveK
- Bi-SSD
- Speculative Decoding
- KV Cache
updated: '2026-12-27'
status: draft
source_count: 3
---

# Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding)

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-12-05

## Điểm chính

- DStreamer áp dụng bộ chuyển đổi khuếch tán (diffusion adapter) một lượt trong mô hình, giúp tăng tốc độ phục vụ lên 3,8 lần ở mức đồng thời 64–1024.
- Phương pháp CurveK ước tính đường cong thông lượng để chọn độ dài bản dự thảo $k$ tối ưu mà không cần huấn luyện thêm hay thay đổi quy trình xác thực.
- Bi-SSD tìm kiếm mạng con dự thảo căn chỉnh với bộ xác thực ngay trên mô hình gốc, loại bỏ chi phí tính toán dư thừa ở cấp độ khối và kênh MLP.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding) (chi tiết)|Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding) — chi tiết]]

## Nguồn (3)
- [[2026-12-05_radar_DStreamer_Acceptance-Aligned_D|DStreamer: Acceptance-Aligned Diffusion Streaming for High-Throughput Serving and Online RLVR]] · [link](https://arxiv.org/abs/2612.04814) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_CurveK_Throughput-Curve_Estima|CurveK: Throughput-Curve Estimation for Batched Speculative Decoding]] · [link](https://arxiv.org/abs/2612.05252) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Beyond_the_Drafting_Boundary_B|Beyond the Drafting Boundary: Bi-Grained Self-Speculative Decoding via Verifier-Aligned Draft Subnets]] · [link](https://arxiv.org/abs/2612.05672) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa bộ nhớ KV Cache bằng kỹ thuật dự đoán Key trước Query]]
- [[Radar — Tối ưu hóa suy luận và Hiệu năng mô hình]]
- [[Radar — Các nghiên cứu cải tiến kiến trúc và tối ưu hóa chi phí vận hành Transformer]]
- [[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM]]
- [[Radar — Tối ưu Phục vụ, Tinh chỉnh & Giải mã LLM]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention]]