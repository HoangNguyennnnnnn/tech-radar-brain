# Radar — sức khoẻ (2026-12-13, 0 LLM)

| Bất biến | Trạng thái | Chi tiết |
|---|:--:|---|
| Phủ tin mới | ⚠️ | 50 tin còn chờ trong 14 ngày |
| Không gom lặp | ⚠️ | 3 tin mới (≤14 ngày) bị ≥3 trang trích |
| Không trùng chủ đề | ✅ | 0 cặp chung nguồn (Jaccard ≥ 0.5) |
| Nhãn ⚠️ có thật | ✅ | 0 trang ⚠️ thiếu mục Vấn đề |
| Chủ đề mới không trùng nghĩa | ⚠️ | 3 cặp chủ đề mới (≤14 ngày) trùng nghĩa chủ đề khác · 6 tên chủ đề có số thứ tự |

## Hàng đợi tổng hợp — tin nạp trong 14 ngày

| Nguồn | Tin | Đã tổng hợp | LLM bỏ qua | Còn chờ | Phủ |
|---|--:|--:|--:|--:|--:|
| arXiv | 952 | 920 | 0 | 32 | 97% |
| GitHub | 94 | 90 | 1 | 3 | 97% |
| Tin (HN/blog) | 500 | 479 | 6 | 15 | 97% |

- Quá hạn chưa tổng hợp (rơi khỏi cửa sổ trong 30 ngày qua): 344
- Trang tóm tắt đang hoạt động: 674
- Tin CŨ bị trích ở ≥3 trang (di chứng lỗi chọn tin trước, giảm dần): 242
- Cặp chủ đề chung nguồn chờ gộp/phán (bỏ cặp đã phán KHÁC): 0
- Trang ⚠️ chưa có mục Vấn đề (chờ `radar rekind`): 0
- Tên chủ đề có số thứ tự: 6 · cặp chủ đề mới trùng nghĩa: 3
