---
type: moc
tags:
- type/moc
- type/conjecture-board
sources: []
updated: '2026-12-18'
status: draft
source_count: 0
---

# Bảng giả thuyết

> Giả thuyết ý tưởng tự sinh từ vault (vấn đề × năng lực chưa nối, hoặc dịch kết quả từ lĩnh vực
> khác). Xếp theo Elo đấu cặp, chưa đấu thì theo điểm sàng lọc. Đổi `conjecture_status` trong
> frontmatter từng trang (hoặc `sb radar conjecture --mark <trang> --status …`):
> đề-xuất → đang-thử → xác-nhận / bác-bỏ.

| # | Giả thuyết | Trạng thái | Sàng lọc | Elo | Số trận | Khả năng qua | Thời gian thử |
|---|---|---|---|---|---|---|---|
| 1 | [[Giả thuyết — Trộn danh sách ngắn theo độ đồng thuận để thoát bẫy đồng thuận]] | đề-xuất | 0.83 | 1030 | 4 | 48% | 1 ngày |
| 2 | [[Giả thuyết — Bộ kịch bản lỗi âm thầm bắt agent báo xong khi việc chưa xong]] | đề-xuất | 0.76 | 1018 | 1 | 41% | 2 tuần |
| 3 | [[Giả thuyết — Tinh chỉnh agent bằng chiến lược tiến hoá để bớt lách rào]] | đề-xuất | 0.68 | 1017 | 1 | 33% | 3 tuần |
| 4 | [[Giả thuyết — Dự báo xác suất gấu xuất hiện theo ô lưới cho tuần tới]] | đề-xuất | 0.73 | 1016 | 3 | 38% | 2 tuần |
| 5 | [[Giả thuyết — Agent dẫn đường bằng ontology cho doanh nghiệp nhỏ tự hỏi dữ liệu]] | đề-xuất | 0.69 | 1016 | 3 | 34% | 2 tuần |
| 6 | [[Giả thuyết — Chưng cất on-policy chữa vòng lặp vô hạn của mô hình lập luận bị prune]] | đề-xuất | 0.77 | 999 | 4 | 42% | 1 tuần |
| 7 | [[Giả thuyết — Cư dân mô phỏng bằng LLM thử trước phương án cắt giảm xe buýt]] | đề-xuất | 0.66 | 984 | 3 | 31% | 1 tuần |
| 8 | [[Giả thuyết — Thích nghi không cần dữ liệu gốc cho nhận diện người và xe trong tuyết thật]] | đề-xuất | 0.61 | 984 | 3 | 27% | 4 tuần |
| 9 | [[Giả thuyết — Ensemble nhỏ làm cảm biến bất ổn cho thống kê bão tuyết Hokkaido]] | đề-xuất | 0.60 | 984 | 3 | 26% | 4 tuần |
| 10 | [[Giả thuyết — Khảo sát độ phản quang vạch kẻ đường sau mùa tuyết bằng điện thoại]] | đề-xuất | 0.45 | 952 | 3 | 16% | 1.2 tuần |

## Nên thử tiếp (ngân sách 4 tuần)

> Chọn kiểu ACORN: bộ ý làm khả năng **mỗi vấn đề có ít nhất một ý thành công, có giá trị** cao nhất trên mỗi tuần công sức (tác động nặng ký: ý đem lại nhiều giá trị được ưu tiên); ý cùng vấn đề với ý đã chọn bị giảm điểm.
> 'Khả năng qua' là ước lượng: hiệu chỉnh từ 0 kết quả thật (0 xác-nhận) trên prior 30% — đổi trạng thái sang xác-nhận / bác-bỏ sau mỗi bài thử để nó tự chỉnh.

| Thứ tự | Giả thuyết | Khả năng qua | Thời gian thử | Lợi ích biên |
|---|---|---|---|---|
| 1 | [[Giả thuyết — Trộn danh sách ngắn theo độ đồng thuận để thoát bẫy đồng thuận]] | 48% | 1 ngày | 0.39 |
| 2 | [[Giả thuyết — Chưng cất on-policy chữa vòng lặp vô hạn của mô hình lập luận bị prune]] | 42% | 1 tuần | 0.26 |
| 3 | [[Giả thuyết — Bộ kịch bản lỗi âm thầm bắt agent báo xong khi việc chưa xong]] | 41% | 2 tuần | 0.33 |

Suất ngẫu nhiên (chống bỏ sót): [[Giả thuyết — Khảo sát độ phản quang vạch kẻ đường sau mùa tuyết bằng điện thoại]] — 16%, 1.2 tuần

Khả năng có ít nhất 1 ý qua: **82%** · dùng 3.2/4 tuần.

