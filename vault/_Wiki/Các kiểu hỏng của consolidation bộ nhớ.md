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
- Memory consolidation failure modes
- Misgrouping (memory)
- Destructive rewriting
summary: 'Ba cách LLM làm hỏng bộ nhớ khi gộp kinh nghiệm: phân nhóm sai, bài học
  khái quát quá đà gây nhiễu, overfit dòng ví dụ hẹp — và bước update nào gây hại
  nhất.'
---

# Các kiểu hỏng của consolidation bộ nhớ

Paper *Useful Memories Become Faulty When Continuously Updated by LLMs* (NeurIPS 2026) mổ xẻ **vì sao** bộ nhớ dạng bài học do LLM liên tục viết lại lại xấu dần (xem [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]), cả định lượng lẫn định tính, chủ yếu trên [[ARC-AGI Stream]] [Faulty Memories, arXiv 2605.12978](https://arxiv.org/abs/2605.12978).

## 1. Phân nhóm sai — trừu tượng hoá cưỡng bức phá vỡ phân đoạn đúng

Phân đoạn đúng (biết episode nào thuộc cùng nhóm *trước khi* trừu tượng hoá) là điều kiện tiên quyết: không thể rút bài học từ một tập episode bị gom sai. Model **có** năng lực này — được tự quản bộ nhớ thì cuối cùng nó hội tụ về một episodic store sạch phủ đủ **6** loại bài — nhưng cần thời gian: sau **71 bước (568 ví dụ)** mới nhận đủ cả 6 loại. Ở chế độ **Force** (phải consolidate mỗi bước, 8 ví dụ mới), model thường xuyên gộp episode của hai lớp bài khác nhau. Nút thắt không phải nhận ra cấu trúc lớp mà là **giữ được** cấu trúc đó qua bước trừu tượng hoá chéo episode.

## 2. Nhiễu (interference) — bài học khái quát quá đà

Mỗi lần trừu tượng hoá làm mượt và khái quát các mục sẵn có — giống việc ký ức sự kiện bị "ngữ nghĩa hoá" khi kể đi kể lại (Bartlett, 1932). Khi ranh giới các mảnh không rõ, việc này **xoá mất điều kiện áp dụng** của bài học, khiến nó trông như dùng được rộng rãi trong khi thực ra không. Ví dụ ALFWorld: Pick&Place và Pick-Clean-Place — bài học khái quát quá đà của loại này làm agent hiểu sai loại kia.

Trên chuỗi chuyển 15 tác vụ ScienceWorld: **Fresh** (chỉ chưng cất bộ nhớ trên tác vụ hiện tại) so với **Cumulative** (consolidate gộp từ tác vụ 1 tới t) — Cumulative về đích **thua 203 điểm**. LLM-judge gắn nhãn từng mục nhớ: Cumulative tích bài học khái quát quá đà nhanh gấp **~5 lần** và mục rác nhanh gấp **~20 lần** Fresh, khoảng cách tăng đều qua 15 tác vụ.

## 3. Overfit — dòng ví dụ quá hẹp

Ngược lại, khi liên tục cho model bài cùng một họ chiến lược qua nhiều vòng consolidate, bộ nhớ **overfit** vào chính các bài đã thấy: giữ ổn trên bài lặp nguyên văn nhưng sụp trên biến thể đơn giản cùng họ. Vòng trừu tượng hoá bám vào **quy luật bề mặt** thay vì chiến lược giải thật.

## Bước nào trong update gây hại?

Ba nguyên nhân tách được: (i) mất thông tin ngay lần trừu tượng hoá đầu, (ii) bản trừu tượng cũ trong ngữ cảnh làm lệch lần gộp sau (cross-update conditioning), (iii) **viết đè tại chỗ** bào mòn dần các mục. Cùng các batch, cùng thứ tự, chỉ hạn chế bước update được thấy/làm gì ([[GPT-5]].4, batch size 1, step 400):

| Biến thể | Bỏ đi so với mặc định | Acc. |
|---|---|---|
| Mặc định (viết đè tại chỗ) | — | 43.2 |
| (A) Chỉ nối thêm, thấy kho cũ | viết đè | 50.0 |
| (C) Thêm + xoá, không sửa tại chỗ | viết đè (giữ việc tỉa) | 64.0 |
| (B) Chỉ nối thêm, giấu kho cũ | viết đè + điều kiện hoá | 70.0 |
| Quỹ đạo thô (không consolidate) | mọi consolidation | 76.6 |

**Viết đè tại chỗ là thành phần gây hại nhất**; tỉa (xoá mà không viết lại) lại **có lợi**. Không biến thể nào đóng hết khoảng cách tới quỹ đạo thô, vì thông tin đã mất ngay lần trừu tượng hoá đầu tiên [Faulty Memories, arXiv 2605.12978](https://arxiv.org/abs/2605.12978).

Can thiệp ở cấp nội dung cũng xác nhận: bỏ **một** workflow (W8) khỏi bộ nhớ đã consolidate của WebShop làm tỉ lệ thành công **tăng**, vì W8 kéo agent vào vòng lặp `click[Next >]` thay vì `click[Buy Now]`.

## Liên quan
- [[Iterative Consolidation and Rollout Dynamics]]
- [[Agentic Memory and Consolidation Failure]]
- [[MemSkill]]
- [[Memory skill (kỹ năng bộ nhớ)]]
- [[EvoMemBench]]
- [[Sửa bộ nhớ khi bằng chứng mâu thuẫn (memory revision)]]
- [[Phân loại tiến hoá bộ nhớ agent (phạm vi × nội dung)]]
- [[Training-time correction (LLM)]]
- [[Mem0]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[ARC-AGI Stream]]
- [[Catastrophic Forgetting]]