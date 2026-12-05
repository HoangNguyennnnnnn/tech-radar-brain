---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260518421_EvoMemBench_Benchmarking_Agent
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- In-episode memory
- Cross-episode memory
- Knowledge evolution vs execution evolution
summary: 'Khung 2 trục của EvoMemBench: phạm vi (trong một episode / xuyên episode)
  × nội dung (tri thức / thực thi) → 4 kiểu tiến hoá bộ nhớ của agent.'
---

# Phân loại tiến hoá bộ nhớ agent (phạm vi × nội dung)

[[EvoMemBench]] (NeurIPS 2026) nhìn bộ nhớ agent từ góc **tự tiến hoá** (self-evolving) và chia nó theo hai trục độc lập, tạo thành bốn kiểu [EvoMemBench, arXiv 2605.18421](https://arxiv.org/abs/2605.18421).

## Trục 1 — Phạm vi tiến hoá

- **In-episode memory (trong một episode)** — bộ nhớ chỉ sống trong một episode: tóm lại thông tin hữu ích từ các bước trước của episode đó để phục vụ quyết định sau *trong cùng episode*. Là **trạng thái gọn cấp tác vụ**.
- **Cross-episode memory (xuyên episode)** — bộ nhớ duy trì qua nhiều episode: tóm lại thông tin hữu ích từ các lần thử trước để dùng ở episode sau. Là **trạng thái gọn cấp kinh nghiệm**: giữ cái tái dùng được, tránh dùng lại chi tiết riêng của episode cũ không còn liên quan.

## Trục 2 — Nội dung tiến hoá

- **Knowledge evolution (tri thức)** — giữ thông tin phục vụ suy luận/trả lời về sau: sự kiện, ràng buộc, sở thích, luật miền, mẫu tác vụ. Khi thông tin mới tới, bộ nhớ phải **giữ** cái cũ còn đúng và **sửa** cái đã lỗi thời hoặc bị bằng chứng sau mâu thuẫn — tức gồm cả *retention* lẫn *revision* (xem [[Sửa bộ nhớ khi bằng chứng mâu thuẫn (memory revision)]]).
- **Execution evolution (thực thi)** — giữ thông tin phục vụ chọn hành động và tiến độ: tiến độ tác vụ, kết quả trung gian, output công cụ, mục tiêu con chưa xong, quyết định trước, chuỗi hành động, quy trình giải. Bộ nhớ phải giúp agent biết **đã làm gì, còn gì, bước nào nên làm tiếp**.

## Bốn ô và sáu bộ dữ liệu

| Thiết lập | Bộ dữ liệu | Nguồn | Tập con / miền (#mẫu) |
|---|---|---|---|
| In-Episode Knowledge | InEp-Know | MemoryAgentBench | Accurate Retrieval (1000); Selective Forgetting (200) |
| In-Episode Execution | InEp-Exec | BFCL-MultiTurn-LongContext | Gorilla File System, Vehicle Control, Trading Bots, Travel Booking (50 mỗi miền) |
| Cross-Episode Knowledge | CrossEp-Know | CL-Bench | Domain Knowledge Reasoning (294); Rule System Application (257); Procedural Task Execution (306); Empirical Discovery & Simulation (27) |
| Cross-Episode Execution | CrossEp-Tool | BFCL-MultiTurn-Base | 4 miền như trên (50 mỗi miền) |
| | CrossEp-Web | xbench-DeepSearch; WebWalkerQA | Deep Search (100); Web QA (170) |
| | CrossEp-Emb | ALFWorld | Examine in Light (19); Pick&Place (46); Clean&Place (37); Cool&Place (28); Heat&Place (25); Pick Two&Place (45) |

Ba tiêu chí chọn dữ liệu: **liên quan bộ nhớ** (có chỗ cho bộ nhớ cải thiện), **đánh giá tập trung** (phụ thuộc bộ nhớ rõ, kết quả kiểm chứng được), **độ phủ** (nhiều miền/định dạng để giảm thiên lệch).

Cách dựng đáng chú ý:
- **InEp-Exec / CrossEp-Tool**: thay nhắc tên tường minh bằng **tham chiếu ngầm** suy ra được từ lượt trước (buộc agent nhớ lại), và tách lượt nhiều hành động phụ thuộc thành lượt con để lượt sau phải nhắc tới đối tượng/trạng thái của lượt trước. Có [[GPT-5]]-mini hỗ trợ dựng lại, kiểm tay từng mẫu.
- **CrossEp-Know**: gom mẫu CL-Bench theo ngữ cảnh chung, giữ ngữ cảnh có ≥5 mẫu → **120** ngữ cảnh, **884** mẫu; chia Easy/Medium/Hard theo tam phân vị điểm baseline DeepSeek-V3.2. Episode xử lý tuần tự: cập nhật bộ nhớ sau mỗi episode, dùng cho episode sau cùng ngữ cảnh.
- Bộ nhớ xuyên episode được tích và đánh giá **trong từng tập con**, để đo kinh nghiệm thực thi đặc thù miền chứ không trộn môi trường.

## Vì sao phân loại này hữu ích

Kết quả của [[EvoMemBench]] cho thấy **không có dạng bộ nhớ nào thắng ở mọi ô**: truy hồi mạnh ở ô tri thức, bộ nhớ thủ tục/dài hạn mạnh ở ô thực thi khi kinh nghiệm lưu khớp cấu trúc tác vụ. Phân loại hai trục giúp nói rõ một hệ bộ nhớ đang nhắm vào ô nào.

> [!note] Đối chiếu (không từ nguồn)
> Second Brain chủ yếu là bộ nhớ **tri thức xuyên episode** (wiki tích luỹ qua nhiều lần nạp nguồn); sổ lỗi `errorbook` (luật rút từ lỗi cũ nạp vào prompt ingest) là phần **thực thi xuyên episode** duy nhất.

## Liên quan
- [[xMemory]]
- [[Mở rộng ngữ cảnh theo mức giảm bất định (truy hồi 2 giai đoạn)]]
- [[MemSkill]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[EvoMemBench]]
- [[Sửa bộ nhớ khi bằng chứng mâu thuẫn (memory revision)]]
- [[Long-Term Memory (AI)]]