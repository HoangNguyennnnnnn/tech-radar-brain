---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-15
---

# Mô hình SIS-NODE Dự báo Dòng Giao thông Theo Thời gian và Không gian — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình SIS-NODE Dự báo Dòng Giao thông Theo Thời gian và Không gian]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Bài báo giới thiệu [[Radar — Mô hình SIS-NODE Dự báo Dòng Giao thông Theo Thời gian và Không gian|SIS-NODE]], một khung kết hợp giữa mạng thần kinh đồ thị phương trình vi phân thường ([[Radar — Mô hình SIS-NODE Dự báo Dòng Giao thông Theo Thời gian và Không gian|Graph Neural ODE]]) và định luật vật lý nhằm mô hình hóa sự lan truyền tắc nghẽn [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]] trên mạng lưới đường bộ. Nghiên cứu đã biến đổi mô hình lây nhiễm dịch tễ SIS (Susceptible-Infected-Susceptible) thành hệ [[Radar — Mô hình SIS-NODE Dự báo Dòng Giao thông Theo Thời gian và Không gian|SISneT]] dành riêng cho [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]]. [[Radar — Mô hình SIS-NODE Dự báo Dòng Giao thông Theo Thời gian và Không gian|SIS-NODE]] sử dụng các hàm tổn thất được dẫn dắt bởi định luật bảo toàn dòng chảy cấp liên kết để hướng dẫn quá trình học sâu. Thử nghiệm trên [[Radar — Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực|dữ liệu quỹ đạo]] xe thực tế từ đường cao tốc Mỹ (NGSIM US-101) và mạng lưới đường phố Athens (pNEUMA) cho thấy [[Radar — Mô hình SIS-NODE Dự báo Dòng Giao thông Theo Thời gian và Không gian|SIS-NODE]] vượt trội hơn hẳn các mô hình dự báo giao thông thuần vật lý hoặc các baseline Neural ODE khác trong cả tác vụ ngắn hạn và dài hạn.

---

## Nguồn (1)
- [[2026-12-15_radar_SIS-NODE_A_Physics-Informed_Gr|SIS-NODE: A Physics-Informed Graph Neural ODE for Spatiotemporal Traffic Propagation]] · [link](https://arxiv.org/abs/2612.17647) · 📅 Mon, 14 Dec 2026 00:00:00 -0500