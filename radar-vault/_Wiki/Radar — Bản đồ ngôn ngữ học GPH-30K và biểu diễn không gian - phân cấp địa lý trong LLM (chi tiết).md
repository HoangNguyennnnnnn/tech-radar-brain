---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Bản đồ ngôn ngữ học GPH-30K và biểu diễn không gian - phân cấp địa lý trong LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bản đồ ngôn ngữ học GPH-30K và biểu diễn không gian - phân cấp địa lý trong LLM]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Các mô hình ngôn ngữ không chỉ ghi nhớ vị trí địa lý theo tọa độ mà còn theo cấu trúc phân cấp hành chính (thành phố thuộc tỉnh/bang, quốc gia, châu lục). Nghiên cứu (arXiv:2612.31962v1) đã đóng góp bộ dữ liệu GPH-30K chứa 30.000 địa điểm được gán nhãn chính xác cả về tọa độ địa lý lẫn cây phân cấp hành chính nhằm thăm dò (probing) không gian biểu diễn ẩn của LLM.

Kết quả thăm dò trên họ mô hình Llama và Qwen cho thấy: từ cùng một luồng dữ liệu dư (residual stream), các đầu thăm dò có thể khôi phục song song cả tọa độ thực lẫn cấp hành chính. Cấu trúc phân cấp địa lý không được lưu trữ phẳng: quan hệ quốc gia-vùng phát lộ ở các tầng sớm, trong khi quan hệ tỉnh-quốc gia đạt đỉnh muộn hơn. Điểm thú vị là kiến trúc hình học lớp cuối có sự phân hóa theo dòng họ mô hình: Qwen-2.5 nghiêng mạnh về biểu diễn khoảng cách vật lý (metric spatial), còn Llama và Qwen3 lại ưu tiên biểu diễn phân cấp hành chính (platial hierarchy).

---

## Nguồn (1)
- [[2026-12-23_radar_Linguistic_Cartography_Metric_|Linguistic Cartography: Metric Spatial and Hierarchical Platial Representations in Language Models]] · [link](https://arxiv.org/abs/2612.31962) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
