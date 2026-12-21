---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-21
---

# Kỹ thuật Định lượng và Nén Trọng số Mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Định lượng và Nén Trọng số Mô hình AI]] · 5 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Nén và định lượng mô hình (Quantization) tiếp tục là tâm điểm nghiên cứu để đưa AI lên các thiết bị hạn chế tài nguyên. Phương pháp [[Radar — Kỹ thuật Định lượng và Nén Trọng số Mô hình AI|ReCast]] giới thiệu cơ chế định dạng trọng số (weight shaping) kết hợp với tối ưu hóa tỷ lệ prefix (prefix rescaling), cho phép bù đắp lỗi định lượng tích lũy giữa các khối Transformer. Khi thử nghiệm trên Llama và Qwen3 từ 1.7B đến 70B tham số ở mức định lượng 2-bit và 3-bit, ReCast vượt trội so với các kỹ thuật định lượng số thực (RTN, GPTQ) mà không phát sinh thêm chi phí suy luận.

Trong mảng mô hình khuếch tán, TRecQ-DM khắc phục điểm yếu của kỹ thuật định lượng sau huấn luyện (PTQ) thông thường bằng cách căn chỉnh trực tiếp trạng thái kế tiếp giữa mô hình số thực và mô hình định lượng. Kỹ thuật này đạt hiệu năng PSNR, SSIM vượt trội trên 6 kiến trúc U-Net và DiT ở mức INT4, đồng thời tăng tốc độ hiệu chỉnh lên 3.75 lần. Đối với LLM, 2D-TCAE cung cấp một bộ mã hóa/giải mã (codec) dùng chung cho tất cả các lớp tuyến tính, kết hợp biến đổi Walsh-Hadamard 4x4 để đưa chi phí giải định lượng về mức 8.0 MACs/trọng số (với 4.0 MACs là phép cộng không mất chi phí nhân).

Ở cấp độ kiến trúc mạng cuộn, Multilinear Transformation Layers (MTL) đề xuất thay thế các lớp cuộn quá tham số hóa bằng các phép chiếu đa tuyến tính toàn cục trên tensor kích hoạt, giúp ResNet-50 và YOLOv11x giảm từ 20% đến 30% tham số mà vẫn giữ nguyên độ chính xác. Cuối cùng, một nghiên cứu chuyên sâu về nắn chỉnh mô hình (weight editing) cảnh báo rằng việc nén mô hình (như làm tròn 4-bit trên Qwen2.5-3B và SmolLM2-135M) có thể làm tiêu biến dữ liệu nhận dạng thực thể mà bộ nắn chỉnh cần để cấp phép chỉnh sửa, dù mô hình nén vẫn đưa ra câu trả lời đúng cho người dùng.

---

## Nguồn (5)
- [[2026-12-17_radar_Can_a_weight_editor_still_iden|Can a weight editor still identify its target after quantization?]] · [link](https://arxiv.org/abs/2612.23086) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Asymmetric_2D_Transform-Coding|Asymmetric 2D Transform-Coding Autoencoders for Low-Compute LLM Weight Compression]] · [link](https://arxiv.org/abs/2612.23087) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Beyond_Local_Reconstruction_Tr|Beyond Local Reconstruction: Transition Reconstruction for Quantizing Diffusion Models]] · [link](https://arxiv.org/abs/2612.23758) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_ReCast_Error-Compensating_Weig|ReCast: Error-Compensating Weight Shaping for Ultra-Low-Bit Quantization]] · [link](https://arxiv.org/abs/2612.19368) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Depth-_and_Rank-Selective_Mult|Depth- and Rank-Selective Multilinear Transformation Layers for Compact CNNs]] · [link](https://arxiv.org/abs/2612.27737) · 📅 Fri, 18 Dec 2026 00:00:00 -0500