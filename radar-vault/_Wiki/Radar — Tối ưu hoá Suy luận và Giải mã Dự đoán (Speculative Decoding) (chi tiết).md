---
type: note
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-16'
---

# Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding)]] · 3 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

Giải mã dự đoán (speculative decoding) là kỹ thuật quan trọng giúp giảm độ chậm trễ và tăng thông lượng khi phục vụ mô hình ngôn ngữ lớn (LLM). Tuy nhiên, hiệu quả của kỹ thuật này bị hạn chế khi quy mô bộ nhớ KV Cache và số lượng yêu cầu đồng thời tăng cao. Khung DStreamer đề xuất bộ chuyển đổi dạng khuếch tán (diffusion) không làm mất thông tin, tái sử dụng trực tiếp bộ nhớ KV Cache của mô hình mục tiêu mà không cần duy trì bộ nhớ KV Cache riêng cho mô hình dự thảo. Được tinh chỉnh bằng học máy tăng cường căn chỉnh chấp nhận (acceptance-aligned RL), DStreamer vượt qua các phương pháp DFlash và EAGLE-3, đạt thông lượng cao hơn tới 3,8 lần trong các kịch bản phục vụ đồng thời lớn (64-1024 concurrency) và RLVR trực tuyến.

Một thách thức khác là việc chọn độ dài bản dự thảo $k$ phù hợp trong môi trường phục vụ theo lô (batched serving). Khung CurveK giải quyết vấn đề này bằng cách ước tính đường cong thông lượng dựa trên độ sâu token được chấp nhận bởi bộ xác thực, từ đó chọn đỉnh đường cong làm độ dài $k$ động. CurveK hoàn toàn không yêu cầu huấn luyện bổ sung và thử nghiệm trên mô hình 8B, 70B trong vLLM cho thấy thông lượng cải thiện rõ rệt so với các phương pháp căn bản. Ngoài ra, phương pháp Bi-SSD (Bi-grained Self-Speculative Decoding) đề xuất hướng đi không cần huấn luyện bằng cách tìm kiếm các mạng con dự thảo (draft subnets) được căn chỉnh trực tiếp bên trong mô hình gốc. Thông qua việc phân tích mức khối và kênh MLP kết hợp với định tuyến động nhận biết thăm dò (PADR), [[Radar — Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding)|Bi-SSD]] tối ưu hóa chi phí tính toán ở phía dự thảo mà vẫn bảo đảm độ chính xác của quá trình xác thực.

---

## Nguồn (3)
- [[2026-12-05_radar_DStreamer_Acceptance-Aligned_D|DStreamer: Acceptance-Aligned Diffusion Streaming for High-Throughput Serving and Online RLVR]] · [link](https://arxiv.org/abs/2612.04814) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_CurveK_Throughput-Curve_Estima|CurveK: Throughput-Curve Estimation for Batched Speculative Decoding]] · [link](https://arxiv.org/abs/2612.05252) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Beyond_the_Drafting_Boundary_B|Beyond the Drafting Boundary: Bi-Grained Self-Speculative Decoding via Verifier-Aligned Draft Subnets]] · [link](https://arxiv.org/abs/2612.05672) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa suy luận và Hiệu năng mô hình]]