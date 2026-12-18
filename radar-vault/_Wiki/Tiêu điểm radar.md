---
type: moc
tags:
- type/moc
- type/focus
sources: []
updated: '2026-12-18'
status: draft
source_count: 0
---

# Tiêu điểm radar

> [!note] Chọn theo MỤC TIÊU bạn viết (Bảng giả thuyết, _meta/problem-seeds.md, _meta/focus-targets.md), kiểu ACORN
> Điểm liên tục cho mọi tin → chọn tin làm tăng nhiều nhất khả năng gặp tin đổi quyết định, lợi ích giảm dần trong cùng mục tiêu (không chọn trùng chuyện).
> Ngày 2026-12-18 · cửa sổ 1 ngày · 244 tin · hiệu chỉnh từ 13 nhãn của bạn.

## Đọc trước
1. [Ground Agents in Business Context with NVIDIA Auto-Ontology](https://developer.nvidia.com/blog/ground-agents-in-business-context-with-nvidia-auto-ontology/) — mục tiêu: Theo dõi: Agent dùng ontology / tri thức có cấu trúc để phân tích dữ liệu doanh nghiệp… · liên quan 0.98 · cầu nối: ontology
2. [IT advises on real business problems with AI](https://digestai.news/story/it-advises-on-real-business-problems-with-ai?utm_source=rss) — mục tiêu: Theo dõi: AI có tính ứng dụng business cao: định giá, dự báo nhu cầu, phân tích dữ liệu… · liên quan 1.00 · cầu nối: business
3. [ExtremeOceanBench: Benchmarking Global Ocean Forecasting Models Under Extreme Events](https://arxiv.org/abs/2612.26048) — mục tiêu: Hạt giống: Thiên tai và thời tiết cực đoan (tuyết lớn, bão, động đất, lũ) cần phát hiện… · liên quan 0.24
- Chỉ 3 tin vượt ngưỡng — phần còn lại không đổi thêm gì.

## Ngoài mục tiêu (ngẫu nhiên, chống buồng vang)
- [When Agreement Breaks: How LLMs Handle Competing Nouns in Center Embedding](https://arxiv.org/abs/2612.25450)

## Mục tiêu hôm nay

| Mục tiêu | Loại | P(có tin đổi quyết định) | Tin gần nhất |
|---|---|---|---|
| Theo dõi: AI có tính ứng dụng business cao: định giá, dự báo nhu cầu, phân tích dữ liệu… | watch | 1.00 | [IT advises on real business problems with AI](https://digestai.news/story/it-advises-on-real-business-problems-with-ai?utm_source=rss) |
| Theo dõi: Agent dùng ontology / tri thức có cấu trúc để phân tích dữ liệu doanh nghiệp… | watch | 1.00 | [Ground Agents in Business Context with NVIDIA Auto-Ontology](https://developer.nvidia.com/blog/ground-agents-in-business-context-with-nvidia-auto-ontology/) |
| [[Giả thuyết — Agent dẫn đường bằng ontology cho doanh nghiệp nhỏ tự hỏi dữ liệu]] | hypothesis | 0.40 | [Ground Agents in Business Context with NVIDIA Auto-Ontology](https://developer.nvidia.com/blog/ground-agents-in-business-context-with-nvidia-auto-ontology/) |
| Hạt giống: Thiên tai và thời tiết cực đoan (tuyết lớn, bão, động đất, lũ) cần phát hiện… | seed | 0.26 | [ExtremeOceanBench: Benchmarking Global Ocean Forecasting Models Under Extreme Events](https://arxiv.org/abs/2612.26048) |
| Hạt giống: Gấu và thú hoang xuống khu dân cư, nông trại ở Hokkaido, cần phát hiện sớm và… | seed | 0.21 | — |
| Hạt giống: Dân số giảm: thị trấn nhỏ khó duy trì giao thông công cộng, y tế và cửa hàng | seed | 0.20 | — |
| Hạt giống: Vùng nông thôn già hoá: thiếu kỹ sư bảo trì hạ tầng (cầu, đường, ống nước), tay… | seed | 0.18 | — |
| Hạt giống: Doanh nghiệp vừa và nhỏ ở Nhật thiếu kỹ sư IT, hệ thống cũ khó bảo trì và khó… | seed | 0.13 | — |
| Theo dõi: AI vật lý và robot học: mô hình thế giới, VLA, robot thao tác ngoài đời thật | watch | 0.12 | — |
| Theo dõi: Thiết kế hệ thống AI: kiến trúc RAG, agent, lập lịch và phục vụ suy luận | watch | 0.10 | — |
| Hạt giống: Nhật Bản thiếu lao động ở nhà máy, kho bãi, xây dựng và nông nghiệp, khó tuyển… | seed | 0.09 | — |
| [[Giả thuyết — Chưng cất on-policy chữa vòng lặp vô hạn của mô hình lập luận bị prune]] | hypothesis | 0.06 | — |
| [[Giả thuyết — Dự báo xác suất gấu xuất hiện theo ô lưới cho tuần tới]] | hypothesis | 0.06 | — |
| Hạt giống: Hokkaido: dọn tuyết đường phố và mái nhà mùa đông thiếu người làm, người lái xe… | seed | 0.04 | — |
| [[Giả thuyết — Trộn danh sách ngắn theo độ đồng thuận để thoát bẫy đồng thuận]] | hypothesis | 0.04 | — |
| [[Giả thuyết — Cư dân mô phỏng bằng LLM thử trước phương án cắt giảm xe buýt]] | hypothesis | 0.03 | — |
| [[Giả thuyết — Ensemble nhỏ làm cảm biến bất ổn cho thống kê bão tuyết Hokkaido]] | hypothesis | 0.03 | — |
| [[Giả thuyết — Thích nghi không cần dữ liệu gốc cho nhận diện người và xe trong tuyết thật]] | hypothesis | 0.03 | — |
| [[Giả thuyết — Khảo sát độ phản quang vạch kẻ đường sau mùa tuyết bằng điện thoại]] | hypothesis | 0.03 | — |

## Phản hồi (để lần sau chọn đúng hơn)
- `sb radar focus --mark <note> --useful` hoặc `--not-useful`; hoặc nói với agent 'tin này hữu ích / không' (MCP `radar_focus_feedback`).
- Tin bạn tự capture vào vault cũng được tính là 'hữu ích'.
