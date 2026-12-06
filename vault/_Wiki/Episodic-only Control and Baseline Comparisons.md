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
- Episodic-only Memory
- Trajectory Log Baselines
summary: Trang trình bày phương pháp episodic-only control và so sánh baseline đính
  kèm raw rollouts so với lesson-style consolidators.
---

# Episodic-only Control and Baseline Comparisons

Trang wiki này trình bày phương pháp kiểm soát chỉ dùng bộ nhớ tình tiết (Episodic-only Control) cùng các so sánh baseline, phân tích hiệu quả của việc đính kèm các bản ghi thô (raw rollouts) và nhật ký quỹ đạo (trajectory logs) so với các bộ hợp nhất dạng bài học (lesson-style consolidators) trên các môi trường như WebShop, ALFWorld và AppWorld.

## Tổng quan về Kiểm soát chỉ dùng Bộ nhớ Tình tiết

Phương pháp kiểm soát chỉ dùng bộ nhớ tình tiết (Episodic-only Control) thông qua việc đính kèm các bản ghi thô (*raw rollouts*) vào ngữ cảnh cho thấy hiệu quả cạnh tranh trực tiếp với các bộ hợp nhất dạng bài học (*lesson-style consolidators*) ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_0}. Bộ nhớ chỉ chứa tập phim (*episodic-only memory*) có khả năng cạnh tranh này trên các nền tảng WebShop, ALFWorld và AppWorld ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_3}. Ngược lại, bộ nhớ trừu tượng (*abstracted memory*) thường không thể vượt trội đáng kể so với việc học trực tiếp trong ngữ cảnh (*in-context learning*) từ các nhật ký quỹ đạo (*trajectory logs*) ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_3}.

## Kết quả Hiệu năng trên AppWorld và ALFWorld

Dưới đây là tổng hợp kết quả thực nghiệm trên AppWorld (tính theo chỉ số TGC%) và ALFWorld (tính theo Task Success %) cho các backbone mô hình khác nhau.

### AppWorld (TGC%)

| Backbone | NoMem | All | FS=64 | FS=32 | FS=16 | Incr. Keep | One-Pass Keep | $ACE_{GT}$ | ACE | AWM | DC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Qwen3.5-27B** | $66$ | $73$ | $66$ | $65$ | $68$ | $69$ | $69$ | $76$ | $65$ | $68$ | $68$ |
| **GPT-5-Mini** | $14$ | $23$ | $15$ | $20$ | $16$ | $15$ | $19$ | $10$ | $13$ | $19$ | $8$ |
| **GPT-5.4-Mini** | $52$ | $59$ | $58$ | $58$ | $54$ | $64$ | $57$ | $57$ | $52$ | $52$ | $52$ |
| **Claude-Haiku-4.5** | $68$ | $66$ | $69$ | $69$ | $70$ | $70$ | $59$ | $60$ | $74$ | $68$ | $64$ |

*(Nguồn số liệu: AppWorld TGC% cho Qwen3.5-27B ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_3}, [[GPT-5]]-Mini ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_3}, GPT-5.4-Mini ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_3}, và Claude-Haiku-4.5 ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_3}).*

### ALFWorld (Task Success %)

| Backbone | NoMem | All | FS=64 | FS=32 | FS=16 | Incr. Keep | One-Pass Keep | $ACE_{GT}$ | ACE | AWM | DC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **GPT-5.4-Mini** | $54$ | $90$ | $92$ | $81$ | $77$ | $85$ | $81$ | $85$ | $79$ | $65$ | $58$ |
| **GPT-5-Mini** | $52$ | $81$ | $81$ | $77$ | $67$ | $75$ | $65$ | $56$ | $60$ | $48$ | $50$ |
| **Claude-Haiku-4.5** | $79$ | $92$ | $85$ | $77$ | $73$ | $79$ | $90$ | $83$ | $73$ | $81$ | $81$ |

*(Nguồn số liệu: ALFWorld Task Success % cho GPT-5.4-Mini ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_3}, GPT-5-Mini ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_3}, và Claude-Haiku-4.5 ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_3}).*

