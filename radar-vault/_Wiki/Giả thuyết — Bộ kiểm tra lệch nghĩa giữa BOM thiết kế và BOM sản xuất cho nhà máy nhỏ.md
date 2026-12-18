---
type: note
tags:
- type/conjecture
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
- 2026-12-18_radar_Can_LLM_Agents_Design_Real_Mac
- 2026-12-18_radar_Kinematic_analysis_of_structur
- 2026-12-18_radar_Template-Guided_General-Purpos
- 2026-12-18_radar_Toposes_as_Bridges_for_Verifyi
- 2026-12-18_radar_Toward_Low-Altitude_Electromag
- 2026-12-18_radar_Towards_LLM-Driven_Automated_T
updated: '2026-12-18'
status: draft
source_count: 16
conjecture_id: "cj-af8dd4"
conjecture_pair: "Radar — AI Agent trong thiết kế cơ khí, công nghiệp và hệ thống kỹ thuật||Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI"
conjecture_status: "đề-xuất"
conjecture_mode: "pairs"
triage: 0.734
scores: {"feasibility": 0.6, "testability": 0.75, "impact": 0.75, "evidence": 0.906, "novelty": 0.5, "momentum": 0.977}
test_weeks: 2.0
elo: 1045.8
matches: 3
---

# Giả thuyết — Bộ kiểm tra lệch nghĩa giữa BOM thiết kế và BOM sản xuất cho nhà máy nhỏ

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine: một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.73; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu đưa luật BOM (số lượng, đơn vị, mã thay thế, cụm lắp ráp) vào bộ giải SMT và cho LLM chỉ làm việc khớp tên linh kiện giữa hai file Excel eBOM/mBOM, thì bộ kiểm tra bắt được ít nhất 80% lỗi lệch có thật mà kỹ sư từng gặp, với tỉ lệ báo nhầm dưới 20%, tốt hơn so sánh từng dòng bằng tay hoặc so chuỗi.

## Vì sao có thể đúng
Toposes as Bridges đã kiểm tra tương thích ngữ nghĩa giữa eBOM/mBOM/sBOM bằng SMT trong 2,8–204,9 ms với độ chính xác 93,3% trên dữ liệu NIST. Phần khó ở nhà máy nhỏ là dữ liệu nằm trong Excel rời rạc, tên gọi không thống nhất — đúng chỗ LLM khớp tên làm tốt, còn luật số lượng để SMT quyết định.

## Ai quan tâm
Kỹ sư sản xuất và phòng mua hàng ở nhà máy vừa và nhỏ không có PLM lớn (Windchill, Teamcenter); nhà thầu gia công nhận BOM từ khách.

## Giá trị nếu đúng
Mỗi lỗi lệch BOM lọt xuống xưởng gây mua sai linh kiện, làm lại hoặc bỏ hàng. Nếu bắt được 80% lỗi trước khi đặt hàng, một nhà máy vài chục người có thể bớt vài lần làm lại mỗi quý; bán dạng dịch vụ thuê bao hoặc công cụ chạy tại chỗ.

## Bài thử nhỏ nhất
Xin 3–5 cặp eBOM/mBOM thật từng gây lỗi (hoặc dữ liệu NIST mà Toposes dùng), gieo thêm 30 lỗi đã biết (sai số lượng, sai đơn vị, thiếu linh kiện, mã thay thế), đo recall và báo nhầm; phỏng vấn 5 kỹ sư sản xuất về tần suất và chi phí lỗi. Khoảng 2 tuần.

## Bỏ nếu
Recall dưới 60% trên lỗi gieo, hoặc ít nhất 3/5 kỹ sư nói lỗi lệch BOM hiếm và rẻ.

## Giả định
- Nhà máy nhỏ đồng ý chia sẻ BOM thật để thử
- Luật BOM của từng nhà máy viết được thành ràng buộc trong vài ngày

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: bắt lỗi lệch eBOM/mBOM trước khi đặt hàng
- Cơ chế: LLM khớp tên + SMT kiểm luật số lượng/cấu trúc
- Cách đo: recall lỗi thật, tỉ lệ báo nhầm, thời gian kỹ sư tiết kiệm

## Khả thi
- ✅ Có dữ liệu/benchmark công khai để thử ngay
- ❌ Có model/code mở để dùng lại
- ✅ Chạy được trên ≤1 GPU / máy cá nhân
- ✅ Bài thử nhỏ nhất làm xong trong ≤2 tuần
- ❌ Không cần quyền đặc biệt (hiện trường, dữ liệu mật, phần cứng đắt, giấy phép)

## Điểm
| Tiêu chí | Điểm 0–1 | Nguồn điểm |
|---|---|---|
| Khả thi (checklist) | 0.60 | code từ checklist |
| Kiểm chứng được | 0.75 | LLM, thang 1–5 |
| Tác động | 0.75 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.91 | code: số nguồn |
| Độ mới × phạm vi | 0.50 | LLM, trọng số thấp |
| Độ nóng | 0.98 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (vấn-đề): [[Radar — AI Agent trong thiết kế cơ khí, công nghiệp và hệ thống kỹ thuật]]
  - Các AI Agent hiện tại có thể tạo ra thiết kế 3D máy móc hoạt động trên lý thuyết ảo nhưng bỏ qua các quy chuẩn kỹ thuật thực tế (dung sai chế tạo, thứ tự lắp ráp), dẫn đến tỷ lệ vượt qua kiểm tra quy chuẩn chỉ đạt 23-41%.
  - Dữ liệu trao đổi giữa các nền tảng quản lý vòng đời sản phẩm (eBOM, mBOM, sBOM) dễ gặp lỗi sai lệch ngữ nghĩa (semantically wrong) dù cấu trúc dữ liệu hợp lệ.
- **Năng lực** (nghiên-cứu): [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI]]
  - LLM viết phần chứng minh: tác giả viết tay solver SDP bằng Rust rồi để Claude sinh toàn bộ chứng minh trong Verus nguồn; agentic model checking cho phần mềm lớn không có đặc tả nguồn.
  - Kiểm chứng đầu ra của LLM: suy luận không gian dạng đồ thị có kiểu (DATUM) nguồn; hình thức hoá có kiểm điều kiện đủ và cần nguồn; chứng minh tương tác làm khung đánh giá nguồn.
  - Bảo đảm cho hệ nơ-ron và agent: diễn giải trừu tượng nhanh cho DNN nguồn; lớp neurosymbolic bảo đảm thoả ràng buộc mà vẫn mở rộng được (Casper) nguồn; kiểm định phép dịch tool ẩn của agent (RefinementGuard) nguồn; tổng hợp GR(1) với mục tiêu LTL nguồn.
  - Ngữ nghĩa học hình thức trên trợ lý chứng minh (Formal Atlas) nguồn.
- **Cầu nối**: ngữ nghĩa
- **Đã có người làm?** https://support.ptc.com/help/windchill/plus/r12.0.2.0/en/Windchill_Help_Center/ExpMPM_RsolveDiscrepancies.html (PTC Windchill: phát hiện sai lệch trong BOM Transformer), https://blogs.sw.siemens.com/teamcenter-manufacturing/2026/08/24/mbom-management-keeping-manufacturing-aligned-with-product-changes/ (Siemens Teamcenter: so EBOM–MBOM), https://www.getleo.ai/blog/ebom-vs-mbom (Leo AI), https://datagrid.com/blog/bill-of-materials-bom-management-ai (Datagrid agent BOM)