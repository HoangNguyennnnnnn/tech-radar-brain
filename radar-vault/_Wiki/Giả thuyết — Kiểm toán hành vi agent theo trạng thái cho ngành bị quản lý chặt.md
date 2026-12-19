---
conjecture_id: cj-e40700
conjecture_mode: pairs
conjecture_pair: Radar — Kiểm toán và Đánh giá Lập kế hoạch Chu kỳ Dài cho AI Agent||Radar
  — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI
conjecture_status: đề-xuất
elo: 969.5
matches: 3
scores:
  evidence: 0.789
  feasibility: 0.8
  impact: 0.5
  momentum: 0.977
  novelty: 0.375
  testability: 0.75
source_count: 13
sources:
- 2026-11-21_radar_Formalizing_Formal_Semantics_T
- 2026-11-21_radar_Formally_Verified_Semidefinite
- 2026-11-21_radar_RefinementGuard_Counterexample
- 2026-11-21_radar_Scaling_GR1_Synthesis_via_a_Co
- 2026-11-27_radar_Agentic_Model_Checking
- 2026-11-27_radar_Casper_A_Projection-Based_Neur
- 2026-11-27_radar_Fast_and_Scalable_Abstract_Int
- 2026-11-27_radar_Safe_Autoformalization_Suffici
- 2026-11-28_radar_Interactive_Proofs_as_a_Unifie
- 2026-12-01_radar_DATUM_A_System_of_Syntactic_Ke
- 2026-12-18_radar_C-Bench_State-Conditional_Rubr
- 2026-12-18_radar_LifeArcBench_Benchmarking_Pers
- 2026-12-18_radar_PACE_Planning-aware_curvature_
status: draft
tags:
- type/conjecture
test_weeks: 2.0
triage: 0.704
type: note
updated: '2026-12-18'
---

# Giả thuyết — Kiểm toán hành vi agent theo trạng thái cho ngành bị quản lý chặt

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine: một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.70; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu để LLM chỉ trích các sự kiện trạng thái từ log agent (quyền còn hạn không, đơn đã giao chưa) còn việc đúng/sai do luật hình thức quyết định, thì độ đồng thuận chính xác với người chấm tăng từ 18,6% (LLM làm giám khảo) lên ít nhất 50% trên C-Bench.

## Vì sao có thể đúng
LLM giám khảo dùng tiêu chí tĩnh nên không thấy trạng thái thay đổi; kiểm chứng hình thức trong vault (RefinementGuard, agentic model checking) cho thấy phần quyết định đúng/sai tách được khỏi phần hiểu ngôn ngữ.

## Ai quan tâm
Doanh nghiệp tài chính, bảo hiểm, y tế triển khai agent và cần bằng chứng cho kiểm toán.

## Giá trị nếu đúng
Bằng chứng kiểm toán đáng tin hơn cho agent trong ngành bị quản lý; nhưng FormalJudge, Deloitte AAEL và nhiều công cụ audit trail đã vào, khe hở chỉ còn luật trạng thái cho từng ngành.

## Bài thử nhỏ nhất
Chạy trên C-Bench: viết luật cho 3 loại trạng thái phổ biến, so độ đồng thuận với LLM giám khảo gốc. Khoảng 2 tuần.

## Bỏ nếu
Độ đồng thuận dưới 35%, hoặc FormalJudge đã đạt mức tương đương trên cùng loại tác vụ.

## Giả định
- C-Bench công khai dữ liệu và nhãn

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: chấm đúng hành vi agent phụ thuộc trạng thái
- Cơ chế: LLM trích sự kiện + luật hình thức quyết định
- Cách đo: pair-exact agreement trên [[Radar — Kiểm toán và Đánh giá Lập kế hoạch Chu kỳ Dài cho AI Agent|C-Bench]]

## Khả thi
- ✅ Có dữ liệu/benchmark công khai để thử ngay
- ❌ Có model/code mở để dùng lại
- ✅ Chạy được trên ≤1 GPU / máy cá nhân
- ✅ Bài thử nhỏ nhất làm xong trong ≤2 tuần
- ✅ Không cần quyền đặc biệt (hiện trường, dữ liệu mật, phần cứng đắt, giấy phép)

## Điểm
| Tiêu chí | Điểm 0–1 | Nguồn điểm |
|---|---|---|
| Khả thi (checklist) | 0.80 | code từ checklist |
| Kiểm chứng được | 0.75 | LLM, thang 1–5 |
| Tác động | 0.50 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.79 | code: số nguồn |
| Độ mới × phạm vi | 0.38 | LLM, trọng số thấp |
| Độ nóng | 0.98 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (vấn-đề): [[Radar — Kiểm toán và Đánh giá Lập kế hoạch Chu kỳ Dài cho AI Agent]]
  - Các bộ thẩm định [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|LLM Judge]] hiện tại áp dụng tiêu chí đánh giá tĩnh (static rubrics), thất bại trong việc nhận biết trạng thái động của hệ thống (ví dụ: quyền hạn hết hạn, đơn hàng đã giao), dẫn đến việc đánh giá sai lệch hành vi an toàn của agent.
  - Các agent xử lý tác vụ cá nhân chu kỳ dài (hàng tháng/năm) gặp khó khăn lớn trong việc tự chủ lập kế hoạch truy vấn chéo miền và kế toán đa ràng buộc, đạt tỷ lệ thành công rất thấp khi không có sự can thiệp từ người dùng.
  - Kỹ thuật dự đoán token tiếp theo (next-token prediction) không tối ưu cho việc lập kế hoạch dài hạn, dễ làm đứt gãy tính nhất quán của chuỗi hành động khi mô hình phải liên tục thay đổi kế hoạch.
- **Năng lực** (nghiên-cứu): [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI]]
  - LLM viết phần chứng minh: tác giả viết tay solver SDP bằng Rust rồi để Claude sinh toàn bộ chứng minh trong Verus nguồn; agentic [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI|model checking]] cho phần mềm lớn không có đặc tả nguồn.
  - Kiểm chứng đầu ra của LLM: suy luận không gian dạng đồ thị có kiểu (DATUM) nguồn; hình thức hoá có kiểm điều kiện đủ và cần nguồn; chứng minh tương tác làm khung đánh giá nguồn.
  - Bảo đảm cho hệ nơ-ron và agent: diễn giải trừu tượng nhanh cho DNN nguồn; lớp neurosymbolic bảo đảm thoả ràng buộc mà vẫn mở rộng được (Casper) nguồn; kiểm định phép dịch tool ẩn của agent (RefinementGuard) nguồn; tổng hợp GR(1) với mục tiêu LTL nguồn.
  - Ngữ nghĩa học hình thức trên trợ lý chứng minh (Formal Atlas) nguồn.
- **Cầu nối**: ràng buộc, đánh giá
- **Đã có người làm?** https://arxiv.org/abs/2602.11136 (FormalJudge, +16,6% so với [[Radar — Độ Tin cậy Hạn chế của LLM-as-a-Judge Trong Đánh giá Chiến lược Hội thoại|LLM-as-a-Judge]]), https://deloitte.com/us/en/industries/government-public/articles/ai-observability-and-monitoring.html (Deloitte AAEL)