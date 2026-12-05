---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260202474_MemSkill_Learning_and_Evolving
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Memory skills
- Skill bank (memory)
- Kỹ năng bộ nhớ
summary: Thao tác bộ nhớ của agent viết thành 'kỹ năng' có cấu trúc (khi nào dùng
  + cách dùng), chọn theo ngữ cảnh và tiến hoá được, thay cho quy trình trích xuất
  cố định viết tay.
---

# Memory skill (kỹ năng bộ nhớ)

Phần lớn hệ bộ nhớ cho agent LLM dựa vào **một nhóm nhỏ thao tác cố định, thiết kế tay** để trích xuất bộ nhớ. Các quy trình cố định này **mã hoá cứng giả định của con người** về việc lưu gì và sửa bộ nhớ ra sao, nên cứng nhắc trước các kiểu tương tác đa dạng và kém hiệu quả với lịch sử dài. [[MemSkill]] (NeurIPS 2026) đổi cách nhìn: coi các thao tác đó là **memory skill** — quy trình có cấu trúc, tái dùng được để **trích xuất, consolidate, và tỉa** thông tin từ vết tương tác — học được và tiến hoá được, lấy cảm hứng từ triết lý thiết kế *agent skills* [MemSkill, arXiv 2602.02474](https://arxiv.org/abs/2602.02474).

## Một skill gồm gì

Mỗi skill $s\in\mathcal{S}$ là chỉ dẫn có cấu trúc cho **một thao tác bộ nhớ tái dùng được**, ghi rõ **khi nào áp dụng** và **áp dụng thế nào** vào ngữ cảnh hiện tại:
1. **Mô tả ngắn** — dùng để biểu diễn và chọn skill.
2. **Đặc tả nội dung chi tiết** — hướng dẫn executor trích xuất hoặc sửa bộ nhớ.

## Skill bank: từ 4 nguyên thuỷ đến kho chuyên biệt

Kho khởi đầu tối thiểu, ổn định với **bốn skill cơ bản** ứng với các thao tác bộ nhớ kinh điển: **Insert**, **Update**, **Delete**, **Skip**. Từ đó designer dần **tinh chỉnh** skill cũ và **thêm skill mới** cho các kiểu lỗi chưa được phủ (xem [[Vòng designer tiến hoá skill từ ca khó]]).

Hai kho được tách rõ để không lẫn bộ nhớ riêng của từng vết với tri thức quản lý bộ nhớ dùng chung:
- **[[MemoryBank|Memory bank]]** — riêng cho từng vết (vd một hội thoại dài), chứa bộ nhớ của vết đó.
- **Skill bank** — **dùng chung** giữa các vết, chứa skill tái dùng.

## Kỹ năng tiến hoá phản ánh nhu cầu thông tin của dữ liệu

Kho skill cuối cùng **chuyên biệt theo miền** rõ rệt: skill học trên [[LoCoMo]] (hội thoại) nhấn vào **bối cảnh thời gian và chi tiết hoạt động** — bộ nhớ hội thoại hưởng lợi từ cấu trúc sự kiện nhẹ; skill học trên ALFWorld (embodied) tập trung vào **ràng buộc hành động và vị trí đồ vật** — tác vụ embodied cần bộ nhớ về trạng thái thế giới dùng được để hành động nhiều bước. Tức kho skill phản ánh **nhu cầu thông tin lặp lại trong dữ liệu**, chứ không một định nghĩa cố định về "nên nhớ gì".

## Chọn skill theo ngữ cảnh, áp dụng một lượt

Bộ nhớ được dựng **theo đoạn (span)**: vết tương tác cắt thành các đoạn liên tiếp độ dài cố định (theo token). Mỗi đoạn, controller chọn **Top-$K$** skill liên quan từ skill bank (dựa trên đoạn hiện tại + bộ nhớ đã truy hồi), rồi executor LLM áp **nhiều skill cùng lúc trong một lời gọi** — giảm xử lý lặp lại từng lượt và mở rộng tốt hơn cho lịch sử dài. Kích thước đoạn là một đánh đổi: đoạn nhỏ dễ chẻ vụn sự kiện, đoạn lớn dễ bỏ sót chi tiết (trên LoCoMo, span 512 cân bằng nhất).

> [!note] Đối chiếu với Second Brain (không từ nguồn)
> "Luật" trong sổ lỗi `errorbook` (7 loại lỗi → luật nạp vào prompt ingest) giống một skill bank viết tay: có mô tả khi nào áp dụng, nhưng **luôn nạp toàn bộ** và chỉ thêm bằng tay. [[MemSkill]] gợi ý hai bước nâng: chọn luật theo ngữ cảnh (Top-$K$) và để LLM đề xuất luật mới từ ca ingest thất bại.

## Liên quan
- [[MemGPT]]
- [[xMemory]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]
- [[EvoMemBench]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[MemSkill]]
- [[Vòng designer tiến hoá skill từ ca khó]]
- [[Long-Term Memory (AI)]]
- [[A-MEM (Agentic Memory)]]