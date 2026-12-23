---
conjecture_id: cj-4f4aab
conjecture_pair: 'Hạt giống: Hokkaido: dọn tuyết đường phố và mái nhà mùa đông thiếu
  người làm, người lái xe…||REUNION (phát hiện vật thể thời tiết xấu không cần dữ
  liệu nguồn)'
conjecture_status: đề-xuất
elo: 984.0
matches: 3
scores:
  evidence: 0.289
  feasibility: 0.6
  impact: 0.5
  momentum: 0.912
  novelty: 0.25
  testability: 1.0
source_count: 1
sources:
- 2026-12-14_REUNION_Contrastive_Hypergraph_Source-fr
status: draft
tags:
- type/conjecture
triage: 0.61
type: note
updated: '2026-12-18'
---

# Giả thuyết — Thích nghi không cần dữ liệu gốc cho nhận diện người và xe trong tuyết thật

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine từ một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.61; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu thích nghi detector kiểu [[REUNION (phát hiện vật thể thời tiết xấu không cần dữ liệu nguồn)|REUNION]] (chỉ dùng ảnh tuyết chưa nhãn, không cần dữ liệu huấn luyện gốc) trên ảnh tuyết thật, thì mAP người/xe trên tập tuyết thật RSOD tăng ít nhất 3 điểm so với detector gốc và hơn cách 'làm sạch ảnh trước (PVRF) rồi mới nhận diện'.

## Vì sao có thể đúng
[[REUNION (phát hiện vật thể thời tiết xấu không cần dữ liệu nguồn)|REUNION]] so khớp theo nhóm (hypergraph) nên giữ được ngữ cảnh khi hình dạng từng vật bị tuyết che; còn khôi phục ảnh tối ưu cho mắt người có thể làm detector bối rối. Thiếu người lái máy dọn tuyết → cần hỗ trợ hoặc tự động hoá, mà điều kiện tiên quyết là nhận diện người/xe trong tuyết dày.

## Ai quan tâm
Đơn vị dọn tuyết, nhà sản xuất máy dọn tuyết và hệ hỗ trợ lái, [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]] đô thị vùng lạnh.

## Bài thử nhỏ nhất
RSOD (2.100 ảnh tuyết thật, nhãn COCO/YOLO, 4 mức khó): detector huấn luyện trời quang → (a) nguyên trạng, (b) PVRF rồi nhận diện, (c) thích nghi không nguồn (REUNION, hoặc một phương pháp SFDA có code mở nếu REUNION chưa công bố). So mAP theo mức khó.

## Bỏ nếu
(c) không hơn (a) ít nhất 2 mAP ở 2 mức khó nhất → bỏ (tuyết dày thật có thể xoá hẳn tín hiệu, giống hạn chế 'vật nhỏ trong tối' của [[REUNION (phát hiện vật thể thời tiết xấu không cần dữ liệu nguồn)|REUNION]]).

## Giả định
- Ảnh RSOD gần điều kiện tuyết Hokkaido (chưa chắc)
- Chưa rõ code [[REUNION (phát hiện vật thể thời tiết xấu không cần dữ liệu nguồn)|REUNION]]/PVRF có công bố

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: nhận diện người/xe đáng tin trong tuyết dày
- Cơ chế: thích nghi không nguồn theo nhóm so với khôi phục ảnh trước
- Cách đo: mAP người/xe theo 4 mức độ khó của RSOD

## Khả thi
- ✅ Có dữ liệu/benchmark công khai để thử ngay
- ❌ Có model/code mở để dùng lại
- ✅ Chạy được trên ≤1 GPU / máy cá nhân
- ❌ Bài thử nhỏ nhất làm xong trong ≤2 tuần
- ✅ Không cần quyền đặc biệt (hiện trường, dữ liệu mật, phần cứng đắt, giấy phép)

## Điểm
| Tiêu chí | Điểm 0–1 | Nguồn điểm |
|---|---|---|
| Khả thi (checklist) | 0.60 | code từ checklist |
| Kiểm chứng được | 1.00 | LLM, thang 1–5 |
| Tác động | 0.50 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.29 | code: số nguồn |
| Độ mới × phạm vi | 0.25 | LLM, trọng số thấp |
| Độ nóng | 0.91 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (seed): Hạt giống: Hokkaido: dọn tuyết đường phố và mái nhà mùa đông thiếu người làm, người lái xe…
  - Hokkaido: dọn tuyết đường phố và mái nhà mùa đông thiếu người làm, người lái xe dọn tuyết ngày càng già
- **Năng lực** (concept): [[REUNION (phát hiện vật thể thời tiết xấu không cần dữ liệu nguồn)]]
  - Detector (nhận diện người, xe…) huấn luyện ở **trời quang** thường "mù" khi gặp **mưa, tuyết, sương, đêm, bão cát** — giảm mạnh nhất ở nhóm dễ tổn thương như người đi bộ, xe đạp. Cách sửa thông thường (domain adaptation) cần **dữ liệu huấn luyện gốc** để căn chỉnh với dữ liệu thời tiết xấu, nhưng ngoài thực tế dữ liệu gốc thường không truy cập được (quyền riêng tư, giấy phép, quá lớn). Bài toán vì vậy là **[[REUNION (phát hiện vật thể thời tiết xấu không cần dữ liệu nguồn)|Source-Free Domain Adaptation]] (SFDA)**: chỉ có mô hình đã train + video thời tiết xấu **không nhãn**.
- **Cầu nối**: —
- **Đã có người làm?** Rethinking Image Restoration for Object Detection, NeurIPS 2022 (khôi phục cho mắt người có thể hại detector), CF-YOLO + RSOD, IEEE T-ITS 2023 (tập tuyết thật, code + dữ liệu mở)