# Sơ đồ vận hành — LLM-Wiki (運用ワークフロー図)

Vòng đời kiến thức: **capture → ingest → query → lint**. Mọi khâu trừ ingest đều **0 LLM**.

```mermaid
flowchart LR
    W[🌐 Web / file / commit] -->|sb capture| INBOX[(00_Inbox/<br/>RAW bất biến)]
    INBOX -->|sb wiki ingest<br/>★ LLM tổng hợp| WIKI[(_Wiki/<br/>trang concept<br/>liên kết chéo)]
    WIKI --> IDX[index.md<br/>catalog]
    WIKI --> LOG[log.md<br/>nhật ký]
    Q[❓ Câu hỏi] -->|sb wiki query<br/>index-first + hybrid| WIKI
    WIKI -->|trả lời + trích nguồn| A[💡 Đáp án]
    A -->|sb wiki save<br/>compounding| WIKI
    WIKI -->|sb wiki lint / measure<br/>0 LLM| H[🩺 Sức khoẻ:<br/>orphan/broken/<br/>stale/mâu thuẫn]
    H -.->|đề xuất nguồn mới| W
```

## Chi tiết từng khâu

| Khâu | Lệnh | LLM? | Kết quả |
|---|---|---|---|
| **Capture** | `sb capture url\|commit\|rss\|meeting` | ❌ | nguồn raw → `00_Inbox/` (bất biến) |
| **Ingest** | `sb wiki ingest --folder 00_Inbox` | ✅ | tổng hợp → trang `_Wiki/` + cập nhật index + log |
| **Query** | `sb wiki query "..."` | ❌* | đọc index → drill trang → đáp án + trích nguồn |
| **Save** | `sb wiki save "Tên" < body` | ❌ | đáp án giá trị → trang wiki mới (tích lũy) |
| **Lint** | `sb wiki lint` | ❌ | orphan · broken · stale · thiếu xref · mâu thuẫn |
| **Measure** | `sb wiki measure --report` | ❌ | tỷ lệ tái sử dụng + recall + latency |

\* Khâu *tìm* trong query là 0 LLM; chỉ việc *viết câu trả lời cuối* mới cần LLM (hoặc chính agent).

## Nguyên tắc (tham khảo Karpathy LLM-Wiki + cộng đồng)
- **Script tất định lo routing/đo lường; LLM chỉ lo synthesis** → rẻ, nhanh, ít lỗi.
- **Markdown + Git là nguồn sự thật duy nhất** → mọi index/cache đều dựng lại được.
- **Index-first** → nạp trang liên quan vào context, không quét cả wiki (tiết kiệm token).
- **Single-writer (LLM) + append-only log** → consistency rẻ, không cần DB.
