# Workflow: Capture → Process → Link → Graph → Query

Luồng vận hành hằng ngày của Second Brain. Mỗi bước có công cụ và lệnh tương ứng.

```mermaid
flowchart LR
    A[Capture<br/>ghi nhanh vào 00_Inbox] --> B[Process<br/>cuối ngày: format + YAML]
    B --> C[Link<br/>sb link / Smart Connections]
    C --> D[Graph<br/>sb extract + graph build]
    D --> E[Query<br/>sb ask  •  GraphRAG]
    E -.->|tri thức cũ gợi ý note mới| A
```

| Bước | Việc làm | Công cụ / lệnh |
|---|---|---|
| **Capture** | Ghi ý tưởng/ghi chú thô, không ép format | Daily note (block `#capture`), thư mục `00_Inbox/` |
| **Process** | Cuối ngày: chuẩn hoá YAML, tách atomic note | Templater, `sb validate` |
| **Link** | Nối note mới với note liên quan | `sb link`, plugin Smart Connections |
| **Graph** | Trích triples → dựng PKG | `sb extract`, `sb graph build`, `sb graph communities` |
| **Query** | Hỏi-đáp đa-hop, truy vết nguồn | `sb ask "..."` (GraphRAG local + global) |

Vòng lặp khép kín: kết quả Query làm lộ ra tri thức cũ, gợi ý cho lần Capture tiếp theo → tăng **tỷ lệ tái sử dụng kiến thức** (chỉ số Phase 4).
