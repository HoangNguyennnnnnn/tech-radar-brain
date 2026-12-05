---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- GPT-5 Base Model
- GPT-5-nano
- GPT-5-mini
- GPT-5.2 (base)
summary: "Mô hình ngôn ngữ lớn của OpenAI được đánh giá trong hệ sinh thái Recursive Language Models (RLMs) về hiệu suất và chi phí API."
---

# GPT-5

Dòng [[Large Language Model|mô hình ngôn ngữ lớn]] tiên tiến của OpenAI được đánh giá trong hệ sinh thái [[Recursive Language Models (RLM)|Recursive Language Models (RLMs)]] với cửa sổ ngữ cảnh 272k ký tự, thể hiện các đặc trưng về chi phí API, hiệu suất trên các benchmark như CodeQA, BrowseComp-Plus, OOLONG, OOLONG-Pairs, [[LongBench-v2 CodeQA]], [[LongCoT-mini]] và xu hướng suy giảm khi quy mô tài liệu tăng.

## Tổng quan và Hiệu suất Cơ sở

GPT-5 Base Model khi hoạt động độc lập thể hiện các kết quả cụ thể trên các benchmark và tác vụ khác nhau:
- Trên [[LongBench-v2 CodeQA|CodeQA]], GPT-5 Base Model đạt kết quả $24.0*$ với chi phí API trung bình $\$0.13 \pm 0.07$.
- Trên [[BrowseComp-Plus|BrowseComp+ (1K)]], GPT-5 Base Model đạt kết quả $0.0*$.
- Trên [[OOLONG]], mô hình đạt kết quả $44.0$ với chi phí API trung bình $\$0.14 \pm 0.02$.
- Trên [[OOLONG|OOLONG-Pairs]], mô hình đạt kết quả $0.1$ với chi phí API trung bình $\$0.16 \pm 0.10$.

Các phương pháp tiếp cận bằng model GPT-5 cơ bản, bất kể điều kiện đầu vào, đều cho thấy dấu hiệu suy giảm hiệu suất rõ rệt khi số lượng tài liệu tăng, và không thể thực hiện hợp lý việc phân rã (decomposition) cũng như giải quyết các vấn đề con bằng suy luận tự hồi quy [[Chain-of-Thought|chain-of-thought]] chuẩn, ngay cả khi được cung cấp các gợi ý phân rã. Trong cấu trúc [[Recursive Language Models (RLM)|Recursive Language Models (RLMs)]], ngữ cảnh của GPT-5 có độ dài cửa sổ ngữ cảnh là 272k ký tự.

## Các Biến Thể và Phiên Bản

### GPT-5-nano và GPT-5-mini
Trong GPT-5 baseline, mô hình `GPT-5-nano` được chọn để thực hiện việc tóm tắt nhằm tránh chi phí tăng đột biến. Trên tập hợp $20$ mẫu ngẫu nhiên của [[BrowseComp-Plus]], hiệu suất giữa việc sử dụng GPT-5 và GPT-5-nano cho việc tóm tắt là tương đương. Trong khi đó, chi phí ngoại suy tuyến tính cho `GPT-5-mini` xử lý $6-11\text{M}$ token đầu vào nằm trong khoảng $\$1.50-\$2.75$.

### GPT-5.2 (base) và LongCoT-mini
Phiên bản `GPT-5.2 (base)` được đánh giá trên benchmark [[LongCoT-mini]] qua các phần thi khác nhau, được tổng hợp trong bảng dưới đây:

| Phần thi trên LongCoT-mini | GPT-5.2 (base) | GPT-5.2 (base) + decomposition hints |
| :--- | :--- | :--- |
| Tổng thể (Overall Solve Rate) | $38.7$ | $28.6$ |
| MATH | $26.0$ | $37.0$ |
| CHEM | $37.0$ | $27.0$ |
| CS | $40.4$ | $32.0$ |
| LOGIC | $53.6$ | $19.1$ |
| CHESS | $36.6$ | $30.0$ |

## Tích hợp trong RLM và So sánh Hành vi

Khi kết hợp với [[Recursive Language Models (RLM)|Recursive Language Models (RLMs)]] (`depth=1`), hiệu suất của GPT-5 được cải thiện vượt trội:
- Trên benchmark [[BrowseComp-Plus]] (1K), `RLM(GPT-5, depth=1)` có chi phí trung bình là $\$0.99$ và vượt qua các baseline compaction và retrieval hơn $29\%$.
- Trên benchmark [[OOLONG]], `RLM(depth=1)` sử dụng GPT-5 và [[Qwen3-Coder]] vượt trội hơn mô hình cơ sở lần lượt là $28.4\%$ và $33.3\%$.
- Trên benchmark [[OOLONG|OOLONG-Pairs]], trong khi GPT-5 và [[Qwen3-Coder]] đạt [[F1 Score|F1 score]] $\le 0.1\%$, `RLM(depth=1)` sử dụng các mô hình này đạt F1 score lần lượt là $58.0\%$ và $23.1\%$.
- Trên các benchmark [[Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)|S-NIAH]], [[OOLONG]] và OOLONG-Pairs với độ dài ngữ cảnh từ $2^{13}$ đến $2^{20}$, `RLM(GPT-5, depth=1)` luôn vượt trội hơn GPT-5 khi độ dài ngữ cảnh vượt quá $2^{14}$.
- `RLM(GPT-5)` là mô hình/agent duy nhất đạt và duy trì hiệu suất hoàn hảo ở quy mô 1000 tài liệu. Khi ngoại suy tổng chi phí token của GPT-5 với giả định cửa sổ ngữ cảnh vô hạn, chi phí suy luận của `RLM(GPT-5)` rẻ hơn.
- Trên [[LongBench-v2 CodeQA|CodeQA-Query_44]], tổng chi phí cho một trajectory của `RLM(GPT-5)` là $\$0.27$.
- `RLM (recursion depth=1)` nhìn chung giải quyết được cùng số lượng hoặc nhiều tác vụ hơn so với các baseline khác, đặc biệt là đối với GPT-5.

Về mặt hành vi gọi hàm và sub-calls: GPT-5 sử dụng nhiều sub-calls cho [[BrowseComp-Plus]] hơn đáng kể so với bất kỳ mô hình nào khác. So với [[Qwen3-Coder]] (thực hiện từ hàng trăm đến hàng nghìn recursive sub-calls cho một tác vụ đơn giản, hoặc Qwen3-Coder-480B-A35B có xu hướng xuất nhiều khối mã trong một bước), GPT-5 chỉ thực hiện khoảng mười lần sub-calls và xuất các khối mã theo cách lặp lại (`iterative`) hơn.

## Liên quan
- [[Frontier LLMs]]
- [[Recursive Language Models (RLM) — Bảng số liệu (nguồn)]]