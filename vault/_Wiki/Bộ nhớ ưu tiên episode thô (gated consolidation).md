---
type: concept
aliases:
- Gated consolidation
- Episodic-first memory
- Episodic-only baseline
- gated consolidation
- episode-first memory
summary: "Episode thô là bằng chứng hạng nhất; trừu tượng hoá phải có cổng, trì hoãn, và bám quỹ đạo còn khôi phục được."
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
updated: '2026-12-06'
status: draft
source_count: 1
---

# Bộ nhớ ưu tiên episode thô (gated consolidation)

Kết luận thiết kế của paper *Useful Memories Become Faulty When Continuously Updated by LLMs* (NeurIPS 2026): **episode thô là bằng chứng hạng nhất, không phải nguyên liệu nén xong là bỏ**; trừu tượng hoá phải **có chọn lọc, trì hoãn, và bám vào quỹ đạo còn khôi phục được** [Faulty Memories, arXiv 2605.12978](https://arxiv.org/abs/2605.12978). Nguyên tắc này rút ra từ [[Thoái hoá bộ nhớ khi LLM gộp liên tục]].

## Bằng chứng 1: kho episode gánh gần hết lợi ích

Trên [[ARC-AGI Stream]], agent giữ đồng thời Episodic buffer và Abstract store, mỗi bước được **Retain / Delete / Consolidate** (chế độ **Auto**), so với **Force** (bắt buộc consolidate mỗi vòng, không giữ episode):

- **Bỏ bằng chứng episode, chỉ dùng bài học trừu tượng** → độ chính xác **rơi về mức không bộ nhớ**: thông tin hữu ích nằm trong episode thô chứ không trong mục đã chưng cất.
- **Episodic Management Only** (chỉ giữ/xoá episode, tắt trừu tượng hoá) **bằng hoặc hơn** Auto đầy đủ: lợi ích không cần kho trừu tượng.
- Qua **400** bước huấn luyện, Auto (mặc định giữ episode, trừu tượng hoá dè dặt) nhìn chung **hơn Force** trên cả hai backbone. Tham chiếu in-context trên mọi bài cùng họ: code thô **86%**, ngôn ngữ tự nhiên **66%**.

Abstract đã khẳng định: agent giữ episode thô theo mặc định đạt **gấp đôi** độ chính xác của bản bị ép consolidate.

## Bằng chứng 2: baseline "chỉ episode" khó đánh bại

Trên WebShop, ALFWorld, AppWorld, bộ nhớ **chỉ episode** (nối thêm các rollout quỹ đạo vào ngữ cảnh, không trừu tượng hoá chéo quỹ đạo) **cạnh tranh ngang** các consolidator kiểu bài học (ACE, AWM, Dynamic Cheatsheet). Ví dụ ALFWorld với [[GPT-5]].4-Mini: không bộ nhớ **54**, toàn bộ log quỹ đạo **90**, 64 quỹ đạo **92**, trong khi ACE **79**, AWM **65**, DC **58**. Hệ quả phương pháp luận: **phương pháp bộ nhớ nào sống nhờ chưng cất thì phải được đem so với chính các rollout chưa chưng cất mà nó nén**.

## Bằng chứng 3: viết đè tại chỗ là thủ phạm chính

Ablation bước update (chi tiết ở [[Các kiểu hỏng của consolidation bộ nhớ]]): mặc định viết đè **43.2** → chỉ nối thêm **50.0** → thêm+xoá không sửa tại chỗ **64.0** → nối thêm và giấu kho cũ **70.0** → quỹ đạo thô **76.6**. Càng gần episode thô càng tốt.

## Nguyên tắc

Theo *Complementary Learning Systems* (McClelland và cộng sự, 1995): kho episode **nhanh** và kho hình thành schema **chậm** phải **tách riêng về kiến trúc**, để học nhanh không đè lên kho chậm, và consolidation được **gác cổng theo độ khớp schema** chứ không kích hoạt ở mọi sự kiện. Chế độ Force gộp hai vai trò này vào một vòng viết lại bắt buộc, tái tạo đúng điều kiện nhiễu mà thiết kế hai hệ muốn tránh. Cả chính sách gác cổng (Auto) lẫn tắt hẳn trừu tượng hoá (Episodic Only) đều bằng hoặc hơn Force → **việc bắt buộc viết lại ở mọi bước**, chứ không phải bản thân trừu tượng hoá, mới là lỗi quyết định.

Thêm: prompt optimization (GEPA) chỉ gỡ lại một phần thiệt hại, và làm vậy bằng cách bảo solver **đừng tin** bộ nhớ; độn prompt tới **~790K** token đổi độ chính xác chưa tới **4** điểm → không phải lỗi độ dài ngữ cảnh.

> [!note] Đối chiếu với Second Brain (không từ nguồn; cập nhật 2026-12-06)
> - Nguồn thô trong `00_Inbox` **bất biến** = "episode thô là bằng chứng hạng nhất".
> - Cập nhật trang wiki = **sửa tại chỗ** (`wiki.integrate_page` / `merge_page(integrate=True)` / MCP `wiki_update`): LLM viết lại vào đúng mục; cổng 0-LLM `rewrite_guard` chặn co ngắn dưới 85%, rơi số liệu hoặc wikilink, bịa số → nếu bị chặn thì **lùi về nối thêm** (không mất tin). Lịch sử nằm ở `log.md` (`**Update**`), không còn mục cập nhật theo ngày trong thân trang.
> - `consolidate` / `recompile` biên dịch lại **từ nguồn thô** khi cần độ phủ fact — không chưng cất từ bản wiki đã gộp.
> - Truy hồi Reactive CEGAR (bitter lesson, gated): wiki vẫn L0/L1; khi wiki nông / bị cắt thân / đào sâu thì `search_raw(windows=True)` chỉ nhét **cửa sổ semantic** từ nguồn gắn trang (`embed_cached`, ngân sách chung khoảng 8k ký tự), không nhét nguyên paper — thẳng hàng "giữ episode thô khôi phục được, trừu tượng có cổng".
> - Điểm lệch còn lại: radar `_integrate_detail` cho LLM gộp tin mới vào bản chi tiết **đã gộp** mỗi đêm. Từ 2026-11-30 có cổng số liệu 0-LLM (bản gộp có số lạ hoặc làm rơi số cũ → nối thêm); đo 60 đêm / 675 lần đổi: cổng chỉ chặn 1 lần.

## Liên quan
- [[Agentic Memory and Consolidation Failure]]
- [[Decoupling before aggregation (tách bằng chứng trước, gộp nhóm sau)]]
- [[EvoMemBench]]
- [[Episodic-only Control and Baseline Comparisons]]
- [[Iterative Consolidation and Rollout Dynamics]]
- [[Phân loại tiến hoá bộ nhớ agent (phạm vi × nội dung)]]
- [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]]
- [[A-MEM (Agentic Memory)]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]
- [[ARC-AGI Stream]]
- [[Long-Term Memory (AI)]]
- [[Hippocampal Memory Indexing Theory]]