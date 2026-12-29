---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Phân biệt tuyến công khai và tuyến riêng tư trong hoạch định ẩn của mô hình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phân biệt tuyến công khai và tuyến riêng tư trong hoạch định ẩn của mô hình]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Khi can thiệp vào trạng thái ẩn của LLM, sự thay đổi ở đầu ra tiếp theo có thể do mô hình thực sự "lập kế hoạch nội tại" hoặc chỉ đơn giản do mô hình đọc lại token trung gian vừa được tạo ra trên văn bản. Bài báo (arXiv:2612.17960v1) xây dựng phương pháp để tách biệt hai con đường này: Tuyến công khai (Public route) và Tuyến riêng tư (Private route).

Thử nghiệm trên các họ mô hình Qwen3 (4B-32B) và Gemma 3 (270M-27B) cho thấy trong tác vụ hoàn thành danh nghiệp, tác động lập kế hoạch truyền phần lớn qua tuyến công khai: việc thay đổi mạo từ ($a/an$) chiếm tới 82-94% hiệu ứng lên danh từ phía sau. Tuy nhiên, tuyến riêng tư vẫn tồn tại độc lập: các kỹ thuật vá trạng thái ẩn (targeted patching) vẫn có thể thay đổi danh từ được chọn ngay cả khi mạo từ đã bị cố định. Đáng chú ý, các mô hình quy mô lớn thể hiện năng lực xử lý riêng tư (private capacity) cao hơn hẳn các mô hình nhỏ.

---

## Nguồn (1)
- [[2026-12-15_radar_Distinguishing_Public_and_Priv|Distinguishing Public and Private Routes in Latent Planning]] · [link](https://arxiv.org/abs/2612.17960) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
