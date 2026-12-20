---
conjecture_id: cj-ceea1d
conjecture_pair: 'Hạt giống: Dân số giảm: thị trấn nhỏ khó duy trì giao thông công
  cộng, y tế và cửa hàng||Radar — AI trong khoa học xã hội — mô phỏng dân số, truyền
  thông, lịch sử'
conjecture_status: đề-xuất
elo: 984.0
matches: 3
scores:
  evidence: 0.645
  feasibility: 0.8
  impact: 0.5
  momentum: 0.724
  novelty: 0.375
  testability: 0.75
source_count: 12
sources:
- 2026-11-21_radar_FACET_-_Facet_Aware_Contrastiv
- 2026-11-21_radar_PsyWorld_Profile-Conditioned_W
- 2026-11-21_radar_Quantifying_Cultural-Psycholog
- 2026-11-27_radar_AI-human_hybrid_conversations_
- 2026-11-27_radar_FrIdeo_French_News_Outlet_Ideo
- 2026-11-27_radar_Modeling_Event-Conditioned_Emo
- 2026-11-27_radar_Using_AI_to_Simulate_the_Behav
- 2026-11-28_radar_PeerReveal_Learning_to_General
- 2026-11-28_radar_Proverbs_As_A_Window_On_Collec
- 2026-12-01_radar_AI_writing_on_social_media_is_
- 2026-12-03_radar_Jev_Digital_Twin_Accurate_Chea
- 2026-12-03_radar_Multilingual_Content_Productio
status: draft
tags:
- type/conjecture
triage: 0.657
type: note
updated: '2026-12-18'
---

# Giả thuyết — Cư dân mô phỏng bằng LLM thử trước phương án cắt giảm xe buýt

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine từ một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.66; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu tạo cư dân mô phỏng bằng LLM theo phân bố tuổi/nơi ở/xe riêng của một thị trấn Nhật (từ thống kê dân số) để chấm 3–5 phương án giao thông công cộng, thì thứ hạng phương án khớp kết quả khảo sát cư dân thật đã công bố (Spearman ≥0,7), đủ để lọc phương án trước khi tốn tiền khảo sát.

## Vì sao có thể đúng
Nghiên cứu tiền đăng ký gần đây cho thấy persona LLM xếp hạng đúng câu hỏi khảo sát mới theo trung bình và chênh lệch nhóm dù sai con số tuyệt đối; vault ghi bản sao số chỉ đạt khoảng 85% độ nhất quán của chính người thật → chỉ dùng để XẾP HẠNG, không dùng con số.

## Ai quan tâm
Phòng kế hoạch giao thông của thị trấn/làng; đơn vị tư vấn lập kế hoạch giao thông công cộng địa phương.

## Bài thử nhỏ nhất
Chọn 2–3 đô thị đã công bố kết quả khảo sát cư dân trong kế hoạch giao thông công cộng; dựng 300 persona mỗi đô thị từ thống kê e-Stat; hỏi đúng câu hỏi khảo sát; so thứ hạng. Khoảng 1 tuần.

## Bỏ nếu
Spearman dưới 0,5 ở ít nhất 2/3 đô thị, hoặc lệch có hệ thống ở người cao tuổi (nhóm chịu tác động lớn nhất) → bỏ.

## Giả định
- Có khảo sát cư dân công bố đủ chi tiết để so (chưa kiểm)
- LLM hiểu bối cảnh nông thôn Nhật (nguy cơ thiên lệch đô thị)
- Chỉ hỗ trợ, không thay khảo sát hay tham vấn cư dân

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: lọc phương án rẻ trước khảo sát thật
- Cơ chế: persona LLM dựng từ thống kê dân số
- Cách đo: Spearman thứ hạng so với khảo sát thật; sai lệch theo nhóm tuổi

## Khả thi
- ❌ Có dữ liệu/benchmark công khai để thử ngay
- ✅ Có model/code mở để dùng lại
- ✅ Chạy được trên ≤1 GPU / máy cá nhân
- ✅ Bài thử nhỏ nhất làm xong trong ≤2 tuần
- ✅ Không cần quyền đặc biệt (hiện trường, dữ liệu mật, phần cứng đắt, giấy phép)

## Điểm
| Tiêu chí | Điểm 0–1 | Nguồn điểm |
|---|---|---|
| Khả thi (checklist) | 0.80 | code từ checklist |
| Kiểm chứng được | 0.75 | LLM, thang 1–5 |
| Tác động | 0.50 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.65 | code: số nguồn |
| Độ mới × phạm vi | 0.38 | LLM, trọng số thấp |
| Độ nóng | 0.72 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (seed): Hạt giống: Dân số giảm: thị trấn nhỏ khó duy trì [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]] công cộng, y tế và cửa hàng
  - Dân số giảm: thị trấn nhỏ khó duy trì [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]] công cộng, y tế và cửa hàng
- **Năng lực** (nghiên-cứu): [[Radar — AI trong khoa học xã hội — mô phỏng dân số, truyền thông, lịch sử]]
  - Nội dung viết bằng AI trên mạng xã hội gắn với mức tương tác và năng suất cao hơn nguồn; phân biệt review khoa học do AI viết với bản chỉ được AI viết lại (PeerReveal) nguồn.
  - Mô phỏng con người: học cách các nhóm dân số châu Âu trả lời khảo sát từ thống kê công bố nguồn; agent LLM mô phỏng phản ứng cảm xúc cho ứng phó khẩn cấp nguồn; PsyWorld dự đoán hành vi theo hồ sơ tâm trắc nguồn.
  - Đo văn hoá và quan điểm: ~50.000 tục ngữ tiếng Anh nguồn, bốn thế kỷ sổ toà án Ottoman nguồn, hệ tư tưởng của báo Pháp (FrIdéo) nguồn, Big Five từ câu chuyện đời nguồn.
  - Agent AI tham gia thảo luận nhóm có nâng chất lượng thảo luận không nguồn.
- **Cầu nối**: dân số
- **Đã có người làm?** arXiv 2611.31532 — persona LLM tiền kiểm câu hỏi khảo sát (kiểm chứng tiền đăng ký)