---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-23'
---

# Nghiên cứu AI: Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving & — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &]] · 4 nguồn · 🗓 2026-07-13

## Tổng hợp đầy đủ

Các nghiên cứu mới tập trung giải quyết bài toán hiệu năng tính toán và tài nguyên khi triển khai các mô hình ngôn ngữ lớn (LLM) và [[Radar — Mô hình Đa phương tiện và Thị giác Máy tính|mô hình đa phương tiện]] ([[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|VLM]]).

Nghiên cứu về lượng tử hóa giới thiệu phương pháp "Signed Symmetric Quantization" (Lượng tử hóa đối xứng có dấu). Thông thường, lượng tử hóa đối xứng bỏ phí một giá trị biểu diễn âm trong bảng chữ cái số nguyên có dấu, dẫn đến lỗi cắt xén (clipping error) ở các bit thấp (như 4-bit). Bằng cách sử dụng quy tắc chọn dấu thông minh (signed absmax), phương pháp này giữ nguyên hiệu năng xử lý nhanh của định dạng đối xứng (nhanh hơn tới 2,45 lần so với bất đối xứng trên CPU AMD EPYC "Turin") nhưng giảm thiểu đáng kể lỗi lượng tử hóa.

Về mặt phục vụ mô hình (serving), khung BlockServe giải quyết vấn đề "bong bóng tính toán" do sự hội tụ không đồng đều của các yêu cầu trong mô hình dLLM (Diffusion LLM). Bằng cách trục xuất các chuỗi đã hoàn thành ngay tại ranh giới khối (block boundaries) và kết hợp thực thi trạng thái hỗn hợp, BlockServe tăng đáng kể thông lượng xử lý ngoại tuyến.

Đối với các mô hình thị giác-ngôn ngữ (VLM), nghiên cứu MOSAIC đề xuất phương pháp tìm kiếm kiến trúc phần cứng nhạy bén (hardware-aware search) để tự động cấu hình lại các mô hình đồng nhất thành cấu trúc không đồng nhất (kết hợp linear attention, sparse, low-rank). Mô hình MOSAIC-4B (phát triển từ Qwen3-VL-4B-Instruct) đạt hiệu năng tối ưu dưới các ràng buộc phần cứng khắt khe.

Cuối cùng, GeoTrace giải quyết bài toán quá tải token trong Video LLM bằng cách phân rã dữ liệu video thành các token khung xương (skeleton tokens) cố định và các token sự kiện dư thừa có thể truy vết (traceable residual event tokens), giúp giảm tải tính toán cực lớn mà không làm suy giảm khả năng hiểu video của mô hình (thử nghiệm trên LLaVA-OneVision).

---

## Nguồn (4)
- [[2026-07-13_radar_GeoTrace_Geometry-Aware_Trajec|GeoTrace: Geometry-Aware Trajectory Token Compression for Video Large Language Models]] · [link](https://arxiv.org/abs/2607.09080) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_MOSAIC_Adaptive_Inter-layer_Co|MOSAIC: Adaptive Inter-layer Composition for Efficient Heterogeneous Vision-Language Models]] · [link](https://arxiv.org/abs/2607.09029) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_BlockServe_Block-Grained_Conti|BlockServe: Block-Grained Continuous Batching for High-Throughput Diffusion LLM Serving]] · [link](https://arxiv.org/abs/2607.08930) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_Signed_Symmetric_Quantization_|Signed Symmetric Quantization for Few-Bit Integers]] · [link](https://arxiv.org/abs/2607.08779) · 📅 Mon, 13 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Tối ưu hóa Hiệu năng LLM & Tokenization]]
- [[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM]]