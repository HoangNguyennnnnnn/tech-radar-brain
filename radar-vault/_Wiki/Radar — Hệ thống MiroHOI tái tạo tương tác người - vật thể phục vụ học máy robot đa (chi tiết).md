---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-29
---

# Hệ thống MiroHOI tái tạo tương tác người - vật thể phục vụ học máy robot đa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống MiroHOI tái tạo tương tác người - vật thể phục vụ học máy robot đa]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Học từ hành vi con người là con đường nhanh nhất để phát triển trí tuệ robot đa năng. Tuy nhiên, việc ghi lại đầy đủ tương tác Người - Vật thể - Không gian (HOI) và chuyển giao nó sang các hình thái robot (embodiments) khác nhau đòi hỏi các hệ thống bắt bài chuyển động (motion capture) đắt đỏ và cố định. Nghiên cứu (arXiv:2612.32280v1) giới thiệu [[Radar — Hệ thống MiroHOI tái tạo tương tác người - vật thể phục vụ học máy robot đa|MiroHOI]] – giải pháp di động chi phí thấp giải quyết bài toán này.

MiroHOI sử dụng cấu hình kết hợp giữa camera stereo nhìn ngoài và camera nhìn từ góc người đeo. Thông qua thuật toán hiệu chỉnh thị giác không cần tấm kiểm tra (marker-free), hệ thống tái tạo chính xác chuyển động toàn thân người cùng quỹ đạo vật thể trong cùng một khung tọa độ chuẩn. Thuật toán chuyển đổi (retargeting) sau đó sẽ ánh xạ các thao tác này lên nhiều dạng robot khác nhau. Thử nghiệm thực tế chứng minh dữ liệu do MiroHOI tạo ra giúp các mô hình Vision-Language-Action (VLA) đạt tỷ lệ thành công cao hơn hẳn các phương pháp thu thập truyền thống.

---

## Nguồn (1)
- [[2026-12-23_radar_MiroHOI_From_Multi-View_Human-|MiroHOI: From Multi-View Human-Object Interaction to Cross-Embodiment Robot Learning]] · [link](https://arxiv.org/abs/2612.32280) · 📅 Tue, 22 Dec 2026 00:00:00 -0500