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

# Mô hình Ngôn ngữ Foundation và Dự án AI Quốc gia — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Ngôn ngữ Foundation và Dự án AI Quốc gia]] · 2 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Dự án phát triển AI trọng điểm [[Radar — Mô hình Ngôn ngữ Foundation và Dự án AI Quốc gia|FRONTia]] của Nhật Bản vừa đạt bước tiến mới khi công ty [[Radar — Mô hình Ngôn ngữ Foundation và Dự án AI Quốc gia|Noetra]] mở đăng ký thử nghiệm hai mô hình ngôn ngữ thuần văn bản (text-only foundation models). Quyền truy cập hiện được giới hạn cho các tổ chức, viện nghiên cứu phi thương mại trong nước. Dù mục tiêu dài hạn của FRONTia đến năm tài chính 2030 là xây dựng AI vật lý đa phương thức (Physical AI), đợt phát hành này tập trung vào khả năng xử lý tiếng Nhật và tri thức văn hóa địa phương. 

Cùng thời điểm, kiến trúc Sphota-240M ra đời nhằm giải quyết hạn chế của mô hình ngôn ngữ tự hồi quy truyền thống. Thay vì coi ý nghĩa là sản phẩm phụ của chuỗi token, Sphota-240M duy trì trạng thái tính toán biểu diễn ý nghĩa (meaning state) một cách trực tiếp. Được huấn luyện trên khoảng 2T token và mở rộng ngữ cảnh lên 48K token, Sphota-240M đạt hiệu năng vượt trội so với tất cả mô hình dưới 1 tỷ tham số được đánh giá, dẫn đầu ở 4 phép đo IFEval (79.1 prompt-level strict). Đáng chú ý, mô hình đòi hỏi ít dung lượng bộ nhớ đỉnh và lượng phép tính số học thấp nhất ở độ dài ngữ cảnh 32K, đồng thời đạt mức Elo ~3,017 trong cờ vua và 91.03% độ chính xác hành vi trên PokerBench khi tinh chỉnh hẹp.

---

## Nguồn (2)
- [[2026-12-21_radar_Noetra_opens_applications_for_|Noetra opens applications for FRONTia language models]] · [link](https://digestai.news/story/noetra-opens-applications-for-frontia-language-models?utm_source=rss) · 📅 Fri, 18 Dec 2026 17:56:03 GMT
- [[2026-12-16_radar_Sphota-240M_Technical_Report_M|Sphota-240M Technical Report: Meaning-First Language Modelling at Sub-Billion Scale]] · [link](https://arxiv.org/abs/2612.19228) · 📅 Tue, 15 Dec 2026 00:00:00 -0500