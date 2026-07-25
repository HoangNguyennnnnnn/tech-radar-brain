---
aliases:
- Error Book
- Sổ lỗi
- Constraint injection
- evolvability
source_count: 0
sources: []
status: evergreen
summary: Giữ sổ lỗi bền 7 loại; biến lỗi LẶP thành LUẬT nhét vào prompt ingest lần
  sau (constraint injection) → LLM ngừng lặp lỗi. Lõi 0 LLM.
tags:
- type/guide
- domain/dev
type: guide
updated: '2026-07-23'
---

# Tool — Error Book (tự sửa lỗi)

**Error Book** làm cho bộ não **càng chạy càng ít lỗi**. File: `errorbook.py`. Sổ lưu ở
`_Wiki/_meta/.error_book.jsonl`. Trang này giải thích **cơ chế "biến lỗi thành luật"** (constraint injection) —
điểm khác biệt với `lint` thường.

## 1. Khác gì `lint`?

| | `lint` | **Error Book** |
|---|---|---|
| Bản chất | phát hiện lỗi **một lần**, dry-run | **giữ sổ lỗi lâu dài** + biến lỗi lặp thành **luật** |
| Kết quả | in ra danh sách lỗi | *nhét luật vào prompt ingest lần sau* → LLM ngừng lặp |
| Trí nhớ | không nhớ giữa các lần | nhớ xuyên phiên (`.error_book.jsonl`) |

Trực giác: như học sinh giữ một **"sổ sửa lỗi sai"** — mỗi lần sai kiểu gì, ghi thành **câu nhắc**, và **đọc lại
câu nhắc trước khi làm bài lần sau** → bớt sai đúng kiểu đó.

## 2. Vòng đời: discover → constrain → inject → verify → close

```
discover      : dò lỗi cấu trúc HIỆN TẠI (0 LLM, tái dùng lint) → upsert vào sổ
                (lỗi tái xuất → mở lại + occurrences++; lỗi mới → thêm)
open_constraints: gom LUẬT của các category đang có lỗi MỞ
inject        : nhét các luật đó vào compile prompt của ingest lần sau
                (→ LLM tránh lặp đúng lỗi đó)
verify_close  : dò lại → lỗi mở không còn hiện diện → đóng (close)
```

## 3. Cơ chế "constraint injection" — vì sao hiệu quả

Không sửa tay trang, không phạt LLM — mà **thay đổi ĐỀ BÀI**: mỗi loại lỗi gắn sẵn một **luật ngôn ngữ tự nhiên**;
khi loại đó đang có lỗi mở, luật được **chèn thẳng vào prompt biên dịch**. Lần ingest sau, LLM đọc luật ngay trong
đề → không tái phạm. Đây **cùng một cơ chế "pin"** mà [[Tool — Ingest & WiCER|WiCER]] dùng để giữ fact: nhét ràng
buộc vào prompt thay vì sửa hậu kỳ.

## 4. Bảy loại lỗi (taxonomy) + luật đi kèm

| Loại | Gốc rễ (root cause) | Luật nhét vào prompt |
|---|---|---|
| `dangling_link` | ghi `\[\[X\]\]` mà chưa kiểm X tồn tại | chỉ link tới trang ĐÃ CÓ / entity đang tạo cùng lần |
| `incomplete_page` | thiếu frontmatter/aliases/summary | mỗi trang đủ type + summary; entity/concept có aliases đa ngữ |
| `malformed_ref` | trích nguồn sai định dạng / không truy được | trích `\[\[slug\|Nhãn\]\]` hoặc URL đã capture |
| `unseen_overwrite` | sửa trang KHÔNG liên quan nguồn đang nạp | chỉ tạo/sửa trang liên quan trực tiếp tới nguồn |
| `index_inconsistency` | `index.md` lệch file thực | *(sửa bằng code — [[Layer 1]], không cần luật)* |
| `unsupported_fact` | claim không có trong nguồn (bịa) | chỉ ghi fact CÓ trong nguồn; không suy diễn |
| `cross_page_contradiction` | trang liên quan mâu thuẫn mà không gắn cờ | gắn `> ⚠️ Mâu thuẫn:` thay vì ghi đè im lặng |

`discover` **tái dùng `lint`** để phát hiện (broken_links → dangling; missing_meta → incomplete; contradictions →
contradiction; untraceable_sources → malformed_ref) + kiểm `index.md` lệch đĩa. → **lõi 0 LLM**, chỉ tốn token
khi chính `ingest` chạy (lúc luật được inject).

## 5. Hai lớp sửa

- **[[Layer 1]] (`autofix`, 0 LLM, AN TOÀN):** `rebuild_index` (sửa `index_inconsistency`) rồi `verify_close`.
  **KHÔNG tự xoá dangling link** — một link treo có thể là *forward-link cố ý* (đánh dấu trang sẽ viết) → để người xử lý.
- **[[Layer 2]] (fact-check LLM, opt-in):** đối chiếu trang với nguồn, chỉ báo claim **chắc chắn bịa** (nghi ngờ thì
  coi là có căn cứ — precision-first, tránh báo oan).

## 6. Giới hạn & nguồn

- Chỉ bắt **lỗi cấu trúc phát hiện được bằng lint** + fact-check hạn chế; không bắt lỗi ngữ nghĩa tinh vi.
- **Nguồn (paper THẬT — đã ingest):** ý tưởng *evolvability / self-correcting agent memory* đến từ
  **"Retrieval as Reasoning: Self-Evolving Agent-Native Retrieval via [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]"**, arXiv **2605.25480** — paper CÓ
  THẬT, đã tải về `00_Inbox` và ingest. Mô tả trên bám **mã nguồn thật** (`_RULES`, `discover`, `open_constraints`,
  `verify_close`) + paper đó. Cơ chế *constraint injection* / *học từ lỗi* là kỹ thuật có thật (xem
  [[Tool — Ingest & WiCER|WiCER §8]]). *(Bản nháp trước gọi mã này "future-dated không truy được" — SAI, đã sửa.)*

## 7. Cách dùng
```bash
sb wiki errorbook          # discover → constrain → (báo) → verify → close
sb wiki errorbook --fix     # + Layer-1 autofix (rebuild index, an toàn)
```

## Liên quan
- [[Tool — Ingest & WiCER]] · [[Tool — Lint & Hygiene]] · [[Tool — Memory Evolution (tổng quan)]]
- [[Bản đồ — Kiến trúc kỹ thuật]]