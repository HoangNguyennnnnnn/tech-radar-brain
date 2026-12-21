---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-21
---

# Phần cứng và Chip Chuyên dụng cho AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phần cứng và Chip Chuyên dụng cho AI]] · 2 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Trong mảng [[Radar — Thị trường Bán dẫn, Hạ tầng Phần cứng & Tản nhiệt AI|hạ tầng phần cứng]] AI, Meta vừa quyết định hợp tác với LG Electronics thay vì Broadcom để đồng phát triển dòng chip tích hợp chuyên dụng (ASIC) phục vụ chuyển mã video cho Instagram. Chip mới chịu trách nhiệm mã hóa và giải mã hàng tỷ lượt xem video HD trên Instagram Reels mỗi ngày, giúp giảm tải cho các bộ xử lý tổng quát, từ đó hạ chi phí vận hành và tiêu thụ điện năng tại các trung tâm dữ liệu. Đây là dự án chip trung tâm dữ liệu đầu tiên của LG cho một tập đoàn công nghệ lớn, với thời hạn hoàn thành dự kiến vào nửa sau năm 2027.

Ở hướng tiếp cận phần cứng tiết kiệm năng lượng, các nhà nghiên cứu tại UC Santa Cruz ra mắt kỹ thuật suy luận MatMul-free LM. Bằng cách giới hạn trọng số mô hình ở 3 giá trị (-1, 0, +1) và thay thế cơ chế self-attention bằng đơn vị lặp MLGRU, phương pháp này loại bỏ hoàn toàn các phép nhân ma trận đắt đỏ. Thử nghiệm trên các quy mô 370M, 1.3B và 2.7B tham số cho thấy mô hình tiêu thụ ít hơn 96% năng lượng trên GPU và hoạt động trực tiếp trên chip neuromorphic Intel Loihi 2. Mô hình đạt hiệu năng ấn tượng trên ARC-Challenge và OpenBookQA, mở ra khả năng [[LLM Serving|triển khai LLM]] cục bộ trên thiết bị đeo, điện thoại thông minh và edge node.

---

## Nguồn (2)
- [[2026-12-21_radar_University_of_California_Santa|University of California, Santa Cruz develops matrix‑multiplication‑free LLM that cuts inference energy 96%]] · [link](https://digestai.news/story/university-of-california-santa-cruz-develops-matrixmultiplicationfree?utm_source=rss) · 📅 Sun, 20 Dec 2026 15:10:00 GMT
- [[2026-12-21_radar_Meta_picks_LG_over_Broadcom_fo|Meta picks LG over Broadcom for Instagram video chip]] · [link](https://www.aiaffairs.com/corporate/meta-lg-instagram-video-chip-broadcom/) · 📅 Sun, 20 Dec 2026 14:05:56 +0000