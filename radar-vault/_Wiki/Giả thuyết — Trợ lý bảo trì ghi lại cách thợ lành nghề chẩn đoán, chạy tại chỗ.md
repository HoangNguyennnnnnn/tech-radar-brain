---
conjecture_id: cj-9e9d30
conjecture_mode: pairs
conjecture_pair: 'Hạt giống: Vùng nông thôn già hoá: thiếu kỹ sư bảo trì hạ tầng (cầu,
  đường, ống nước), tay…||ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường
  bằng ontology)'
conjecture_status: đề-xuất
elo: 1000.6
matches: 3
scores:
  evidence: 0.289
  feasibility: 0.2
  impact: 0.75
  momentum: 1.0
  novelty: 0.375
  testability: 0.5
source_count: 1
sources:
- 2026-12-18_arxiv_261218004_Ontology-Driven_Agents_for_Ind
status: draft
tags:
- type/conjecture
test_weeks: 4.0
triage: 0.481
type: note
updated: '2026-12-18'
---

# Giả thuyết — Trợ lý bảo trì ghi lại cách thợ lành nghề chẩn đoán, chạy tại chỗ

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine: một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.48; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu ghi âm thợ lâu năm giải thích các ca sửa chữa rồi dựng thành đồ thị tri thức theo cây thiết bị – lỗi – cách xử lý (kiểu ontology của ISTO/[[ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)|SEELE]]), thì thợ mới tra trợ lý trả lời đúng ít nhất 70% câu hỏi chẩn đoán thật, tốt hơn tra sổ tay/RAG trên tài liệu thường.

## Vì sao có thể đúng
ISTO/[[ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)|SEELE]] dẫn agent qua cây thiết bị, bảng FMEA và lịch sử bảo trì nên trả lời theo đúng thiết bị cụ thể; KG-Memory trong vault cũng chuyển tri thức truyền miệng của kỹ thuật viên thành đồ thị để không mất khi đổi người. Kinh nghiệm thợ nằm ở 'triệu chứng nào → kiểm gì trước', đúng dạng đồ thị.

## Ai quan tâm
Đơn vị bảo trì hạ tầng và nhà máy có thợ sắp nghỉ hưu; chính quyền địa phương vùng nông thôn già hoá.

## Giá trị nếu đúng
Giữ lại kinh nghiệm trước khi thợ nghỉ; rút thời gian chẩn đoán của thợ mới. Đối thủ (Kilsar, Arkim AI, MaintainX) chủ yếu ở Mỹ — khe hở là tiếng Nhật, chạy tại chỗ, dữ liệu không ra ngoài.

## Bài thử nhỏ nhất
Ghi âm 3 buổi thợ giải thích 10–15 ca sửa một loại thiết bị, dựng đồ thị, soạn 30 câu hỏi chẩn đoán từ phiếu sửa chữa thật; so trợ lý đồ thị với RAG trên cùng tài liệu, thợ lâu năm chấm. Khoảng 4 tuần, cần một đơn vị đồng ý.

## Bỏ nếu
Đồ thị không hơn RAG thường ít nhất 15 điểm phần trăm, hoặc thợ lâu năm chấm dưới 50% câu trả lời là dùng được.

## Giả định
- Có đơn vị bảo trì cho ghi âm và xem phiếu sửa chữa
- Thợ lâu năm sẵn lòng dành vài giờ

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: giữ kinh nghiệm chẩn đoán của thợ lâu năm
- Cơ chế: đồ thị tri thức thiết bị–lỗi–cách xử lý + agent dẫn đường bằng ontology
- Cách đo: tỉ lệ trả lời đúng câu chẩn đoán thật, so với RAG tài liệu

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
| Kiểm chứng được | 0.50 | LLM, thang 1–5 |
| Tác động | 0.75 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.29 | code: số nguồn |
| Độ mới × phạm vi | 0.38 | LLM, trọng số thấp |
| Độ nóng | 1.00 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (seed): Hạt giống: Vùng nông thôn già hoá: thiếu kỹ sư bảo trì hạ tầng (cầu, đường, ống nước), tay…
  - Vùng nông thôn già hoá: thiếu kỹ sư bảo trì hạ tầng (cầu, đường, ống nước), tay nghề của người lớn tuổi sắp mất
- **Năng lực** (concept): [[ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)]]
  - Agent cho nhà máy (chiller trung tâm dữ liệu, hệ năng lượng khu vực, dây chuyền tự động) phải suy luận đồng thời trên **cây thiết bị**, **dữ liệu cảm biến tần số cao**, **bảng FMEA** (lỗi – hậu quả) và **lịch sử bảo trì**. Hai kiểu hỏng:
- **Cầu nối**: bảo trì
- **Đã có người làm?** https://devcuration.substack.com/p/company-spotlight-kilsar (Kilsar Orion), https://www.crunchbase.com/organization/arkim-ai (Arkim AI), https://www.getmaintainx.com/blog/ai-for-maintenance-knowledge-capture (MaintainX)