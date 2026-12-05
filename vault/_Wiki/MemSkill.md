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
- MemSkill (agent memory)
- Learning and Evolving Memory Skills
summary: 'Phương pháp bộ nhớ agent (NeurIPS 2026): controller RL chọn Top-K ''kỹ năng
  bộ nhớ'', executor LLM áp dụng theo đoạn, designer tiến hoá kho kỹ năng từ ca khó.'
---

# MemSkill

**MemSkill** là phương pháp bộ nhớ cho agent LLM coi các thao tác bộ nhớ là **[[Memory skill (kỹ năng bộ nhớ)|kỹ năng]] học được và tiến hoá được**, thay cho thủ tục trích xuất cố định viết tay (Haozhen Zhang, Quanyu Long, Jianzhu Bao, Tao Feng, Weizhi Zhang, Haodong Yue, Wenya Wang — NTU; **Accepted by NeurIPS 2026**) [MemSkill, arXiv 2602.02474](https://arxiv.org/abs/2602.02474). Code: [github.com/ViktorAxelsen/MemSkill](https://github.com/ViktorAxelsen/MemSkill).

## Vấn đề

Phần lớn hệ bộ nhớ agent dùng một nhóm nhỏ thao tác tĩnh thiết kế tay (vd add/update/delete/skip) — mã hoá cứng giả định về lưu gì và sửa thế nào, nên cứng nhắc trước các kiểu tương tác đa dạng và kém hiệu quả với lịch sử dài.

## Ba thành phần

**1. Controller — chính sách chọn skill.** Mỗi bước, cho đoạn văn hiện tại $x_t$ và các mục nhớ đã truy hồi $M_{t}=\{m_{t,1},\dots,m_{t,R}\}$ từ [[MemoryBank|memory bank]] của vết, mã hoá bằng embedding cố định $e(\cdot)$:

$$h_{t}=f_{\theta}^{\mathrm{ctx}}\left([e(x_{t});\bar{m}_{t}]\right),\qquad u_{i}=f_{\theta}^{\mathrm{skill}}\left(e(\mathrm{desc}(s_{i}))\right),\qquad \bar{m}_{t}=\frac{1}{R}\sum_{r=1}^{R}e(m_{t,r})$$

Để tương thích với skill bank **kích thước thay đổi**, một scorer dùng chung chấm từng cặp trạng thái–skill song song:

$$z_{t,i}=f_{\theta}^{\mathrm{score}}\left([h_{t};u_{i}]\right),\qquad p_{\theta}(i\mid h_{t})=\mathrm{softmax}(z_{t})_{i}$$

Controller chọn danh sách có thứ tự **Top-$K$** không lặp (vd Gumbel-Top-$K$) và chỉ chuyển các skill này cho executor. Huấn luyện bằng **RL (PPO)**, phần thưởng là điểm tác vụ của memory bank dựng xong trên các câu hỏi phụ thuộc bộ nhớ (vd F1, tỉ lệ thành công); xác suất chung của Top-$K$ không lặp được tính để đưa vào policy gradient (rút về trường hợp một hành động khi $K=1$).

**2. Executor — trích bộ nhớ theo skill.** Một LLM cố định nhận đoạn văn, mục nhớ đã truy hồi, và các skill đã chọn, sinh **cập nhật bộ nhớ có cấu trúc** rồi áp vào memory bank — ghép nhiều skill cho cùng một đoạn trong **một** lời gọi.

**3. Designer — tiến hoá skill bank** từ ca khó, có snapshot và rollback: xem [[Vòng designer tiến hoá skill từ ca khó]].

Cài đặt: các $f_{\theta}$ là MLP nhẹ; base LLM là LLaMA-3.3-70B-Instruct (huấn luyện) và Qwen3-Next-80B-A3B-Instruct (chỉ để chuyển giao); embedding và retriever là Qwen3-Embedding-0.6B; truy hồi tối đa 20 mục nhớ cho mọi phương pháp. Huấn luyện chọn $K=3$ skill mỗi đơn vị hội thoại; đánh giá dùng span 512, $K=7$ ([[LoCoMo]], LongMemEval) và $K=5$ (ALFWorld).

## Kết quả chính (LLaMA-3.3-70B-Instruct)

| Phương pháp | LoCoMo F1 | LoCoMo L-J | LongMemEval F1 | LongMemEval L-J | ALF-Seen SR | ALF-Unseen SR |
|---|---|---|---|---|---|---|
| No-Memory | – | – | – | – | 62.14 | 73.88 |
| A-MEM | 39.39 | 49.71 | 25.83 | 38.04 | 62.86 | 70.15 |
| Mem0 | 25.48 | 34.58 | 30.25 | 46.81 | 74.29 | 81.34 |
| MemoryOS | 41.39 | 48.64 | 17.59 | 39.83 | 57.86 | 65.67 |
| **MemSkill** | **44.21** | **53.82** | **31.12** | **60.89** | **77.14** | **83.58** |

(LongMemEval đánh giá thuần chuyển giao: dùng skill bank học trên LoCoMo, không huấn luyện thêm.) Chuyển skill học bằng LLaMA sang Qwen3-Next **không huấn luyện lại** vẫn dẫn đầu: LoCoMo L-J **54.14**, LongMemEval L-J **60.40**, ALF-Seen SR **85.71**.

**Chuyển giao khác định dạng:** áp skill bank học trên LoCoMo (hội thoại) sang [[HotpotQA (Benchmark)|HotpotQA]] (văn bản dài ghép 50/100/200 tài liệu), MemSkill vẫn hơn MemoryOS và A-MEM ở cả ba mức, khoảng cách lớn hơn khi ngữ cảnh dài hơn; $K=7$ tốt nhất ở cả ba mức.

**Chi phí** (LoCoMo, LLaMA; tính mọi lời gọi LLM lúc suy luận cho trích bộ nhớ + trả lời):

| Thiết lập | L-J | Token vào (K) | Token ra (K) | Lời gọi |
|---|---|---|---|---|
| MemoryOS | 48.64 | 1013 | 165 | 1288 |
| A-MEM | 49.71 | 2850 | 362 | 1548 |
| LightMem | 51.95 | 789 | 209 | 685 |
| MemSkill (span 512) | **53.82** | 249 | 18 | 215 |
| MemSkill (span 2048) | 50.46 | 178 | 10 | 185 |

Dựng bộ nhớ theo **đoạn** thay vì theo lượt cắt mạnh số lời gọi LLM; chi phí chuẩn bị (học + tiến hoá skill) được khấu hao qua nhiều lần dùng.

## Hạn chế

Paper chỉ đánh giá trong bối cảnh benchmark nghiên cứu; triển khai thật cần thêm cơ chế **bảo vệ riêng tư, đồng ý của người dùng, kiểm soát truy cập, và lưu giữ dữ liệu** — được nêu là trực giao với đóng góp thuật toán. *(Ghi chú, không từ nguồn: phương pháp cần huấn luyện RL cho controller và vòng designer trên dữ liệu có câu hỏi + đáp án gold.)*

## Liên quan
- [[MemSkill — Bảng số liệu (nguồn)]]
- [[xMemory]]
- [[Mở rộng ngữ cảnh theo mức giảm bất định (truy hồi 2 giai đoạn)]]
- [[Decoupling before aggregation (tách bằng chứng trước, gộp nhóm sau)]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]
- [[Phân loại tiến hoá bộ nhớ agent (phạm vi × nội dung)]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[Memory skill (kỹ năng bộ nhớ)]]
- [[Vòng designer tiến hoá skill từ ca khó]]
- [[A-MEM (Agentic Memory)]]
- [[Mem0]]
- [[EvoMemBench]]
- [[Long-Term Memory (AI)]]