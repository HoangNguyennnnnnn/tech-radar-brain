---
conjecture_id: cj-56adbc
conjecture_pair: 'Hạt giống: Doanh nghiệp vừa và nhỏ ở Nhật thiếu kỹ sư IT, hệ thống
  cũ khó bảo trì và khó…||AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường
  bằng ontology)'
conjecture_status: đề-xuất
elo: 1016.0
matches: 3
scores:
  evidence: 0.289
  feasibility: 0.8
  impact: 0.75
  momentum: 1.0
  novelty: 0.5
  testability: 0.75
source_count: 1
sources:
- 2026-12-18_arxiv_261023317_AgentOnto_Ontology-Guided_LLM_
status: draft
tags:
- type/conjecture
triage: 0.693
type: note
updated: '2026-12-18'
---

# Giả thuyết — Agent dẫn đường bằng ontology cho doanh nghiệp nhỏ tự hỏi dữ liệu

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine từ một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.69; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu doanh nghiệp nhỏ không có kỹ sư IT dựng một ontology nhỏ (thực thể, quan hệ nghiệp vụ, ánh xạ cột) từ file Excel/DB sẵn có — bản nháp do LLM tự sinh, người làm nghiệp vụ duyệt trong khoảng 1 giờ — thì agent kiểu [[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)|AgentOnto]] trả lời đúng ít nhất 75% câu hỏi nghiệp vụ, so với khoảng 55% hoặc thấp hơn của text-to-SQL thường trên cùng dữ liệu.

## Vì sao có thể đúng
[[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)|AgentOnto]] cho thấy ontology làm 'bản đồ nghiệp vụ' giúp agent chọn đúng bảng/quan hệ và từ chối câu không nên chạy (87,5% so với ≤55% của baseline trên WDI/AQS; lỗi ngữ nghĩa âm thầm 5,5% so với 50,9% khi chỉ nhét ontology vào ngữ cảnh). Doanh nghiệp nhỏ thiếu tài liệu và người IT — đúng chỗ ontology bù vào; phần đắt nhất là dựng ontology, nên cần kiểm bản nháp tự sinh + duyệt nhanh có đủ không.

## Ai quan tâm
Doanh nghiệp vừa và nhỏ không có phòng IT; công ty tích hợp hệ thống bán giải pháp cho họ.

## Bài thử nhỏ nhất
Lấy một bộ dữ liệu bán hàng/tồn kho công khai kiểu doanh nghiệp nhỏ (ví dụ Online Retail II của UCI), viết 60 câu hỏi nghiệp vụ có đáp án; so (a) text-to-SQL thường, (b) agent + ontology LLM tự sinh, (c) agent + ontology đã duyệt 1 giờ; dùng một LLM chạy cục bộ. Khoảng 1–2 tuần.

## Bỏ nếu
(c) không hơn (a) ít nhất 15 điểm, hoặc (b) không hơn (a) — tức phải dựng ontology tay kỹ mới có lợi — thì bỏ hướng 'tự phục vụ cho doanh nghiệp nhỏ'.

## Giả định
- Dữ liệu doanh nghiệp nhỏ thật bừa bộn hơn [[Radar — AI cho cộng đồng — sơ tán cháy rừng và hỗ trợ an ninh lương thực|dữ liệu công]] khai (tên cột tự đặt, nhiều sheet)
- LLM chạy cục bộ đủ mạnh cho bước dựng ontology (bài gốc dùng [[Radar — Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn|GPT-5.6]])
- Chưa rõ code [[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)|AgentOnto]] có công bố — có thể phải dựng lại phần lõi

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: nhân viên không biết SQL tự lấy số liệu đúng
- Cơ chế: ontology tự sinh + duyệt nhanh làm lớp nghĩa giữa câu hỏi và cơ sở dữ liệu
- Cách đo: độ chính xác câu trả lời + tỉ lệ lỗi âm thầm trên bộ câu hỏi nghiệp vụ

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
| Tác động | 0.75 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.29 | code: số nguồn |
| Độ mới × phạm vi | 0.50 | LLM, trọng số thấp |
| Độ nóng | 1.00 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (seed): Hạt giống: Doanh nghiệp vừa và nhỏ ở Nhật thiếu kỹ sư IT, hệ thống cũ khó bảo trì và khó…
  - Doanh nghiệp vừa và nhỏ ở Nhật thiếu kỹ sư IT, hệ thống cũ khó bảo trì và khó thay ("vách đá 2025")
- **Năng lực** ([[Radar — Sự Phát triển của AI Agent trong Tài chính và Doanh nghiệp|concept]]): [[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)]]
  - Dashboard và quy trình cố định không theo kịp nhu cầu phân tích doanh nghiệp ngày càng rộng. Agent LLM (ví dụ hệ BI SiriusBI, CoeusBI) linh hoạt hơn, nhưng muốn đúng thì phải nhận ra **thực thể, quan hệ nghiệp vụ** liên quan và áp đúng vào dữ liệu.
- **Cầu nối**: doanh nghiệp
- **Đã có người làm?** [[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)|arXiv 2610.23317]] [[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)|AgentOnto]] (dữ liệu WDI/AQS; giả định đã có ontology đúng), [[OntologyBench (benchmark dựng, dùng và sửa ontology cho dữ liệu doanh nghiệp)|arXiv 2612.10226]] [[OntologyBench (benchmark dựng, dùng và sửa ontology cho dữ liệu doanh nghiệp)|OntologyBench]]