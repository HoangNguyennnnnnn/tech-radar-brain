---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-12
---

# Google dừng phát triển tính năng mới cho nâng cấp TensorFlow — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Google dừng phát triển tính năng mới cho nâng cấp TensorFlow]] · 2 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Google đã tuyên bố ngừng phát triển các tính năng mới cho khung làm việc học máy TensorFlow kể từ bản phát hành TensorFlow 2.22 vào ngày 9/12/2026. Trong tương lai, tài nguyên phát triển TensorFlow sẽ chỉ tập trung vào việc vá các lỗ hổng bảo mật khẩn cấp, sửa các lỗi nghiêm trọng do cộng đồng đóng góp và cập nhật tương thích với các phiên bản Python mới (như Python 3.14 vừa được hỗ trợ). Công cụ trực quan hóa TensorBoard cũng đã được tách khỏi gói cài đặt mặc định. 

Đối với các nhà phát triển bắt đầu dự án AI tạo sinh (Generative AI) mới, Google kiến nghị chuyển hướng sang sử dụng Keras 3, JAX hoặc TorchTPU (giải pháp chạy PyTorch trên chip [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|TPU]]). Ngoài ra, đối với các tác vụ học máy trên thiết bị di động và máy tính cá nhân, Google đề nghị người dùng di chuyển từ TensorFlow Lite sang khung công cụ nâng cấp [[Radar — Google dừng phát triển tính năng mới cho nâng cấp TensorFlow|LiteRT]].

---

## Nguồn (2)
- [[2026-12-12_radar_TensorFlow_Enters_Maintenance_|TensorFlow Enters Maintenance Mode]] · [link](https://developers.googleblog.com/whats-new-in-tensorflow-222/) · 📅 Fri, 11 Dec 2026 23:26:07 +0000
- [[2026-12-12_radar_Google_ends_TensorFlow_feature|Google ends TensorFlow feature work, recommends Keras 3, JAX and TorchTPU]] · [link](https://www.aiaffairs.com/technology/google-tensorflow-222-maintenance-mode/) · 📅 Fri, 11 Dec 2026 18:20:56 +0000