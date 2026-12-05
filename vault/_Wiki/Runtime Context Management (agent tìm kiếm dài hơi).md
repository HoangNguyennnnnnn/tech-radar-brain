---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260505242_Beyond_Semantic_Similarity_Ret
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Tool-result truncation
- History compaction
- Quản lý ngữ cảnh lúc chạy
summary: Ba cơ chế giữ ngữ cảnh cho agent tìm kiếm nhiều lượt — cắt kết quả tool,
  compaction 0-LLM, tóm tắt — và vì sao nén mạnh hơn không luôn tốt hơn.
---

# Runtime Context Management (agent tìm kiếm dài hơi)

Agent tìm kiếm nhiều lượt (vd [[Direct Corpus Interaction (DCI)]]) gọi `grep`/`rg` lặp lại có thể trả rất nhiều dòng khớp, và mở file hay trích ngữ cảnh xung quanh làm lộ những đoạn văn dài. Qua một quỹ đạo dài, quan sát dồn lại nhanh và vượt cửa sổ ngữ cảnh hữu hạn của model. Runtime phải cân hai nhu cầu ngược nhau: (1) **giữ** bằng chứng và ràng buộc trung gian cho suy luận về sau, (2) **nhường chỗ** cho quan sát mới khi cuộc tìm kiếm tiếp diễn [DCI, arXiv 2605.05242](https://arxiv.org/abs/2605.05242).

## Ba cơ chế

- **Truncation (cắt kết quả tool)** — giới hạn chữ của mỗi lời gọi công cụ trước khi đưa lại vào ngữ cảnh làm việc: vẫn giữ dấu vết rằng quan sát đã xảy ra nhưng hạn chế độ dài mỗi lượt.
- **Compaction (0 LLM, trong bộ nhớ)** — khi tổng output công cụ tích luỹ vượt ngưỡng, xoá nội dung các lượt tool cũ, thay bằng placeholder ngắn **giữ nguyên cấu trúc lời gọi**.
- **Summarization** — can thiệp mạnh hơn: dưới áp lực ngữ cảnh thêm nữa, thay lịch sử đã compaction bằng một bản tóm tắt do model sinh, giữ nguyên phần ngữ cảnh gần nhất.

## Năm mức chính sách

| Mức | Truncation | Compaction | Summarization |
|---|---|---|---|
| L0 | ✗ | ✗ | ✗ |
| L1 | ✓ (tối đa 50K ký tự) | ✗ | ✗ |
| L2 | ✓ (tối đa 20K ký tự) | ✗ | ✗ |
| L3 | ✓ (tối đa 20K ký tự) | ✓ | ✗ |
| L4 | ✓ (tối đa 20K ký tự) | ✓ | ✓ |

Chi tiết: L3 kích hoạt compaction khi output tool tích luỹ vượt **240,000** ký tự, compaction mọi lượt trừ **12** lượt gần nhất. L4 thêm summarization sau compaction: nếu số token ước tính vẫn vượt ngưỡng thì thay lịch sử đã compaction bằng bản tóm tắt, giữ **20,000** token gần nhất, và ngừng thử tóm tắt sau **3** lần thất bại liên tiếp trong một phiên. Các chính sách này **không đổi giao diện truy hồi** — chỉ đổi lượng bằng chứng sống sót trong ngữ cảnh làm việc.

## Kết quả: có "điểm ngọt", không đơn điệu

DCI-Agent-Lite ([[GPT-5]].4 nano), 100 câu [[BrowseComp-Plus]] ngẫu nhiên; *Retained cov.* = tỉ lệ tài liệu gold còn nằm trong trạng thái hội thoại cuối:

| Mức | Tool TB | Độ trễ (s) | Chi phí/câu ($) | Retained cov. | Acc. |
|---|---|---|---|---|---|
| L0 | 28.54 | 2226.22 | 0.0716 | 26.9 | 72 |
| L1 | 29.00 | 1819.78 | 0.0720 | 31.3 (+4.4) | 75 (+3) |
| L2 | 29.95 | 4412.73 | 0.0590 | 27.2 (+0.3) | 69 (−3) |
| L3 | 36.89 | 8711.81 | 0.1109 | 27.0 (+0.1) | **77 (+5)** |
| L4 | 35.35 | 4531.11 | 0.1021 | 28.0 (+1.1) | 73 (+1) |

L1 nhanh nhất và giữ nhiều bằng chứng gold nhất ở trạng thái cuối (31.3), vậy mà **L3 đúng nhiều nhất** (77) với retained coverage thấp hơn (27.0): **giữ nhiều chữ nguyên văn hơn không đồng nghĩa giữ đúng trạng thái làm việc** cho việc tìm tiếp. L2 rẻ nhất nhưng tệ nhất (69); L4 lại giảm sau đỉnh L3 [DCI, arXiv 2605.05242](https://arxiv.org/abs/2605.05242).

Kết luận của paper: chính sách **quên có chọn lọc** giúp duy trì việc sửa giả thuyết nhiều bước; nén quá yếu để ngữ cảnh trôi dạt, nén quá thô thì bỏ mất cấu trúc trung gian hữu ích.

> [!note] Liên hệ trong hệ này (không từ nguồn)
> Đường đọc MCP của Second Brain cũng là một dạng truncation: `wiki_read` trả thân dài theo lát ≤30.000 ký tự kèm `next_offset`, và truy hồi có ngân sách 12.000 ký tự thân trang mỗi câu (trang đầu nguyên văn, trang sau chỉ còn thẻ). Xem thêm [[Context Bottleneck]].

## Liên quan
- [[Compaction agent]]
- [[Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)]]
- [[LLM Agent and Tool Integration in LCLM]]
- [[Long-Context Language Model Inference]]
- [[Đánh giá Điểm chuẩn và Trường hợp Sử dụng của Nén Ngữ cảnh]]
- [[Direct Corpus Interaction (DCI)]]
- [[Coverage và Localization (đánh giá quỹ đạo truy hồi)]]
- [[Context Bottleneck]]