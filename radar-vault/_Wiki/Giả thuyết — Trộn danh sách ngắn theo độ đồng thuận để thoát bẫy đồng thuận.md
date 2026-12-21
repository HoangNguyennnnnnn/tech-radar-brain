---
conjecture_id: cj-47ce08
conjecture_pair: Radar — -Bẫy đồng thuận- trong hệ thống ra quyết định kết hợp Con
  người - AI||Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt
conjecture_status: đề-xuất
elo: 1029.8
matches: 4
scores:
  evidence: 0.663
  feasibility: 1.0
  impact: 0.75
  momentum: 0.724
  novelty: 0.625
  testability: 1.0
source_count: 9
sources:
- 2026-11-21_radar_The_ROI_of_Small_Examples_Opti
- 2026-11-21_radar_Thinking_Fast_Anywhere_One_Sys
- 2026-11-27_radar_No_Fixed_Configuration_Is_Best
- 2026-11-27_radar_Partial_Routing_Trace-Tuned_De
- 2026-11-28_radar_Not_Every_Input_Needs_Everythi
- 2026-12-01_radar_DoorDash_reduced_LLM_search_co
- 2026-12-03_radar_DualBO_Diversity-Aware_Candida
- 2026-12-15_radar_The_Agreement_Trap_in_Human-AI
- 2026-12-17_radar_The_Agreement_Trap_in_Human-AI
status: draft
tags:
- type/conjecture
triage: 0.834
type: note
updated: '2026-12-18'
---

# Giả thuyết — Trộn danh sách ngắn theo độ đồng thuận để thoát bẫy đồng thuận

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine từ một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.83; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu danh sách ngắn được trộn theo kiểu cascade định tuyến — k% lấy theo điểm của AI sàng lọc, phần còn lại bốc ngẫu nhiên, với k chọn từ độ đồng thuận giữa hai vòng ước lượng trên dữ liệu cũ — thì chất lượng trung bình của người được chọn không thấp hơn bốc ngẫu nhiên ở mọi kịch bản và cao hơn cả sàng lọc thuần AI lẫn bốc ngẫu nhiên ở vùng đồng thuận trung gian.

## Vì sao có thể đúng
Bẫy xảy ra khi AI và người chung lỗi hệ thống: hồ sơ AI loại thì người không còn cơ hội sửa. Phần bốc ngẫu nhiên mang lỗi độc lập (như nhánh 'mô hình khác' trong cascade) nên người sửa được; phần theo AI giữ tín hiệu chất lượng. Trộn đúng tỉ lệ có thể hơn cả hai thái cực thay vì chỉ chọn một trong hai.

## Ai quan tâm
Bộ phận tuyển dụng dùng ATS, nền tảng kiểm duyệt nội dung, hội nghị và quỹ xét hồ sơ — nơi AI lọc trước, người chốt sau.

## Bài thử nhỏ nhất
1 ngày: mô phỏng mô hình Gaussian của bài gốc (độ chính xác AI, độ chính xác người, độ đồng thuận) trên lưới tham số, so 3 chính sách: thuần AI, bốc ngẫu nhiên, trộn k%. 1 tuần: lặp lại trên dữ liệu ICLR 2017–2019 công khai (điểm review hai vòng, trích dẫn chuẩn hoá theo năm làm chất lượng) như phụ lục của bài gốc.

## Bỏ nếu
Không có k nào hơn max(thuần AI, ngẫu nhiên) quá 0,02 độ lệch chuẩn ở hơn 20% kịch bản mô phỏng → bỏ (khi đó chỉ cần chọn 1 trong 2 theo phép kiểm toán bài gốc đã có).

## Giả định
- Mô hình Gaussian của bài gốc đủ đại diện cho quy trình thật (bài đã thử thêm copula không Gaussian)
- Ước lượng được độ đồng thuận giữa hai vòng từ dữ liệu quá khứ
- Trích dẫn là proxy chất lượng chấp nhận được cho dữ liệu ICLR

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: giữ chất lượng chọn lọc khi AI sàng lọc học theo quyết định của người
- Cơ chế: trộn danh sách ngắn giữa điểm AI và bốc ngẫu nhiên, tỉ lệ theo độ đồng thuận ước lượng
- Cách đo: chất lượng trung bình người được chọn so với bốc ngẫu nhiên và sàng lọc thuần AI

## Khả thi
- ✅ Có dữ liệu/benchmark công khai để thử ngay
- ✅ Có model/code mở để dùng lại
- ✅ Chạy được trên ≤1 GPU / máy cá nhân
- ✅ Bài thử nhỏ nhất làm xong trong ≤2 tuần
- ✅ Không cần quyền đặc biệt (hiện trường, dữ liệu mật, phần cứng đắt, giấy phép)

## Điểm
| Tiêu chí | Điểm 0–1 | Nguồn điểm |
|---|---|---|
| Khả thi (checklist) | 1.00 | code từ checklist |
| Kiểm chứng được | 1.00 | LLM, thang 1–5 |
| Tác động | 0.75 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.66 | code: số nguồn |
| Độ mới × phạm vi | 0.62 | LLM, trọng số thấp |
| Độ nóng | 0.72 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (vấn-đề): [[Radar — -Bẫy đồng thuận- trong hệ thống ra quyết định kết hợp Con người - AI]]
  - Việc tối ưu mô hình AI sàng lọc để đạt mức độ đồng thuận cao với đánh giá của chuyên gia con người có thể làm giảm chất lượng tổng thể của danh sách được chọn.
  - Trong hệ thống 2 giai đoạn (AI lọc hồ sơ -> Con người quyết định), AI loại bỏ sớm các ứng viên mà lẽ ra con người có thể đánh giá cao nếu họ xuất hiện trong danh sách ngắn.
  - Ước tính có khoảng 26% các đợt tuyển dụng thực tế bị giảm chất lượng ứng viên được chọn do rơi vào "bẫy đồng thuận" này.
  - Việc tăng mức độ đồng thuận (agreement) giữa công cụ AI sơ tuyển và chuyên gia con người ở bước quyết định cuối cùng có thể vô tình làm giảm chất lượng tổng thể của danh sách được chọn.
- **Năng lực** (nghiên-cứu): [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt]]
  - DoorDash giảm 98% chi phí tìm kiếm dùng LLM mà không mất độ chính xác nguồn.
  - Không cần mô hình lớn cho mọi bước: uỷ thác từng phần tác vụ cho mô hình rẻ theo vết thực thi (partial routing) nguồn; một System-1 dùng chung cho các điểm quyết định của workflow agent nguồn; hợp nhất expert gating, [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|cascade]] và [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá|điều phối agent]] nguồn.
  - Tối ưu theo ngân sách: chọn ví dụ in-context dưới ngân sách token nguồn; tinh chỉnh pipeline LLM nhiều tầng theo ngữ cảnh và chi phí nguồn.
  - [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|DualBO]] [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|tối ưu prompt]] hộp đen bằng sinh ứng viên đa dạng và [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|tối ưu Bayes]] gắn ngữ nghĩa với hành vi nguồn.
- **Cầu nối**: ứng viên, quyết định
- **Đã có người làm?** arXiv 2612.17588 The [[Radar — -Bẫy đồng thuận- trong hệ thống ra quyết định kết hợp Con người - AI|Agreement Trap]] (bài gốc: đề xuất [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|kiểm toán]] bằng tỉ lệ hoà vốn, chưa đề xuất cách sửa), Learning to Defer, NeurIPS 2018 (Madras và cộng sự) — chuyển ca khó cho người, không nhắm bẫy đồng thuận