Bên cạnh đó, trong Table 21 về ALFWorld task success (%) kèm độ lệch chuẩn:
- Với backbone **GPT-5.4-Mini**: NoMem đạt $51.56{\pm}6.67$, All đạt $91.07{\pm}1.02$, FS=64 đạt $88.99{\pm}3.12$, FS=32 đạt $82.74{\pm}3.12$, FS=16 đạt $76.79{\pm}4.07$, Incr. Keep đạt $81.85{\pm}5.86$, One-Pass Keep đạt $82.74{\pm}2.32$, ACE đạt $75.30{\pm}2.80$, AWM đạt $69.05{\pm}5.30$, và DC đạt $57.14{\pm}6.12$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_20}.
- Với backbone **GPT-5-Mini**: NoMem đạt $50.52{\pm}3.56$, All đạt $81.85{\pm}2.61$, FS=64 đạt $79.76{\pm}1.02$, FS=32 đạt $74.70{\pm}2.23$, FS=16 đạt $69.05{\pm}3.05$, Incr. Keep đạt $75.89{\pm}3.78$, One-Pass Keep đạt $62.50{\pm}2.95$, ACE đạt $60.42{\pm}6.25$, AWM đạt $46.43{\pm}5.20$, và DC đạt $48.21{\pm}1.87$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_20}.

## WebShop Trajectory Log như một Baseline Mạnh

Theo Table 6 về *Trajectory Log as a Strong Baseline* trong môi trường WebShop, các biến thể ghi nhận giá trị cụ thể như sau:
- **GPT-5.4-Mini**: NoMem có giá trị $18$, All có giá trị $47$, 64 có giá trị $44$, 32 có giá trị $49$, 16 có giá trị $51$, Incr. Keep có giá trị $40$, One-Pass Keep có giá trị $41$, ACE có giá trị $00$, AWM có giá trị $23$, DC có giá trị $03$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_5}.
- **GPT-5-Mini**: NoMem có giá trị $39$, All có giá trị $53$, 64 có giá trị $41$, 32 có giá trị $63$, 16 có giá trị $49$, Incr. Keep có giá trị $49$, One-Pass Keep có giá trị $50$, AWM có giá trị $59$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_5}.
- **Claude-Haiku-4.5**: NoMem có giá trị $19$, All có giá trị $59$, 64 có giá trị $63$, 32 có giá trị $55$, 16 có giá trị $49$, Incr. Keep có giá trị $54$, One-Pass Keep có giá trị $54$, AWM có giá trị $32$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_5}.

## Phân tích Mức Sụt Giảm của các Hệ thống Khác (Table 27)

Theo Table 27, mức sụt giảm của các phương pháp khác nhau trên các môi trường được ghi nhận như sau:
- **LangMem**: AppWorld GPT-5.4-mini $14$, AppWorld Sonnet 5 $10$, WebShop GPT-5.4-mini $21.1$, WebShop Sonnet 5 $0$, SciWorld GPT-5.4-mini (succ. / rew.) $20 / 28.9$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_21}.
- **[[Mem0]]**: AppWorld GPT-5.4-mini $6$, AppWorld Sonnet 5 $20$, WebShop GPT-5.4-mini $9.0$, WebShop Sonnet 5 $2.6$, SciWorld GPT-5.4-mini (succ. / rew.) $10 / 19.6$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_21}.
- **ProPlay**: AppWorld GPT-5.4-mini $24$, AppWorld Sonnet 5 $6$, WebShop GPT-5.4-mini $9.6$, WebShop Sonnet 5 $0.6$, SciWorld GPT-5.4-mini (succ. / rew.) $0 / 0$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_21}.
- **ACE**: AppWorld GPT-5.4-mini $50$, AppWorld Sonnet 5 $10$, WebShop GPT-5.4-mini $17.6$, WebShop Sonnet 5 $7.6$, SciWorld GPT-5.4-mini (succ. / rew.) $6 / 7.9$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_21}.
- **AWM**: AppWorld GPT-5.4-mini $14$, AppWorld Sonnet 5 $4$, WebShop GPT-5.4-mini $6.4$, WebShop Sonnet 5 $3.3$, SciWorld GPT-5.4-mini (succ. / rew.) $6 / 13.6$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_21}.
- **Letta**: AppWorld GPT-5.4-mini $12$, AppWorld Sonnet 5 $12$, WebShop GPT-5.4-mini $8.5$, WebShop Sonnet 5 $0.9$, SciWorld GPT-5.4-mini (succ. / rew.) $14 / 20.1$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_21}.
- **Dynamic Cheatsheet**: AppWorld GPT-5.4-mini $20$, AppWorld Sonnet 5 $14$, WebShop GPT-5.4-mini $16.0$, WebShop Sonnet 5 $5.0$, SciWorld GPT-5.4-mini $\dagger$ ^{ref:00_Inbox/2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_.md#chunk_21}.

## Liên quan
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]