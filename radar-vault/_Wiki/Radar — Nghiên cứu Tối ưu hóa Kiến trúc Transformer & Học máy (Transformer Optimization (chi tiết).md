---
type: note
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-12'
---

# Nghiên cứu Tối ưu hóa Kiến trúc Transformer & Học máy (Transformer Optimization  — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu Tối ưu hóa Kiến trúc Transformer & Học máy (Transformer Optimization]] · 7 nguồn · 🗓 2026-06-30

## Tổng hợp đầy đủ

- **DiScoFormer (Bài 7)**: Nghiên cứu từ Viện Trí tuệ Nhân tạo Allen (Allen Institute for AI) giới thiệu DiScoFormer, một mô hình Transformer duy nhất có khả năng ước lượng đồng thời cả mật độ (density) và điểm số (score) của phân phối dữ liệu từ một tập mẫu hữu hạn, giải quyết bài toán đánh đổi giữa khả năng tổng quát hóa và độ chính xác trong các mô hình tạo sinh dựa trên khuếch tán (diffusion-based models).
- **WattLayer (Bài 18)**: Đề xuất một mô hình ước lượng năng lượng tiêu thụ khi suy luận của các kiến trúc AI theo từng lớp (layer-wise), không phụ thuộc vào tác vụ cụ thể. Được đánh giá trên tập dữ liệu khổng lồ gồm hơn 100.000 lớp của 295 kiến trúc mạng thần kinh, mô hình đạt sai số trung vị chỉ 19.6%, vượt trội so với các phương pháp hiện hành và có khả năng áp dụng cho các tác vụ mới mà không cần huấn luyện lại từ đầu.
- **LiteLoRA (Bài 24)**: Nghiên cứu chỉ ra rằng các adapter [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|LoRA]] đặc thù cho từng tác vụ trong học liên tục (Continual Learning) có sự trùng lặp không gian con rất lớn (dư thừa rank thấp). Nhóm tác giả đề xuất LiteLoRA, một cơ chế cổng tự động học lúc huấn luyện để quyết định xem nên tuyển dụng một adapter mới hay tái sử dụng các biểu diễn rank thấp hiện có, giúp giảm 20-70% số lượng adapter hoạt động mà vẫn giữ nguyên hiệu suất.
- **Vision Transformers bất biến O(2) (Bài 27)**: Giới thiệu một họ mô hình Vision Transformer bất biến (equivariant) với các phân nhóm rời rạc bất kỳ của O(2), giúp mã hóa các đối xứng phẳng trong nhận diện hình ảnh, đặc biệt hiệu quả trong các kịch bản khan hiếm dữ liệu huấn luyện.
- **Context-Ready Transformer (Bài 45)**: Kiến trúc mạng thần kinh hồi quy mới được xây dựng từ khối Transformer D lớp, giúp tiền ngữ cảnh hóa từng token bằng một mạng hiệu chỉnh trước khi đưa vào khối xử lý chính. Mô hình D=5 vượt trội hơn Transformer 12 lớp tiêu chuẩn trong khi tạo ra tốc độ nhanh hơn 1.7 lần trên GPU A100; phiên bản D=1 đạt tốc độ suy luận nhanh hơn 2.6 lần so với Transformer 6 lớp.
- **Flexformer (Bài 49)**: Đề xuất mô hình Transformer tuyến tính linh hoạt dựa trên các tính năng Fourier ngẫu nhiên, cho phép học các nhân chú ý (attention kernels) trực tiếp từ dữ liệu thay vì sử dụng các nhân cố định, giúp giải quyết hiệu quả các chuỗi dài với độ phức tạp tuyến tính.
- **StoMPP (Bài 51)**: Giới thiệu StoMPP (Stochastic Masked Partial Progressive Binarization), một khung huấn luyện đóng băng lũy tiến theo từng lớp từ đầu vào đến đầu ra bằng các mặt nạ ngẫu nhiên mềm, giúp khắc phục hiện tượng suy giảm độ chính xác do sai lệch lan truyền ngược trong các mạng thần kinh nhị phân (BNNs) độ sâu lớn.

---

## Nguồn (7)
- [[2026-06-30_radar_DiScoFormer_One_transformer_fo|DiScoFormer: One transformer for density and score, across distributions]] · [link](https://huggingface.co/blog/allenai/discoformer) · 📅 Mon, 29 Jun 2026 18:02:48 GMT
- [[2026-06-30_radar_WattLayer_Get_Layers_Right_to_|WattLayer: Get Layers Right to Estimate Inference Energy of Neural Networks]] · [link](https://arxiv.org/abs/2606.27841) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_When_One_Adapter_Speaks_for_Ma|When One Adapter Speaks for Many: Discovering Low-Rank Redundancy in Continual Fine-Tuning]] · [link](https://arxiv.org/abs/2606.28117) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_A_Unified_Framework_for_Vision|A Unified Framework for Vision Transformers Equivariant to Discrete Subgroups of $\mathrm{O}(2)$]] · [link](https://arxiv.org/abs/2606.27864) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_The_Context-Ready_Transformer|The Context-Ready Transformer]] · [link](https://arxiv.org/abs/2606.27538) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Flexformer_Flexible_Linear_Tra|Flexformer: Flexible Linear Transformer with Learnable Attention Kernel]] · [link](https://arxiv.org/abs/2606.27748) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Layerwise_Progressive_Freezing|Layerwise Progressive Freezing: A Training Scaffold for Depth-Scalable Binary Networks]] · [link](https://arxiv.org/abs/2606.27759) · 📅 Mon, 29 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Phân tích cơ chế Transformer, bài toán động lực học và chỉnh sửa chuyển động]]