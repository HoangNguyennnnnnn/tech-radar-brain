---
aliases:
- Ontology
- ontology
- bản thể học
- Semantic layer
- Taxonomy
- OWL
- SKOS
- Ontology cho agent
source_count: 1
sources:
- 2026-12-18_Ontology_và_các_biến_thể_ghi_chú_tổng_hợ
status: draft
summary: Ontology là gì, khác taxonomy / knowledge graph / semantic layer / context
  layer ra sao, chuẩn OWL-RDF-SKOS-SHACL, và vì sao agent LLM cần nó
tags:
- type/concept
type: concept
updated: '2026-12-18'
---

# Ontology (bản đồ khái niệm cho máy) và các biến thể

## 1. Ontology là gì — nói đơn giản

Hãy tưởng tượng một nhân viên mới vào công ty. Họ đọc được bảng dữ liệu, nhưng không biết:
- "khách hàng" trong bảng A có phải cùng là "khách hàng" trong bảng B không,
- "doanh thu thuần" tính thế nào, trừ những gì,
- bảng nào nối với bảng nào qua cột nào.

**Ontology là tờ "từ điển + bản đồ" viết ra cho máy đọc**, trả lời ba câu hỏi:

```
① CÓ NHỮNG LOẠI SỰ VẬT NÀO?        Khách hàng, Đơn hàng, Sản phẩm, Cửa hàng ...
② CHÚNG LIÊN QUAN THẾ NÀO?          Khách hàng —đặt→ Đơn hàng —chứa→ Sản phẩm
③ LUẬT / RÀNG BUỘC LÀ GÌ?           Mỗi Đơn hàng có đúng 1 Khách hàng; giá ≥ 0 ...
```

Nguồn mô tả ontology là thứ định nghĩa **ý nghĩa và liên kết logic giữa các thực thể** (loại thực thể, quan hệ có kiểu, thuộc tính, ràng buộc), đủ chặt để **máy suy luận** được — khác với một danh sách nhãn đơn thuần (Neo4j, Atlan — xem ghi chú nguồn).

> Từ "ontology" gốc triết học là "bản thể học" (môn hỏi *cái gì tồn tại*). Trong tin học, nghĩa thu hẹp lại thành mô hình khái niệm hình thức của một lĩnh vực (kiến thức nền, không từ nguồn).

## 2. Ontology và "họ hàng" của nó

```
  ĐƠN GIẢN ─────────────────────────────────────────────────► BIỂU ĐẠT MẠNH
  
  Danh mục    Taxonomy        Thesaurus       Ontology            Ontology + dữ liệu
  từ khoá     (cây cha–con)   (đồng nghĩa,    (loại, quan hệ có    = Knowledge graph /
                              liên quan)      kiểu, ràng buộc,      knowledge base
                                              suy luận)
```

| Khái niệm | Trả lời câu hỏi | Ví dụ | Chuẩn hay dùng |
|---|---|---|---|
| **Taxonomy** | "Cái này thuộc nhóm nào?" — chỉ cần quan hệ **cha–con** (is-a) | Táo ⊂ Trái cây ⊂ Thực phẩm | SKOS |
| **Ontology** | "Cái này LÀ GÌ, nối với cái gì, theo luật nào?" | Khách hàng *đặt* Đơn hàng; Đơn hàng *có đúng 1* Khách hàng | RDFS + OWL |
| **Knowledge graph** | "Cụ thể ai nối với ai?" — đồ thị nút–cạnh chứa **dữ liệu thật** (instance) | Nguyễn A —đặt→ Đơn #1024 | RDF hoặc property graph (Neo4j) |
| **Semantic layer** | "Metric này **tính** thế nào?" — chuẩn hoá cách tính số liệu cho BI | Doanh thu thuần = tổng tiền − hoàn − giảm giá | dbt, Power BI semantic model… |
| **Context layer** | "Agent lúc chạy cần biết gì?" — gộp ontology, semantic, metadata, lineage cho agent dùng | — | khái niệm sản phẩm (Atlan, Fabric…) |

Các điểm phân biệt quan trọng (theo ghi chú nguồn):
- **Ontology là schema, knowledge graph là dữ liệu theo schema đó.** Ontology quy định loại nút/cạnh nào được phép; knowledge graph chứa các nút/cạnh cụ thể. Noy & McGuinness gọi *ontology + instance = knowledge base* — chính là ý tưởng của knowledge graph ngày nay.
- **Semantic layer ≠ ontology.** Semantic layer lo *cách tính* metric; ontology lo *sự vật là gì và liên quan ra sao*. Hai thứ bổ sung nhau, không thay nhau. Ranh giới đang mờ đi: Microsoft Fabric IQ sinh được ontology từ semantic model Power BI.
- **Taxonomy vẫn có ích với LLM.** Nhãn, nhãn thay thế, ghi chú trong taxonomy SKOS là phần chữ mà tầng retrieval của LLM dùng tốt; cấu trúc OWL thì phục vụ suy luận chặt.

## 3. Các biến thể của ontology

### 3a. Theo độ tổng quát

```
        ┌───────────────────────────────┐
        │ UPPER ontology (tầng trên)     │  phạm trù nền: vật thể, quá trình, thời gian…
        │ BFO, DOLCE                     │
        ├───────────────────────────────┤
        │ DOMAIN ontology (lĩnh vực)     │  tài chính: FIBO · toà nhà: Brick
        │                                │  cảm biến: SSN/SOSA · doanh nghiệp: TOVE
        ├───────────────────────────────┤
        │ APPLICATION / TASK ontology    │  riêng 1 công ty / 1 bài toán
        │ (vd ontology của AgentOnto,     │  (metric, bảng, cột, join của CÔNG TY ĐÓ)
        │  UniDataAgent)                 │
        └───────────────────────────────┘
```

