---
conjecture_id: cj-f91a49
conjecture_pair: 'Hạt giống: Gấu và thú hoang xuống khu dân cư, nông trại ở Hokkaido,
  cần phát hiện sớm và…||MoveBench (benchmark dự báo di chuyển động vật hoang dã)'
conjecture_status: đề-xuất
elo: 1016.0
matches: 3
scores:
  evidence: 0.289
  feasibility: 1.0
  impact: 0.75
  momentum: 0.912
  novelty: 0.5
  testability: 0.75
source_count: 1
sources:
- 2026-12-14_arxiv_260915780_MoveBench_A_Benchmark_for_Glob
status: draft
tags:
- type/conjecture
triage: 0.735
type: note
updated: '2026-12-18'
---

# Giả thuyết — Dự báo xác suất gấu xuất hiện theo ô lưới cho tuần tới

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine từ một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.73; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu dùng embedding môi trường AlphaEarth + thời tiết (bộ biến của [[MoveBench (benchmark dự báo di chuyển động vật hoang dã)|MoveBench]]) và lịch sử báo cáo để dự báo xác suất có báo cáo gấu xuất hiện trong từng ô 1 km quanh rìa đô thị cho 7 ngày tới, thì dự báo tốt hơn baseline 'cùng kỳ năm trước + tuần trước' về Brier/log score.

## Vì sao có thể đúng
[[MoveBench (benchmark dự báo di chuyển động vật hoang dã)|MoveBench]] thấy embedding AlphaEarth thắng biến môi trường truyền thống và mô hình tuyến tính ([[Step-selection function (SSF, iSSF)|iSSF]]) không thua deep learning một cách ổn định — phần lớn tín hiệu nằm ở môi trường quanh điểm, có thể dùng cả khi không có GPS vòng cổ. Báo cáo xuất hiện là dữ liệu kiểu 'có mặt', gần mô hình occupancy (ACORN).

## Ai quan tâm
Phòng môi trường/động vật hoang dã của đô thị; trường học, nông trại, người đi núi; đơn vị điều phối tuần tra.

## Bài thử nhỏ nhất
Lấy danh sách xuất hiện gấu Sapporo công bố trên web (ngày, địa điểm, liên kết bản đồ) → gán ô lưới; đặc trưng: AlphaEarth embedding qua Earth Engine, thời tiết JMA, số báo cáo gần đây; logistic/GBM; kiểm chéo theo năm. Khoảng 1–2 tuần.

## Bỏ nếu
Không hơn baseline lịch sử trên năm giữ lại (Brier skill dưới 0,05) → bỏ; nếu chỉ thắng nhờ 'gần chỗ vừa thấy' thì không có giá trị cảnh báo mới.

## Giả định
- Báo cáo xuất hiện thiên lệch theo mật độ người (chỗ đông người báo nhiều hơn) — cần biến hiệu chỉnh
- Truy cập được AlphaEarth embedding qua Earth Engine
- Dự báo chỉ hỗ trợ; quyết định xua đuổi do người có thẩm quyền

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|cảnh báo sớm]] theo khu vực thay vì sau khi đã thấy gấu
- Cơ chế: [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] môi trường + thời tiết + lịch sử báo cáo → xác suất theo ô
- Cách đo: Brier/log [[Radar — Các giải pháp bảo vệ LLM trước nguy cơ chắt lọc dữ liệu và đầu độc dữ liệu|score]] và độ hiệu chỉnh ([[Radar — Khung Hiệu chỉnh Độ Tin cậy C2Align Cho LLM Agent Trong Dự đoán Lâm sàng|calibration]]) theo tuần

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
| Kiểm chứng được | 0.75 | LLM, thang 1–5 |
| Tác động | 0.75 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.29 | code: số nguồn |
| Độ mới × phạm vi | 0.50 | LLM, trọng số thấp |
| Độ nóng | 0.91 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (seed): Hạt giống: Gấu và thú hoang xuống khu dân cư, nông trại ở Hokkaido, cần phát hiện sớm và…
  - Gấu và thú hoang xuống khu dân cư, nông trại ở Hokkaido, cần phát hiện sớm và xua đuổi an toàn
- **Năng lực** (concept): [[MoveBench (benchmark dự báo di chuyển động vật hoang dã)]]
  - Dự báo quỹ đạo đã tiến bộ mạnh với **người và xe** — nhưng các benchmark đó dùng dữ liệu đi trên mạng lưới đường và chấm **một điểm dự đoán**. Động vật hoang dã khác hẳn:
- **Cầu nối**: —
- **Đã có người làm?** [[MoveBench (benchmark dự báo di chuyển động vật hoang dã)|MoveBench]], NeurIPS 2026 E&D oral (dữ liệu GPS, không dùng báo cáo xuất hiện), Các nghiên cứu sinh thái về chọn sinh cảnh gấu nâu bằng step-selection có từ trước — chưa tra kỹ