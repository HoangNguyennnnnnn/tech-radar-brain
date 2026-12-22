---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-20
---

# Mô hình đa phương thức nguồn mở Muse Glimmer 1.5 của Meta — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình đa phương thức nguồn mở Muse Glimmer 1.5 của Meta]] · 2 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

Meta chính thức phát hành [[Radar — Mô hình đa phương thức nguồn mở Muse Glimmer 1.5 của Meta|Muse Glimmer 1.5]], [[Radar — Mô hình đa phương thức GPT-6.3 Astra từ OpenAI|mô hình đa phương thức]] mật độ cao 30 tỷ tham số (30B) hỗ trợ chạy hoàn toàn cục bộ trên thiết bị cá nhân. Phiên bản này giữ nguyên kiến trúc của Glimmer 1.0 nhưng tập trung cải thiện vượt bậc về khả năng xử lý tác vụ agent, lập trình và đọc hiểu tài liệu/màn hình.

Về mặt phần cứng, phiên bản lượng hóa 4-bit của mô hình yêu cầu tối thiểu card đồ họa Nvidia RTX 4090, AMD RX 7900 XTX hoặc máy Mac dùng chip Apple M4/M5 trang bị 32GB RAM. Mô hình hỗ trợ tích hợp trực tiếp với các framework phổ biến như `llama.cpp`, `vLLM` và công cụ `muse-inference` của Meta. 

Theo Artificial Analysis, trên bảng xếp hạng Intelligence Index v5.1, Glimmer 1.5 đạt 31 điểm, vượt qua Mistral Large 4 và các mô hình nguồn mở dưới 50B tham số khác. Mặc dù vẫn có hạn chế ở mảng tri thức thực tế, mô hình đã giảm đáng kể tỷ lệ ảo giác nhờ cơ chế từ chối trả lời với những câu hỏi có độ khó cao. Mô hình cũng duy trì trạng thái làm việc liên tục (persistent state), tự quản lý bộ nhớ để vận hành các tác vụ agent kéo dài nhiều giờ.

---

## Nguồn (2)
- [[2026-12-20_radar_Muse_Glimmer_15|Muse Glimmer 1.5]] · [link](https://dev.meta.ai/models/muse-glimmer) · 📅 Fri, 18 Dec 2026 21:24:54 +0000
- [[2026-12-20_radar_Metas_Muse_Glimmer_15_runs_loc|Meta's Muse Glimmer 1.5 runs locally on a single graphics card with 24GB of memory]] · [link](https://digestai.news/story/muse-glimmer-30b-muse-glimmer-1-5?utm_source=rss) · 📅 Fri, 18 Dec 2026 21:24:54 GMT