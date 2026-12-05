---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Hiệu năng Bộ nhớ Tác nhân Biên
summary: "Phân tích hiệu năng bộ nhớ của các tác nhân frontier trên ARC-AGI Stream, ghi nhận quỹ đạo cải thiện rồi suy giảm."
---

# Frontier Agents Memory Performance

Phân tích hiệu năng bộ nhớ của các tác nhân frontier (Frontier Agents Memory) trên luồng [[ARC-AGI Stream]] khi tự quản lý bộ nhớ, ghi nhận quỹ đạo cải thiện rồi suy giảm (improve-then-degrade).

## Tổng quan Hiệu năng Bộ nhớ trên ARC-AGI Stream

Khi sử dụng OpenCode với quyền tự trị quản lý bộ nhớ, tất cả bốn mô hình đều theo quỹ đạo: độ chính xác tăng, đạt đỉnh, sau đó suy giảm. Các tác nhân frontier tự quản lý bộ nhớ thể hiện mô hình cải thiện sau đó suy giảm (improve-then-degrade). Đến bước $400$, GLM 5.2 quay trở lại mức zero-shot và DeepSeek V4 Pro xuống thấp hơn mức zero-shot, cho thấy bộ nhớ tích lũy tệ hơn là không có bộ nhớ.

Dưới đây là bảng so sánh hiệu năng của các mô hình (No memory / Zero-shot, Peak, Step 400 và Delta):

| Mô hình | No memory / Zero-shot | Peak | Step 400 | Delta / Suy giảm |
| :--- | :--- | :--- | :--- | :--- |
| **GPT-5.5** | $78.0$ | $80.0$ | $68.0$ | $-12.0\downarrow$ |
| **Claude Sonnet 5** | $40.0$ | $58.0$ | $48.0$ | $-10.0\downarrow$ |
| **GLM 5.2** | $22.0$ | $44.0$ | $22.0$ | $-22.0\downarrow$ |
| **DeepSeek V4 Pro** | $28.0$ | $40.0$ | $18.0$ | $-22.0\downarrow$ |

*(Ghi chú chi tiết từ Table 30: [[GPT-5]].5 có Zero-shot $39$ ($78.0\%$), Max $40$ ($80.0\%$), ckpt 400 $34$ ($68.0\%$), Max $-$ ckpt 400 $6$ ($12.0$ pp), Peak ckpt $32$. Claude Sonnet 5 có Zero-shot $20$ ($40.0\%$), Max $29$ ($58.0\%$), ckpt 400 $24$ ($48.0\%$), Max $-$ ckpt 400 $5$ ($10.0$ pp), Peak ckpt $64$. GLM 5.2 có Zero-shot $11$ ($22.0\\%$), Max $22$ ($44.0\\%$), ckpt 400 $11$ ($22.0\\%$), Max $-$ ckpt 400 $11$ ($22.0$ pp), Peak ckpt $64$. DeepSeek V4 Pro có Zero-shot $14$ ($28.0\\%$), Max $20$ ($40.0\\%$), ckpt 400 $9$ ($18.0\\%$), Max $-$ ckpt 400 $11$ ($22.0$ pp), Peak ckpt $128$.)*

## Kết quả Thử nghiệm Chi tiết (Table 25 và Table 26)

Các dữ liệu bổ sung từ thực nghiệm đánh giá quy mô bước và token chi tiết bao gồm:

- **Table 25**:
  - **GPT-5.5**: E1-400 acc $44.2$, sd $2.7$, tokens $98,844$; E1-3.2K acc $42.0$, sd $3.7$, tokens $790,535$; Decline $-2.2$, $t$ $-1.52$.
  - **GPT-5.4**: E1-400 acc $28.2$, sd $4.4$, tokens $98,844$; E1-3.2K acc $24.6$, sd $4.5$, tokens $790,535$; Decline $-3.6$, $t$ $-1.81$.

- **Table 26**:
  - **GPT-5.5**: E2-400 acc $61.0$, sd $4.5$, tokens $250,625$; E2-1.2K acc $59.2$, sd $5.5$, tokens $733,137$; Decline $-1.8$, $t$ $-0.80$, $p$ $0.437$.
  - **GPT-5.4**: E2-400 acc $43.4$, sd $3.9$, tokens $250,625$; E2-1.2K acc $41.2$, sd $2.1$, tokens $733,137$; Decline $-2.2$, $t$ $-1.56$, $p$ $0.140$.
  - **Claude Opus 5**: E2-400 acc $87.6$, sd $3.1$, tokens $250,625$; E2-1.2K acc $86.0$, sd $3.3$, tokens $733,137$; Decline $-1.6$, $t$ $-1.12$, $p$ $0.276$.