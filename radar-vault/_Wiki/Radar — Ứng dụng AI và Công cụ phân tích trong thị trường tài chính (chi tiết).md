---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-18
---

# Ứng dụng AI và Công cụ phân tích trong thị trường tài chính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI và Công cụ phân tích trong thị trường tài chính]] · 2 nguồn · 🗓 2026-09-18

## Tổng hợp đầy đủ

Việc ứng dụng AI và tối ưu hóa hiệu năng tính toán trong phân tích tài chính, đặc biệt là giao dịch định lượng ([[Radar — Ứng dụng AI và Công cụ phân tích trong thị trường tài chính|Quant]]), đang chứng kiến sự kết hợp giữa Rust và các mô hình đa tác nhân (Multi-Agent):
- **CZSC (缠中说禅技术分析工具)**: Từ phiên bản 1.0.X, công cụ phân tích kỹ thuật theo lý thuyết "Thiền luận" (Chan Theory) này đã chuyển dịch toàn bộ thuật toán nhận diện cốt lõi (phân kỳ, bút, trung khu...) sang ngôn ngữ Rust để tối ưu tốc độ. Rust kết nối trực tiếp với Python thông qua PyO3 (`czsc._native`), cung cấp hơn 220 hàm tín hiệu và tích hợp các nguồn dữ liệu tài chính phổ biến.
- **TradingAgents-Astock**: Được phát triển dựa trên khung nghiên cứu TradingAgents (65K Stars), bản fork này được thiết kế lại hoàn toàn để thích ứng với thị trường chứng khoán Trung Quốc (A-share). Thay vì sử dụng dữ liệu Mỹ, hệ thống kết nối trực tiếp với các nguồn dữ liệu miễn phí như mootdx, Đông Phương财富, Sina, Đồng Hoa Thuận. Số lượng nhà phân tích AI được nâng từ 4 lên 7 (bổ sung chuyên gia chính sách, theo dõi dòng tiền cá mập/hot money, giám sát mở khóa cổ phiếu). Hệ thống cũng áp dụng nghiêm ngặt các quy tắc giao dịch của thị trường Trung Quốc như khớp lệnh T+1, biên độ trần/sàn, lô tối thiểu và ST.

---

## Nguồn (2)
- [[2026-09-15_radar_wadituczsc|waditu/czsc]] · [link](https://github.com/waditu/czsc)
- [[2026-09-15_radar_simonlin1212TradingAgents-asto|simonlin1212/TradingAgents-astock]] · [link](https://github.com/simonlin1212/TradingAgents-astock)