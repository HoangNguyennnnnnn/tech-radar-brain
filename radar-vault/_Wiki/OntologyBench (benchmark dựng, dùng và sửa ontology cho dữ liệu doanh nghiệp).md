---
aliases:
- OntologyBench
- arXiv 2612.10226
source_count: 1
sources:
- 2026-12-18_arxiv_261210226_OntologyBench_Benchmarking_How
status: draft
summary: 'Benchmark đầu tiên đo cả vòng dựng–dùng–sửa ontology trên dữ liệu doanh
  nghiệp: ontology chuẩn giúp 8–13 điểm, ontology agent tự dựng chưa giúp (arXiv 2612.10226)'
tags:
- type/concept
type: concept
updated: '2026-12-18'
---

# OntologyBench (benchmark dựng, dùng và sửa ontology cho dữ liệu doanh nghiệp)

> 📄 *OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data* · arXiv [2612.10226](https://arxiv.org/abs/2612.10226) (07/12/2026)
> Khái niệm nền: [[Ontology (bản đồ khái niệm cho máy) và các biến thể]]

## Vì sao cần

Agent dữ liệu doanh nghiệp cần một **semantic layer máy đọc được**: file thô parse thế nào, bảng nối nhau ra sao, cột và mã nghĩa là gì. Công trình trước hoặc **giả định ontology đúng có sẵn** (như [[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)]], OG-RAG), hoặc tự dựng ontology nhưng chỉ kiểm bằng heuristic nội bộ. Chưa có benchmark nào có **đáp án ontology kiểm chứng trên dữ liệu thật** và đo xem ontology dựng ra **có giúp phân tích phía sau không**.

## Ontology 3 tầng (định dạng Apache Ossie, mở rộng dưới tag EOB)

```
O — ONTOLOGY   loại thực thể, quan hệ, phân cấp, ràng buộc miền
M — MAPPING    gắn cột vật lý ↔ khái niệm nghiệp vụ (kể cả cột đa nghĩa)
S — SEMANTIC   parse file, khoá & độ hạt (grain), đường join + cardinality,
               đơn vị, mã, giá trị đặc biệt (sentinel)
```

## Dữ liệu

- **109 đơn vị dữ liệu**, **2.748 file thô** từ 4 nguồn: BI-Bench (83 dự án Power BI, 94 câu hỏi), FDABench (10 SQLite từ BIRD, 118 câu), RelBench (10 DB quan hệ, chỉ dùng cho bước dựng), KramaBench (6 data lake định dạng lộn xộn: fixed-width, xlsx nhiều sheet, HTML, NumPy, GeoPackage; 99 câu).
- Schema gốc bị **che**, chỉ còn file thô chưa liên kết. Giữ 311/331 câu hỏi sau kiểm duyệt.

**Tạo ontology chuẩn (gold):**
1. Claude Code (Claude Opus 5.5) soạn nháp ≈12.900 khai báo có điểm tin cậy.
2. 7 người duyệt phần rủi ro (2.105 mục): ≈34% bị sửa hoặc loại.
3. 22.368 phép kiểm cấu trúc chạy trên dữ liệu thật, đều qua sau khi sửa.
4. Kiểm đáp án câu hỏi: 124/258 câu có đáp án tham chiếu lỗi → sửa hoặc loại.

## 3 giai đoạn và kết quả

```
T1 DỰNG ──► T2 DÙNG ──► T3 SỬA
```

**T1 — Dựng** (chỉ từ file thô, không thấy câu hỏi). Chấm bằng 11 metric khách quan (parse đúng, F1 join, gắn cột, ràng buộc chạy được trong DuckDB…) + điểm chủ quan từ 2 LLM giám khảo.
- **Coding agent thắng công cụ chuyên dựng ontology**: Claude Code (Opus 5.5) ≈0,59, Codex (GPT-6.1-sol) ≈0,57; Auto Ontology thấp nhất, OGDA ở giữa.
- Điểm cao nhất chỉ ≈0,6 → **hơn 40% còn bỏ ngỏ**.
- KramaBench khó nhất với mọi hệ (file fixed-width, header nhiều dòng, chú thích, định dạng khoa học).
- Coding agent open-weight đạt chất lượng tốt với khoảng **0,5 USD mỗi đơn vị**.

**T2 — Dùng** (trả lời 311 câu trong sandbox, 4 điều kiện: không ontology / gold / tự dựng / dựng bởi hệ khác; 5 solver, 31 cấu hình).
- **Ontology gold giúp mọi solver** có ý nghĩa thống kê, +8 đến +13 điểm (vd +13,2 với Codex + GLM-5.3-Flash; +8,2 với Codex + GPT-6.1-sol).
- **Ontology tự dựng không bao giờ giúp có ý nghĩa** — giả thuyết: coding agent mạnh vốn tự dò schema khi chạy.
- Ontology dựng tốt nhất chỉ lấy lại 3%–43% (trung vị 31%) lợi ích của gold.
- Khoảng cách đến từ: ≈2/3 **thiếu tri thức**, hơn 1/3 **chuyển giao âm** (ontology sai đè lên câu trả lời đúng từ dữ liệu thô).
- **Ngưỡng:** ontology điểm < 0,50 **làm hại** solver mạnh; chỉ có lợi khi độ chính xác join ngữ nghĩa ≈0,80.
- Tầng S và M (gắn chặt vào dữ liệu) tạo ra lợi ích; tầng O mô tả hoa mỹ mà không gắn dữ liệu có thể **dẫn sai**.

**T3 — Sửa** (có ontology T1 + phản hồi lỗi trên tập train 118 câu / 50 ontology; kiểm trên 86 câu cùng đơn vị và 107 câu đơn vị mới).
- Agent sửa được các câu đã sai trên tập train, nhưng cải thiện cấu trúc nhỏ và **chủ yếu cục bộ ở đơn vị đã thấy**, **không tổng quát hoá** có ý nghĩa sang câu hỏi giữ lại, vẫn kém gold xa.

## Kiểu lỗi thường gặp
Parse sai bố cục lạ · join sai hoặc quá dễ dãi · hiểu sai đơn vị / giá trị đặc biệt / cardinality · bỏ sót ánh xạ có điều kiện và metric suy diễn · timeout khi nhập DB lớn · mô tả cấp cao nghe hợp lý nhưng chỉ sai đường bảng · sửa được chỗ đã thấy nhưng không chuyển sang chỗ mới.

## Hạn chế
- Gold do một model Claude soạn nháp → có thể thiên vị họ model đó (tác giả có kiểm, khoảng cách thu hẹp ở phần người sửa).
- Điểm chủ quan dựa vào LLM giám khảo.
- RelBench không có câu hỏi nên không góp vào T2, T3.

## Hàm ý (đọc khách quan)
```
ontology ĐÚNG  → có ích rõ (+8–13 điểm)
ontology TỰ DỰNG hiện nay → chưa có ích, có thể có hại nếu sai
→ nút thắt là DỰNG ontology chính xác, không phải DÙNG ontology
```

## Liên quan
- [[OntoSkills (biên dịch skill của agent thành ontology OWL 2)]]
- [[ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)]]
- [[UniDataAgent (agent câu hỏi ra báo cáo dựa trên ontology, China Unicom)]] — vẫn giữ chuyên gia duyệt ontology trước khi phát hành, phù hợp với kết luận trên.