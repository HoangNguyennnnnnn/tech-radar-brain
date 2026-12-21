---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-12-20'
---

# Tiền huấn luyện Mô hình Vision-Language-Action Từ Video Internet — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiền huấn luyện Mô hình Vision-Language-Action Từ Video Internet]] · 3 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Lĩnh vực nghiên cứu robot Vision-Language-Action (VLA) đang chứng kiến xu hướng chuyển dịch mạnh mẽ hướng tới việc tận dụng dữ liệu video Internet khổng lồ và tối ưu hóa hiệu năng suy luận thực tế:
- **Khai thác dữ liệu video đại chúng ([[Radar — Tiền huấn luyện Mô hình Vision-Language-Action Từ Video Internet|Web-VLA]]):** Để vượt qua rào cản chi phí thu thập dữ liệu robot thực, Web-VLA xây dựng đường ống tự động trích xuất quỹ đạo tay 3D từ các video người thao tác góc nhìn thứ ba trên mạng. Kết hợp quy trình huấn luyện 3 giai đoạn (tiền huấn luyện video -> trung huấn luyện dữ liệu lai -> tự cải tiến trên robot), Web-VLA giúp robot học được sự đa dạng của các kỹ năng thao tác trong đời sống.
- **Tăng độ bền góc nhìn (SHARP):** Thay vì sử dụng các mô hình tái tạo 3D đắt đỏ, SHARP chỉ áp dụng phép biến đổi đồng dạng ảnh phẳng 2D ngẫu nhiên lên góc nhìn camera bên ngoài khi tinh chỉnh policy. Kỹ thuật đơn giản này giúp robot nâng tỷ lệ thành công thêm 11.8–16.4 điểm phần trăm khi camera bị di chuyển sang các vị trí lạ.
- **Nén token hình ảnh thời gian thực (KGOT-VLA):** Nhắm vào điểm nghẽn độ trễ khi xử lý chuỗi hình ảnh dài, KGOT-VLA áp dụng vận tải tối ưu theo hạt nhân (kernel-guided optimal transport) để gom các token hình ảnh dư thừa lại dựa trên query hành động. Khi thử nghiệm trên robot thật với mức nén 75% token, mô hình vẫn hoàn thành 28/30 tác vụ gắp chai và 25/30 tác vụ nạp thùng, bảo toàn hiệu suất so với khi không nén.

---

## Nguồn (3)
- [[2026-12-18_radar_Web-VLA_Pretraining_Generalist|Web-VLA: Pretraining Generalist Vision-Language-Action Models on In-the-Wild Internet Videos]] · [link](https://arxiv.org/abs/2612.25745) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Rethinking_High-Fidelity_View_|Rethinking High-Fidelity View Synthesis: Simple Homography Augmentation for Viewpoint-Robust VLAs]] · [link](https://arxiv.org/abs/2612.25825) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Kernel-Guided_Optimal_Transpor|Kernel-Guided Optimal Transport for Visual Token Compression in Vision-Language-Action Policies]] · [link](https://arxiv.org/abs/2612.26459) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot]]