---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-10
status: draft
source_count: 2
---

# Kỹ thuật huấn luyện học máy với nhãn nhiễu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật huấn luyện học máy với nhãn nhiễu]] · 2 nguồn · 🗓 2026-12-10

## Tổng hợp đầy đủ

Học máy trong điều kiện dữ liệu chứa nhãn nhiễu (Learning with Noisy Labels - LNL) đòi hỏi các phương pháp lọc mẫu hiệu quả. Khung NOVA giải quyết hạn chế của các phương pháp cũ bằng cách khai thác hiệu ứng học sớm trên toàn bộ mạng lưới ở độ phân giải kênh/neuron. Hệ thống mở rộng sự lan truyền tầm quan trọng neuron sang giám sát nhiễu, thiết lập giới hạn trên điều kiện cho sai số xấp xỉ và sử dụng lập trình động phân cấp đơn điệu để phân bổ hạn ngạch chọn lọc mẫu.
Song song đó, Darwinian Training đưa ra cơ chế tự thích ứng đơn mạng (single-network). Phương pháp này tính toán trọng số của từng mẫu dựa trên lịch sử huấn luyện của chính nó. Thử nghiệm trên các tập dữ liệu CIFAR-10, CIFAR-100 và Fashion-MNIST dưới mức nhiễu 20–60% cho thấy Darwinian Training đạt thứ hạng trung bình tốt nhất trong số các phương pháp đơn mạng và vượt trội hơn ở độ chính xác epoch cuối cùng trên CIFAR-100.

---

## Nguồn (2)
- [[2026-12-10_radar_NOVA_Neural_Observation_for_In|NOVA: Neural Observation for Informative-Redundant View Auditing in Learning with Noisy Labels]] · [link](https://arxiv.org/abs/2612.14176) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Darwinian_Training_History-Dep|Darwinian Training: History-Dependent Soft Reweighting for Learning with Noisy Labels]] · [link](https://arxiv.org/abs/2612.13761) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
