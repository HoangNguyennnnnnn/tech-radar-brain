---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Tiền huấn luyện Mô hình Ngôn ngữ Thuần Boole BoolGPT — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiền huấn luyện Mô hình Ngôn ngữ Thuần Boole BoolGPT]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Các mô hình ngôn ngữ hiện nay phụ thuộc hoàn toàn vào các ma trận trọng số số thực và tính toán độ dốc bằng số chấm động (floating-point). **[[Radar — Tiền huấn luyện Mô hình Ngôn ngữ Thuần Boole BoolGPT|BoolGPT]]** mở ra hướng đi mới bằng cách tiền huấn luyện mô hình ngôn ngữ trực tiếp trên các mạch logic Boole rời rạc mà không lưu giữ bất kỳ bản sao tham số số thực nào trong phần thân Transformer. 
Trong quá trình huấn luyện từ đầu trên tập FineWeb (đạt 20M token và 155M cổng), một lượt lan truyền ngược sẽ ước tính độ dốc để cập nhật bảng chân lý và tự động nối lại dây kết nối giữa các cổng LUT-4. BoolGPT thể hiện khả năng mở rộng (scaling law) nhất quán theo cả dung lượng dữ liệu và kích thước mạch logic. Việc loại bỏ các phép nhân số thực giúp BoolGPT nén cực đại dung lượng bộ nhớ phần cứng, đặt nền móng cho việc đưa LLM trực tiếp lên các chip phần cứng Boole chuyên dụng.

---

## Nguồn (1)
- [[2026-12-18_radar_Towards_Pretraining_and_Scalin|Towards Pretraining and Scaling Pure Boolean Language Models]] · [link](https://arxiv.org/abs/2612.25444) · 📅 Thu, 17 Dec 2026 00:00:00 -0500