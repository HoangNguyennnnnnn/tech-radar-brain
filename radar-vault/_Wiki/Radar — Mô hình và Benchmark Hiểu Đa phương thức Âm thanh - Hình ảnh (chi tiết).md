---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2027-01-01
status: draft
source_count: 5
---

# Mô hình và Benchmark Hiểu Đa phương thức Âm thanh - Hình ảnh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình và Benchmark Hiểu Đa phương thức Âm thanh - Hình ảnh]] · 5 nguồn · 🗓 2027-01-01

## Tổng hợp đầy đủ

Sự tương tác giữa âm thanh và thị giác tiến tới khả năng xử lý song công hoàn toàn. Bộ dữ liệu VisualFD-27k chứa gần 600.000 cuộc đối thoại khớp thời gian thực tế với video, ghi lại chính xác các hiện tượng ngắt lời hay tự sửa lời nói dựa trên diễn biến thị giác. Mô hình NEO-Omni (phiên bản 2B và 9B) bỏ qua các encoder riêng biệt, sắp xếp trực tiếp các token âm thanh, hình ảnh và văn bản trên một dòng thời gian chung thông qua Native RoPE, đạt hiệu năng vượt trội so với các mô hình encoder-free khác.

Về phương pháp truy xuất và định vị video, thuật toán CIGO sử dụng Lợi ích Thông tin Đối chứng (Counterfactual Information Gain) để chấm điểm cho hành động truy xuất khung hình, giúp agent tránh việc gọi công cụ dư thừa gây tốn token context. Thuật toán EGO xử lý bài toán định vị sự kiện Any-Moment (VTG) bằng cách chia nhỏ truy vấn thành các sự kiện riêng lẻ. Đánh giá thực tế trên bộ benchmark OmniALE cho thấy mô hình mạnh nhất là Claude Opus 5.6 cũng chỉ đạt 62.34/100 điểm, với 70.5% lỗi bắt nguồn từ việc thiếu sản phẩm đầu ra hoặc không vượt qua được các cổng kiểm tra tự động.

---

## Nguồn (5)
- [[2027-01-01_radar_VisualFD-27k_Building_27k-Hour|VisualFD-27k: Building 27k-Hour Audio-Visual Full-Duplex Dialogue with Streaming Causal Vision-Speech Rollout]] · [link](https://arxiv.org/abs/2612.46430) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_Omni_Agents_Last_Exam|Omni Agents' Last Exam]] · [link](https://arxiv.org/abs/2612.48994) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_From_Pixels_to_Sounds_--_Towar|From Pixels to Sounds -- Towards Native Omni-Modal Understanding]] · [link](https://arxiv.org/abs/2612.46057) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_Zero-_and_Multi-Event_Temporal|Zero- and Multi-Event Temporal Grounding with Multimodal Large Language Model]] · [link](https://arxiv.org/abs/2612.48006) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
- [[2027-01-01_radar_Teaching_Video_Agents_When_and|Teaching Video Agents When and Where to Look with Counterfactual Information Gain]] · [link](https://arxiv.org/abs/2612.48290) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