- BFO, DOLCE: ontology tầng trên cung cấp phạm trù nền để các ontology lĩnh vực căn theo.
- Ontology doanh nghiệp có lịch sử dài: TOVE (1996), FIBO cho tài chính (EDM Council). Chúng được thiết kế cho **tích hợp dữ liệu**, không phải để **ràng buộc hành vi agent AI** — khoảng trống mà các hệ agent 2026 nhắm tới.
- Công nghiệp/toà nhà có Brick, SSN/SOSA, OPC UA, Asset Administration Shell — xem [[ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)]].

### 3b. Theo cách biểu diễn kỹ thuật

| Dạng | Đặc điểm |
|---|---|
| **RDF / RDFS / OWL 2** (W3C) | Bộ ba *chủ ngữ – vị ngữ – tân ngữ*; OWL 2 là W3C Recommendation (bản 2: 11/12/2012), hỗ trợ suy luận logic mô tả. Truy vấn bằng **SPARQL** |
| **SHACL** (W3C, 20/07/2017) | Không phải ontology mà là **luật kiểm tra** đồ thị RDF có thoả điều kiện không — "người gác cổng" |
| **SKOS** | Nhẹ hơn, cho taxonomy/thesaurus |
| **Property graph** (Neo4j…) | Linh hoạt hơn RDF, ontology thường ngầm trong schema, truy vấn bằng Cypher |
| **Ontology "thực dụng" trong DB / YAML / JSON** | Không dùng chuẩn W3C; lưu thực thể, metric, ánh xạ bảng–cột thành cấu trúc riêng để agent tra ([[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)|AgentOnto]], [[UniDataAgent (agent câu hỏi ra báo cáo dựa trên ontology, China Unicom)|UniDataAgent]], ISTO đều theo hướng này — ISTO nói rõ tránh sinh SPARQL/Cypher lúc chạy) |

### 3c. Theo vai trò trong hệ agent LLM (2026)

```
 ONTOLOGY LÀM NGỮ CẢNH          ONTOLOGY LÀM LUẬT KIỂM TRA        ONTOLOGY LÀ THỨ TỰ TIẾN HOÁ
 (nhét vào prompt)              (kế hoạch phải khớp mới chạy)     (sửa theo phản hồi, có kiểm)
        │                               │                                │
   dễ làm nhưng LLM vẫn          AgentOnto, UniDataAgent           AgentOnto (update có
   có thể phớt lờ → lỗi          ("ontology contract"),            correction + retention
   âm thầm cao                   ISTO (asset + thời gian           check), OntologyBench T3
                                 bắt buộc ở mỗi bước)
```

Ngoài ra có hướng **biên dịch kỹ năng / tài liệu của agent thành ontology** để truy vấn chính xác thay vì đọc lại file dài — xem [[OntoSkills (biên dịch skill của agent thành ontology OWL 2)]].

## 4. Vì sao agent LLM cần ontology

```
Câu hỏi: "Doanh thu thuần quý 3 theo vùng?"

KHÔNG ontology:                       CÓ ontology:
LLM đoán bảng nào, cột nào,           "doanh thu thuần" → định nghĩa M
tự bịa công thức, join sai            → bảng/cột/join G → kiểm kế hoạch
→ ra MỘT CON SỐ trông rất hợp lý      → chạy → hoặc hỏi lại / báo không làm được
  nhưng sai (lỗi âm thầm)
```

- Doanh nghiệp có tri thức **rải rác** (DB, tài liệu, bài mẫu, đầu người); ontology gom lại thành một chỗ có cấu trúc.
- Giúp agent **từ chối đúng lúc**: kế hoạch không khớp ontology → không chạy.
- Giúp **giữ ngữ cảnh qua nhiều bước / nhiều agent** (đúng thiết bị, đúng khoảng thời gian).
- Giúp **học từ phản hồi có kiểm soát**: sửa một mục ontology thay vì "nhớ mơ hồ".

**Nhưng cẩn thận:** [[OntologyBench (benchmark dựng, dùng và sửa ontology cho dữ liệu doanh nghiệp)]] cho thấy ontology **sai** còn hại hơn không có — ontology chất lượng thấp làm agent mạnh trả lời tệ đi, và ontology tự dựng hiện chưa mang lại lợi ích có ý nghĩa thống kê.

## 5. Các hệ thống cùng hướng trong vault

| Hệ thống | Bài toán | Điểm nổi bật |
|---|---|---|
| [[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)]] | Hỏi–đáp phân tích dữ liệu doanh nghiệp | Ontology = luật kiểm kế hoạch; sửa theo phản hồi có kiểm |
| [[UniDataAgent (agent câu hỏi ra báo cáo dựa trên ontology, China Unicom)]] | Từ câu hỏi ra báo cáo quản trị | Tách dựng ontology offline / chạy online qua "[[UniDataAgent (agent câu hỏi ra báo cáo dựa trên ontology, China Unicom)|ontology contract]]" |
| [[ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)]] | Chẩn đoán thiết bị nhà máy | Ontology không gian–thời gian, giữ đúng thiết bị + khoảng thời gian |
| [[OntologyBench (benchmark dựng, dùng và sửa ontology cho dữ liệu doanh nghiệp)]] | Đo cả vòng dựng–dùng–sửa | Ontology tốt giúp 8–13 điểm; tự dựng chưa giúp |
| [[OntoSkills (biên dịch skill của agent thành ontology OWL 2)]] | Skill và tài liệu của agent | SKILL.md → OWL 2; tài liệu → claim graph có trích dẫn |