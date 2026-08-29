---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-29
---

# Tối ưu hóa hạ tầng, Huấn luyện & Phục vụ Mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa hạ tầng, Huấn luyện & Phục vụ Mô hình AI]] · 6 nguồn · 🗓 2026-08-29

## Tổng hợp đầy đủ

- **[[Radar — Tối ưu hóa hạ tầng, Huấn luyện & Phục vụ Mô hình AI|Soup]]**: Công cụ dòng lệnh đơn giản hóa quy trình fine-tune LLM qua một file YAML duy nhất. Tính năng `stream_layers: true` (đang thử nghiệm) giữ phần mô hình cơ sở bị đóng băng ngoài VRAM và nạp từng lớp giải mã vào GPU, đạt tốc độ 119.6 tok/s với Llama-3.1-8B-Instruct + NF4 trên GPU 4GB.
- **Dynamo (ai-dynamo)**: Lớp điều phối hoạt động phía trên các công cụ suy luận, hỗ trợ phân tách xử lý prefill/decode (disaggregated serving), định tuyến nhận biết KV-cache để tránh tính toán lặp lại, và tự động mở rộng quy mô đa nút.
- **Flash Linear Attention (fla)**: Thư viện triển khai các kiến trúc mô hình tuần tự hiện đại, tương thích với phần cứng NVIDIA, AMD và Intel. Hỗ trợ các mô hình như Mamba3, YOCO (You Only Cache Once), Gated DeltaNet 2, và Mixture of Block Attention (MoBA).
- **Qdrant**: Cơ sở dữ liệu vector viết bằng Rust, cung cấp các kỹ năng agent (agent skills) giúp trợ lý AI đưa ra quyết định kỹ thuật tối ưu như phân mảnh (sharding), cô lập tenant, tìm kiếm lai (hybrid search).
- **Lance**: Định dạng hồ dữ liệu (lakehouse) mở cho AI đa phương thức, cho phép truy cập ngẫu nhiên nhanh hơn 100 lần so với Parquet mà không giảm hiệu suất quét, hỗ trợ tìm kiếm lai (vector + full-text BM25 + SQL).
- **PyTorch**: Thư viện tính toán tensor và mạng thần kinh động cốt lõi bằng Python, hỗ trợ tăng tốc GPU mạnh mẽ và tự động tính đạo hàm (autograd).

## Nguồn (6)
- [[2026-08-29_radar_qdrantqdrant|qdrant/qdrant]] · [link](https://github.com/qdrant/qdrant)
- [[2026-08-29_radar_lance-formatlance|lance-format/lance]] · [link](https://github.com/lance-format/lance)
- [[2026-08-29_radar_fla-orgflash-linear-attention|fla-org/flash-linear-attention]] · [link](https://github.com/fla-org/flash-linear-attention)
- [[2026-08-29_radar_MakazhanAlpamysSoup|MakazhanAlpamys/Soup]] · [link](https://github.com/MakazhanAlpamys/Soup)
- [[2026-08-28_radar_pytorchpytorch|pytorch/pytorch]] · [link](https://github.com/pytorch/pytorch)
- [[2026-08-28_radar_ai-dynamodynamo|ai-dynamo/dynamo]] · [link](https://github.com/ai-dynamo/dynamo)