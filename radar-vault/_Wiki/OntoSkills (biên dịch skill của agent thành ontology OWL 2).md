---
aliases:
- OntoSkills
- mareasw/ontoskills
- OntoCore
- OntoMCP
- OntoStore
source_count: 1
sources:
- 2026-12-18_GitHub_-_mareaswontoskills_OWL_2_skill_c
status: draft
summary: Dự án MIT biên dịch SKILL.md thành ontology OWL 2 (kiểm SHACL) và thư mục
  tài liệu thành đồ thị claim có trích dẫn; agent truy vấn qua MCP, không gọi model
  lúc hỏi
tags:
- type/entity
type: entity
updated: '2026-12-18'
---

# OntoSkills (biên dịch skill của agent thành ontology OWL 2)

> 🔗 [github.com/mareasw/ontoskills](https://github.com/mareasw/ontoskills) · [ontoskills.sh](https://ontoskills.sh) · MIT · © 2026 MareaSW · kiến trúc neuro-symbolic
> Khái niệm nền: [[Ontology (bản đồ khái niệm cho máy) và các biến thể]]

## Vấn đề (theo README)
- LLM đọc skill và tài liệu **theo xác suất** → cùng câu hỏi, khác câu trả lời; chi phí token tăng theo độ dài văn bản.
- 50+ file skill hoặc cả thư mục tài liệu → tràn ngữ cảnh; model nhỏ không đọc nổi skill phức tạp.

**Giải pháp:** biên dịch **một lần** thành tri thức có cấu trúc, rồi **truy vấn chính xác** mỗi lần. Lúc hỏi **không gọi model** → kết quả tất định, có trích dẫn, 0 token.

## Hai loại đầu vào → hai loại sản phẩm

```
SKILL.md ────────────┐                         ┌─► OWL 2 ontology (nút tri thức có kiểu,
                     ├─► OntoCore (LLM+SHACL) ─┤    liên kết, SPARQL trên đồ thị trong RAM)
Thư mục tài liệu ────┘                         └─► CLAIM GRAPH: mỗi câu là 1 claim nguyên tử
                                                   + trích nguyên văn + vị trí (tài liệu, trang,
                                                   mục, URL), qua bộ kiểm tất định
                                │
                                ▼
                    OntoMCP (Rust, MCP server cục bộ) ◄──► Agent
```

| Thành phần | Ngôn ngữ | Vai trò |
|---|---|---|
| OntoCore | Python | trình biên dịch neuro-symbolic: SKILL.md → [[Ontology (bản đồ khái niệm cho máy) và các biến thể|OWL]] 2; tài liệu → claim graph |
| OntoMCP | Rust | MCP server: `skill`, `skill_query`, `graph`, `graph_query` cho skill; `documents_ask`, `documents_claim`, `documents_query` cho kho tài liệu |
| OntoStore | GitHub | kho skill có phiên bản |
| CLI | Node.js | `npx ontoskills install mcp --claude` |

**SHACL** là "người gác cổng" kiểm hình dạng ontology sinh ra.

## Kho tài liệu: luật chống bịa
- Trình biên dịch **không tự viết trích dẫn**: model chỉ trả về id đoạn, câu trích và vị trí được **chép từ văn bản đã cắt đoạn**.
- Bộ kiểm tất định soát nguyên văn, vị trí, trang, mục, con số; claim yếu hoặc không đạt **vẫn hiển thị kèm nhãn** chứ không bị giấu; lệnh `ask` chỉ trả lời bằng claim đã qua.
- Con số không có câu trích nào chứa → bị từ chối ngay khi dựng, ghi vào `rejected.jsonl`.
- Tìm kiếm: BM25 nhóm theo tài liệu; nếu có vector cục bộ thì trộn BM25 + MiniLM bằng reciprocal rank fusion, chạy offline.
- Hai tài liệu cho cùng chủ đề **số khác nhau** → báo "căng thẳng" kèm cả hai trích dẫn, không tự chọn bên thắng.

## Số đo (README tự báo cáo, chưa kiểm độc lập)
- Corpus demo 14 tài liệu / 556 trang với `deepseek-v4.1-flash`, 1 lần chạy: **5.680 claim**, 99,8% đạt bộ kiểm (10 yếu, 0 hỏng), chi phí **1,27 USD**.
- Truy hồi trên bộ 20 câu vàng khai báo trước: hybrid trúng 16/20, recall 0,658 (BM25 riêng 14/20); **ngưỡng đặt trước là 18/20 và 0,60 → tỉ lệ trúng vẫn chưa đạt**, README nói thẳng điều này.
- Có so sánh tầng truy hồi với GraphRAG, Nano-GraphRAG, RAPTOR và BM25 trên 279 tài liệu / 192 câu của EnterpriseRAG-Bench (chi tiết trong `benchmark/layer/README.md`).

## Mức độ trưởng thành
Dự án trẻ: ≈24 sao, 2 fork, 489 commit. Biên dịch skill riêng cần API key tương thích OpenAI; cài và truy vấn skill có sẵn thì không cần.

## Đặt cạnh các hệ khác
- [[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)]], [[ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)]]: ontology mô tả **dữ liệu / thiết bị**; OntoSkills mô tả **kỹ năng của agent** và **mệnh đề trong tài liệu**.
- OntoSkills theo chuẩn W3C đầy đủ ([[Ontology (bản đồ khái niệm cho máy) và các biến thể|OWL]] 2, SHACL, SPARQL), còn ISTO cố ý tránh sinh SPARQL lúc chạy.

## Liên quan
- [[UniDataAgent (agent câu hỏi ra báo cáo dựa trên ontology, China Unicom)]]