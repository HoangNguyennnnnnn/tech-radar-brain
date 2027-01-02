# Radar — sức khoẻ (2027-01-02, 0 LLM)

| Bất biến | Trạng thái | Chi tiết |
|---|:--:|---|
| Phủ tin mới | ⚠️ | 9 tin còn chờ trong 14 ngày |
| Không gom lặp | ⚠️ | 2 tin mới (≤14 ngày) bị ≥3 trang trích |
| Không trùng chủ đề | ✅ | 0 cặp chung nguồn (Jaccard ≥ 0.5) |
| Nhãn ⚠️ có thật | ✅ | 0 trang ⚠️ thiếu mục Vấn đề |
| Chủ đề mới không trùng nghĩa | ⚠️ | 4 cặp chủ đề mới (≤14 ngày) trùng nghĩa chủ đề khác · 6 tên chủ đề có số thứ tự |

## Hàng đợi tổng hợp — tin nạp trong 14 ngày

| Nguồn | Tin | Đã tổng hợp | LLM bỏ qua | Còn chờ | Phủ |
|---|--:|--:|--:|--:|--:|
| arXiv | 1135 | 1121 | 14 | 0 | 100% |
| GitHub | 324 | 307 | 9 | 8 | 98% |
| Tin (HN/blog) | 766 | 753 | 12 | 1 | 100% |

- Quá hạn chưa tổng hợp (rơi khỏi cửa sổ trong 30 ngày qua): 32
- Trang tóm tắt đang hoạt động: 1607
- Tin CŨ bị trích ở ≥3 trang (di chứng lỗi chọn tin trước, giảm dần): 159
- Cặp chủ đề chung nguồn chờ gộp/phán (bỏ cặp đã phán KHÁC): 0
- Trang ⚠️ chưa có mục Vấn đề (chờ `radar rekind`): 0
- Tên chủ đề có số thứ tự: 6 · cặp chủ đề mới trùng nghĩa: 4
