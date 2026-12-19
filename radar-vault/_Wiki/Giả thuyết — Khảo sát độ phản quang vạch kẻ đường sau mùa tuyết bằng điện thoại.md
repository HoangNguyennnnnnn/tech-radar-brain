---
conjecture_id: cj-80d182
conjecture_pair: 'Hạt giống: Vùng nông thôn già hoá: thiếu kỹ sư bảo trì hạ tầng (cầu,
  đường, ống nước), tay…||Radar — AI kiểm tra hạ tầng và thiết bị — vạch kẻ đường,
  hỏng ổ lăn'
conjecture_status: đề-xuất
elo: 952.0
matches: 3
scores:
  evidence: 0.374
  feasibility: 0.2
  impact: 0.5
  momentum: 0.724
  novelty: 0.25
  testability: 0.75
source_count: 2
sources:
- 2026-12-03_radar_Deep_Learning-Based_Quantifica
- 2026-12-03_radar_Dual_Deconvolution_Filtering-a
status: draft
tags:
- type/conjecture
triage: 0.453
type: note
updated: '2026-12-18'
---

# Giả thuyết — Khảo sát độ phản quang vạch kẻ đường sau mùa tuyết bằng điện thoại

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine từ một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.45; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu đo hạt thuỷ tinh phản quang trên vạch kẻ đường từ ảnh điện thoại (thay máy đo độ phản quang chuyên dụng) để khảo sát đường của một đô thị nhỏ sau mùa tuyết, thì thứ tự ưu tiên sơn lại khớp với đo bằng máy (Spearman ≥0,8) với chi phí và thời gian thấp hơn nhiều.

## Vì sao có thể đúng
Nguồn trong vault đã đo hạt thuỷ tinh từ ảnh điện thoại cho cơ quan không có máy đo ban đêm. Ở vùng lạnh, lưỡi dọn tuyết và lốp mùa đông mài vạch kẻ nhanh — cần khảo sát hằng năm trong khi thiếu người và thiết bị.

## Ai quan tâm
Phòng xây dựng/đường bộ của đô thị nhỏ; nhà thầu bảo trì đường.

## Bài thử nhỏ nhất
Mượn 1 máy đo độ phản quang (hoặc hợp tác với nhà thầu), chọn 40 đoạn vạch kẻ mức mòn khác nhau, chụp điện thoại + đo máy, so thứ hạng. 1 ngày thực địa + 1 tuần phân tích.

## Bỏ nếu
Spearman dưới 0,6, hoặc lệch mạnh khi vạch còn ướt/bẩn sau tuyết tan → bỏ.

## Giả định
- Phương pháp gốc chuyển được sang loại sơn/hạt dùng ở Nhật
- Có máy đo tham chiếu để kiểm (cần hợp tác)

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: khảo sát vạch kẻ không cần máy đo và chuyên gia
- Cơ chế: ước lượng mật độ hạt thuỷ tinh từ ảnh cận cảnh
- Cách đo: tương quan thứ hạng với máy đo; thời gian khảo sát mỗi km

## Khả thi
- ❌ Có dữ liệu/benchmark công khai để thử ngay
- ❌ Có model/code mở để dùng lại
- ✅ Chạy được trên ≤1 GPU / máy cá nhân
- ❌ Bài thử nhỏ nhất làm xong trong ≤2 tuần
- ❌ Không cần quyền đặc biệt (hiện trường, dữ liệu mật, phần cứng đắt, giấy phép)

## Điểm
| Tiêu chí | Điểm 0–1 | Nguồn điểm |
|---|---|---|
| Khả thi (checklist) | 0.20 | code từ checklist |
| Kiểm chứng được | 0.75 | LLM, thang 1–5 |
| Tác động | 0.50 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.37 | code: số nguồn |
| Độ mới × phạm vi | 0.25 | LLM, trọng số thấp |
| Độ nóng | 0.72 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (seed): Hạt giống: Vùng nông thôn già hoá: thiếu kỹ sư bảo trì hạ tầng (cầu, đường, ống nước), tay…
  - Vùng nông thôn già hoá: thiếu kỹ sư bảo trì hạ tầng (cầu, đường, ống nước), tay nghề của người lớn tuổi sắp mất
- **Năng lực** (nghiên-cứu): [[Radar — AI kiểm tra hạ tầng và thiết bị — vạch kẻ đường, hỏng ổ lăn]]
  - Đo hạt thuỷ tinh phản quang trên [[Radar — AI kiểm tra hạ tầng và thiết bị — vạch kẻ đường, hỏng ổ lăn|vạch kẻ đường]] từ ảnh điện thoại, cho cơ quan không có máy đo độ phản quang ban đêm nguồn.
  - Chẩn đoán định lượng hỏng ổ lăn, theo dõi hư hại tiến triển và giải thích được nguồn.
- **Cầu nối**: hạ tầng