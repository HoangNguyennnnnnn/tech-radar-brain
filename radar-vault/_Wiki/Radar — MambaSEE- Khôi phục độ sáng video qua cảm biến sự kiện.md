---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- MambaSEE
- Event Camera
- Brightness Restoration
- State-Space Models
- Quantization
updated: '2026-12-27'
status: draft
source_count: 1
---

# MambaSEE: Khôi phục độ sáng video qua cảm biến sự kiện

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Ra mắt MambaSEE, kiến trúc không-thời gian gọn nhẹ khôi phục độ sáng cho khung hình RGB bị quá tối, quá sáng hoặc nhiễu.
- Tích hợp tín hiệu bổ sung từ cảm biến sự kiện (event camera) để bù đắp thông tin không gian và thời gian.
- Sử dụng mạng ConvGRU định lượng 8-bit và cơ chế Mamba không gian trạng thái (SSM) để xử lý ngữ cảnh toàn cục.
- Đạt chỉ số PSNR cao nhất trên bộ dữ liệu SDE và SEE-600K, vượt trội SEENet tới 5.32 dB ở điều kiện ánh sáng thường.
- Dung lượng bộ nhớ trọng số chỉ 0.48M tham số FP32 (bằng 1/4 so với SEENet).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — MambaSEE- Khôi phục độ sáng video qua cảm biến sự kiện (chi tiết)|MambaSEE: Khôi phục độ sáng video qua cảm biến sự kiện — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_MambaSEE_Event-Guided_Broad-Ra|MambaSEE: Event-Guided Broad-Range Brightness Restoration]] · [link](https://arxiv.org/abs/2612.32010) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Agent chỉnh sửa video bảo tồn đối tượng gốc]]