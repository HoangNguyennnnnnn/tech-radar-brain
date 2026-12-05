---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
summary: "LongCoT-mini là benchmark và phương pháp RLM thu nhỏ áp dụng triết lý phân rã bài toán và giảm sai số thông qua Python REPL."
aliases: []
---

# LongCoT-mini

Benchmark và phương pháp luận [[Recursive Language Models (RLM)|Recursive Language Models (RLMs)]] (RLM) thu nhỏ tuân theo phương châm 'Orchestrate; don't solve' nhằm điều phối phân rã bài toán và giảm thiểu sai số qua [[Python REPL in RLMs]].

## Tổng quan và Hiệu suất trên Benchmark

Trên benchmark LongCoT-mini, các biến thể mô hình [[GPT-5]] (như GPT-5.2) và [[Recursive Language Models (RLM)|Recursive Language Models (RLMs)]] đạt được các mức điểm số khác nhau across các lĩnh vực (MATH, CHEM, CS, LOGIC, CHESS):

| Cấu hình mô hình | Tổng điểm | MATH | CHEM | CS | LOGIC | CHESS |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **GPT-5.2 (base)** | 38.7 | 26.0 | 37.0 | 40.4 | 53.6 | 36.6 |
| **RLM (GPT-5.2, recursion depth=1)** | 50.6 | 5.6 | 50.0 | 11.0 | 86.7 | 93.0 |
| **RLM (GPT-5.2, recursion depth=1) + decomposition hints** | 65.6 | 32.0 | 52.0 | 46.0 | 99.0 | 99.0 |

Các thí nghiệm LongCoT-mini RLM sử dụng cùng thuật toán RLM như Algorithm 1 nhưng triển khai qua `rlm-harness` của Prime Intellect để giao tiếp với sandbox nhằm tăng thông lượng đánh giá. Bên cạnh đó, RLM(GPT-5.2, depth=1) sử dụng REPL để đạt hiệu suất vượt trội hơn mô hình cơ sở trên benchmark LongCoT-mini. Ngược lại, các mô hình chỉ 'suy nghĩ kỹ hơn trong REPL' (just think harder in the REPL) chỉ đạt điểm số $\sim 0\%$.

## Triết lý và Phương châm Hoạt động

LongCoT-mini áp dụng phương châm **'Orchestrate; don't solve'** để tránh các lỗi như mất kết quả trung gian (lost partials) hoặc sai dấu tích lũy (compounding sign errors). 

Hệ thống cấm sử dụng Python để thực hiện toán học (như liệt kê, giải, mô phỏng, brute force, tối ưu hóa, Monte Carlo, game trees, Z3, SAT) mà phải ủy thác cho `llm_batch`.

## Quy trình Hoạt động và Kiến trúc Sub-agent

Quy trình hoạt động của LongCoT-mini bao gồm các bước sau:
1. **Phân rã bài toán**: Bước lập kế hoạch (Plan) sử dụng một sub-LM để trích xuất cấu trúc bài toán dưới dạng JSON gồm `nodes` (id, question, deps), `final` (cách xây dựng đáp án cuối) và `cycles` (danh sách các node tham chiếu ngược lại chính nó thông qua deps).
2. **Ủy thác suy luận**: Các node được giải quyết theo từng lớp (layer by layer), trong đó một node được coi là 'ready' khi tất cả các `deps` của nó đã tồn tại trong dict `answers`. Việc ủy thác được thực hiện thông qua sub-agent `llm_batch`.
3. **Ghi nhớ**: Ghi nhớ (memoize) câu trả lời trong một dict (`answers`).
4. **Xác minh**: Xác minh mỗi câu trả lời trước khi node con sử dụng. Việc xác minh được thực hiện thông qua ý kiến thứ hai độc lập (re-dispatch `llm_batch` với hướng dẫn được diễn đạt lại) hoặc kiểm tra tính hợp lý (plausibility check) về khoảng, dấu, đơn vị, tính nguyên hoặc hình dạng.
5. **Chèn giá trị**: Chèn nguyên văn giá trị cha đã xác minh vào prompt con. Mỗi sub-prompt gửi cho `llm_batch` phải độc lập, bao gồm câu hỏi của node nguyên văn và các giá trị của node cha đã được xác minh, đồng thời chỉ yêu cầu trả về giá trị cuối cùng.
6. **Tổng hợp**: Tổng hợp đáp án cuối cùng chỉ bằng cách tra cứu dict.

Đối với các chu trình (`cycles`), hệ thống chọn một node mồi `c`, gán giá trị ứng viên cho `answers[c]`, chạy các node còn lại và sử dụng `llm_batch` để đề xuất ứng viên tiếp theo nếu ràng buộc chu trình không được thỏa mãn.

Sub-agent `llm_batch` đóng vai trò là một reasoner có khả năng xử lý các bài toán con độc lập về toán thi đấu, tổ hợp, lý thuyết số, xác suất, hình học và đại số khi được cung cấp prompt độc lập và rõ ràng.

## Liên quan
- [[Thiết kế scaffold RLM (prompt là biến, đệ quy biểu tượng)]]
- [[LongBench (Benchmark)]]
- [[Recursive Language Models (RLM) — Bảng số liệu (nguồn)]]
- [[LongBench-v2 CodeQA]]
- [[Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)]]