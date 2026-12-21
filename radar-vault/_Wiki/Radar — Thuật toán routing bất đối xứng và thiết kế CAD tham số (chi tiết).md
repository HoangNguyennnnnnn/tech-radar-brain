---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-17
---

# Thuật toán routing bất đối xứng và thiết kế CAD tham số — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thuật toán routing bất đối xứng và thiết kế CAD tham số]] · 2 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Hai nghiên cứu mới mang lại bước tiến lớn cho ứng dụng AI trong thiết kế kỹ thuật CAD và bài toán toán học tối ưu hóa [[Radar — Ứng dụng AI và tự động hóa trong công nghiệp, vận tải và tài chính|vận tải]]. Trong thiết kế [[Radar — AI cho thiết kế kỹ thuật — điện tử công suất, máy thuỷ lực, vật liệu in|CAD tham số]], các phương pháp cũ thường coi các con số kích thước như các chuỗi ký tự (text token) thông thường, dẫn đến sai lệch hình học khi thực thi lập trình CAD. Mô hình NumCAD khắc phục điều này bằng cách đưa hàm mất mát Numeric Structure-Aware Loss vào giám sát khoảng cách chữ số và vị trí số học, kết hợp với Numeric Blueprint thiết lập bố cục không gian thô. Nhờ khả năng tự thực thi chương trình CAD để kiểm tra hình học (self-distillation), [[Radar — Thuật toán routing bất đối xứng và thiết kế CAD tham số|NumCAD]] tạo ra các mô hình 3D chính xác vượt trội so với các công cụ hiện hành.

Trong toán tối ưu định tuyến (Routing Problem), nhiều bài toán thực tế mang tính bất đối xứng (chi phí di chuyển từ A đến B khác từ B đến A). Bộ giải phổ biến LKH trước đây phải biến đổi đồ thị $n$ nút thành $2n$ nút đối xứng làm tăng chi phí toán học. Thuật toán NLS giải quyết triệt để hạn chế này bằng cách vận hành trực tiếp trên đồ thị gốc $n$ nút có hướng. Nhờ kết hợp mô hình học máy được huấn luyện qua mục tiêu row-column cross-entropy để định hướng chọn cạnh, NLS đạt hiệu năng vượt trội trên các bài toán vận tải thực tế.

---

## Nguồn (2)
- [[2026-12-17_radar_Numbers_Matter_Rethinking_Nume|Numbers Matter: Rethinking Numerical Reasoning for CAD Generation]] · [link](https://arxiv.org/abs/2612.23178) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_NLS_Native_Local_Search_for_As|NLS: Native Local Search for Asymmetric Routing via Learned Guidance]] · [link](https://arxiv.org/abs/2612.23542) · 📅 Wed, 16 Dec 2026 00:00:00 -0500