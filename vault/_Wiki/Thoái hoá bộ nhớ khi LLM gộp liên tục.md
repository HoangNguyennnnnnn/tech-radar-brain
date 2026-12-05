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
- Useful Memories Become Faulty
- Faulty memory consolidation
- Memory consolidation degradation
summary: Bộ nhớ dạng bài học do LLM liên tục viết lại từ kinh nghiệm tăng rồi tụt,
  có khi dưới mức không nhớ gì; lỗi ở bước consolidation, không ở kinh nghiệm (NeurIPS
  2026).
---

# Thoái hoá bộ nhớ khi LLM gộp liên tục

Học từ kinh nghiệm cần hai dạng bộ nhớ bổ trợ nhau: **vết episode** (quỹ đạo thô — chuyện gì đã xảy ra) và **bản trừu tượng đã consolidate** (bài học kiểu schema chưng cất qua nhiều episode). Các hệ agentic-memory gần đây theo đuổi dạng thứ hai: một LLM viết lại các quỹ đạo cũ thành **ngân hàng bộ nhớ văn bản** và **liên tục cập nhật** nó với tương tác mới, hứa hẹn agent tự cải thiện mà không cần cập nhật tham số. Paper *Useful Memories Become Faulty When Continuously Updated by LLMs* (Dylan Zhang, Yanshan Lin, Zhengkun Wu, Yihang Sun, Bingxuan Li, Dianqi Li, Hao Peng — NeurIPS 2026) cho thấy những bộ nhớ consolidate như vậy **thường hỏng, kể cả khi rút ra từ kinh nghiệm hữu ích** [Faulty Memories, arXiv 2605.12978](https://arxiv.org/abs/2605.12978).

## Phát hiện chính

1. **Lợi ích không đơn điệu theo số lần cập nhật.** Bắt đầu từ bộ nhớ rỗng, lợi ích tăng sớm rồi **rơi xuống dưới mức không bộ nhớ** khi cập nhật dồn lại. ScienceWorld (batch 4 quỹ đạo): đỉnh quanh bước 20 rồi giảm tới bước 100 với mọi kích thước bộ nhớ. WebShop: AWM từ **0.64** ở 8 ví dụ xuống **0.20** ở 128 ví dụ, trong khi không bộ nhớ là **0.20** — tăng quy mô bộ nhớ cuối cùng xoá sạch lợi ích của chính nó.
2. **Bộ nhớ tốt không phải điểm cố định.** Consolidate ALFWorld bằng [[GPT-5]].4 (model mạnh nhất được thử), rồi cập nhật tiếp bằng GPT-5-nano trên cùng tập quỹ đạo: lợi ích giảm với cả ba solver Qwen3.5-{27B, 9B, 4B}, có lúc tụt mạnh giữa hai lần đo liền nhau.
3. **Agent thoái lui trên chính bài đã giải được.** GPT-5.4 giải **100%** một lát 19 bài khi không có bộ nhớ; cho các bài đó đi qua vòng consolidation — với lời giải gold ở mọi bước — còn **54%**. Chi tiết và bảng lặp 10 lần ở [[ARC-AGI Stream]].
4. **Streaming thua làm một lần.** Consolidate theo dòng (Stream) thua chưng cất nguyên cả tập một lần (Pool) **17–38** điểm; trong một thí nghiệm, Static giữ mức trần sau $R=10$ và $R=50$ vòng làm mới, còn Stream rơi xuống **52.6%** ở vòng 10. Gộp theo từng họ tác vụ tốt hơn gộp lẫn; batch hỗn hợp nhiều loại tác vụ làm bộ nhớ xói nhanh hơn batch một loại.

Diễn giải của paper: bản trừu tượng sớm **neo** các lần viết lại sau, lỗi được tái dùng làm ngữ cảnh cho lần consolidate tiếp theo, nên **sai sót nhỏ cộng dồn** thành bộ nhớ méo dần. Mà vòng học liên tục đúng là chế độ này: bộ nhớ bị cập nhật lặp lại khi có kinh nghiệm mới, thay vì nhìn toàn bộ tập tương tác một lần.

## Không riêng một phương pháp hay một model

- **Bảy framework bộ nhớ đã công bố** — LangMem, [[Mem0]], ProPlay, ACE, AWM, Letta, Dynamic Cheatsheet — với hai backbone (GPT-5.4-mini, Claude Sonnet 5) trên AppWorld, WebShop, ScienceWorld: **mọi** framework đều tụt khỏi đỉnh ở ít nhất một thiết lập.
- **Agent frontier tự quản bộ nhớ** (harness OpenCode, ngân sách suy luận tối đa, toàn quyền xem/sửa/xoá mục nhớ) trên [[ARC-AGI Stream]]:

| Backbone | Không bộ nhớ | Đỉnh | Bước 400 | Đỉnh → 400 |
|---|---|---|---|---|
| GPT-5.5 | 78.0 | 80.0 | 68.0 | −12.0 |
| Claude Sonnet 5 | 40.0 | 58.0 | 48.0 | −10.0 |
| GLM 5.2 | 22.0 | 44.0 | 22.0 | −22.0 |
| DeepSeek V4 Pro | 28.0 | 40.0 | 18.0 | −22.0 |

Năng lực cao hơn dời đỉnh đi nhưng **không xoá được đà tụt**.

## Nguyên nhân nằm ở bước consolidation

Cùng một tập quỹ đạo cho ra bộ nhớ khác nhau về chất dưới các lịch cập nhật khác nhau, và một baseline **chỉ giữ episode thô** vẫn cạnh tranh ngang các consolidator — nên lỗi nằm ở **bước consolidate**, không ở kinh nghiệm. Ba kiểu hỏng (phân nhóm sai, nhiễu do khái quát quá đà, overfit) và ablation cho thấy **viết đè tại chỗ** là bước gây hại nhất: xem [[Các kiểu hỏng của consolidation bộ nhớ]]. Cách chữa (giữ episode thô làm bằng chứng hạng nhất, gác cổng consolidation thay vì kích hoạt sau mọi tương tác): xem [[Bộ nhớ ưu tiên episode thô (gated consolidation)]].

## Hạn chế và hướng mở

Paper kết luận rằng LLM hiện tại **chưa tự quyết đáng tin** episode nào thuộc cùng nhóm, khác biệt nào phải sống sót qua nén, khi nào một kinh nghiệm nên giữ nguyên dạng episode. Trước khi agent kiểm soát được khi nào và cách nào consolidate, bộ nhớ văn bản cập nhật liên tục nên được coi là **cơ chế mong manh** — có thể khiến nhiều kinh nghiệm hơn lại sinh ra bộ nhớ tệ hơn — chứ không phải động cơ tự cải thiện đáng tin. Bộ nhớ đáng tin về sau cần LLM **consolidate mà không ghi đè bằng chứng nó phụ thuộc vào**.

## Liên quan
- [[Agentic Memory and Consolidation Failure]]
- [[Mở rộng ngữ cảnh theo mức giảm bất định (truy hồi 2 giai đoạn)]]
- [[Decoupling before aggregation (tách bằng chứng trước, gộp nhóm sau)]]
- [[MemSkill]]
- [[Memory skill (kỹ năng bộ nhớ)]]
- [[Sửa bộ nhớ khi bằng chứng mâu thuẫn (memory revision)]]
- [[Phân loại tiến hoá bộ nhớ agent (phạm vi × nội dung)]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]
- [[ARC-AGI Stream]]
- [[Mem0]]
- [[A-MEM (Agentic Memory)]]
- [[Long-Term Memory (AI)]]
- [[Catastrophic Forgetting]]