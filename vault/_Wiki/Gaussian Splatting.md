---
type: concept
aliases:
- 3D Gaussian Splatting
summary: Gaussian splatting là một kỹ thuật dựng hình thể tích (volume rendering)
  dùng để hiển thị trực tiếp dữ liệu thể tích mà không cần chuyển đổi sang các nguyên
  thủy bề mặt hoặc đường thẳng.
tags:
- type/concept
- auto-concept
sources:
- 2026-10-04_Gaussian_splatting_-_Wikipedia
updated: '2026-10-04'
status: draft
source_count: 1
---

# Gaussian Splatting

Gaussian splatting là một kỹ thuật dựng hình thể tích (volume rendering) dùng để hiển thị trực tiếp dữ liệu thể tích mà không cần chuyển đổi sang các nguyên thủy bề mặt hoặc đường thẳng. Đây là phương pháp cho phép biểu diễn và kết xuất các cảnh ba chiều chân thực từ một tập hợp thưa thớt các hình ảnh hai chiều.

## Lịch sử
Kỹ thuật này được Lee Westover giới thiệu lần đầu dưới tên gọi "splatting" vào đầu những năm 1990. Đến năm 2023, phương pháp này được hồi sinh và trở nên phổ biến khi một nhóm nghiên cứu từ Inria đề xuất 3D Gaussian splatting (3DGS), cung cấp khả năng kết xuất trường bức xạ (radiance field) theo thời gian thực.

## Đặc điểm cốt lõi
3DGS sử dụng các Gaussian 3D để biểu diễn cảnh, tích hợp các điểm thưa thớt từ quá trình hiệu chỉnh camera. Phương pháp này áp dụng biểu diễn bất đẳng hướng (anisotropic), tối ưu hóa xen kẽ và kiểm soát mật độ của các Gaussian. Để đạt hiệu suất cao trên GPU, kỹ thuật này sử dụng [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] kết xuất nhận biết khả năng hiển thị (visibility-aware) và bộ rasterizer dựa trên ô (tile-based). Ngoài ra, 3D temporal Gaussian splatting đã được phát triển để mở rộng khả năng xử lý các cảnh động.

## Ứng dụng
Công nghệ này đã được ứng dụng rộng rãi trong nhiều lĩnh vực như:
*   Kết xuất cảnh động và tạo nội dung 4D.
*   Mô phỏng cảm biến cho xe tự lái.
*   Tái tạo lưới (mesh) chính xác và nhanh chóng (SuGaR).
*   Định vị và lập bản đồ đồng thời (SLAM) với SplaTAM.
*   Tạo nội dung 3D từ văn bản (Text-to-3D).

## Hạn chế
Một số hạn chế hiện tại bao gồm:
*   Xuất hiện các hiện tượng tạo tác (artifacts) như các Gaussian bị kéo dài hoặc hiện tượng "popping" do các Gaussian lớn.
*   Tiêu thụ bộ nhớ cao hơn so với các giải pháp dựa trên Neural Radiance Field (NeRF).
*   Yêu cầu tinh chỉnh siêu tham số đối với các cảnh rất lớn.
*   Mức tiêu thụ bộ nhớ GPU đỉnh điểm trong quá trình huấn luyện có thể vượt quá 20 GB ở các bản mẫu chưa tối ưu hóa.