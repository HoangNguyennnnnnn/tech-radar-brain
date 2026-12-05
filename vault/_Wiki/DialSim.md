---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- DialSim dataset
- Tập dữ liệu DialSim
- DialSim (EN)
- Tập dữ liệu DialSim (VI)
summary: Tập dữ liệu hội thoại dùng đánh giá năng lực bộ nhớ và xử lý ngữ cảnh dài
  qua nhiều phiên của agent LLM như A-MEM.
---

# DialSim

Tập dữ liệu gồm 1,300 phiên hội thoại nhiều bên kéo dài trong 5 năm với khoảng 350,000 token và hơn 1,000 câu hỏi mỗi phiên, được dùng để đánh giá các hệ thống như [[A-MEM (Agentic Memory)]], [[LoCoMo]] và [[MemGPT]].

DialSim là một tập dữ liệu chuẩn đối thoại (conversational dataset) được sử dụng để đánh giá năng lực bộ nhớ và khả năng xử lý ngữ cảnh dài trong các hệ thống [[AI Agent]] và [[Large Language Model|mô hình ngôn ngữ lớn]] như [[A-MEM (Agentic Memory)]].

## Tổng quan và Cấu trúc Dữ liệu

DialSim được thiết kế chuyên biệt nhằm phục vụ các tác vụ phân tích, truy hồi và duy trì ngữ cảnh dài qua nhiều phiên giao tiếp tương tác. Cấu trúc chi tiết của tập dữ liệu bao gồm các thông số sau:

| Chỉ số | Giá trị |
| :--- | :--- |
| Số lượng phiên hội thoại | 1,300 phiên hội thoại |
| Quy mô độ dài ngữ cảnh | Khoảng 350,000 token |
| Số lượng câu hỏi đánh giá | Hơn 1,000 câu hỏi cho mỗi phiên |

Tập dữ liệu DialSim bao gồm 1,300 phiên hội thoại nhiều bên kéo dài trong khoảng thời gian 5 năm. Mỗi phiên có độ dài khoảng 350,000 token và đi kèm với hơn 1,000 câu hỏi cho mỗi phiên.

## Hiệu năng các hệ thống trên DialSim

Trên tập dữ liệu DialSim, A-Mem ([[A-MEM (Agentic Memory)]]) đạt [[F1 Score]] là 3.45, qua đó cải thiện 35 % so với [[LoCoMo]] (F1 = 2.55) và cao hơn 192 % so với [[MemGPT]] (F1 = 1.18). Khi đối chiếu chi tiết qua các chỉ số F1, BLEU‑1 ([[BLEU]]), [[ROUGE]]‑L, ROUGE‑2, [[METEOR]] và [[SBERT Similarity]] trên DialSim, kết quả của từng hệ thống được ghi nhận như sau:

| Hệ thống | F1 | BLEU‑1 | ROUGE‑L | ROUGE‑2 | METEOR | SBERT Similarity |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| [[A-MEM (Agentic Memory)]] (A-Mem) | 3.45 | 3.37 | 3.54 | 3.60 | 2.05 | 19.51 |
| [[LoCoMo]] | 2.55 | 3.13 | 2.75 | 0.90 | 1.64 | 15.76 |
| [[MemGPT]] | 1.18 | 1.07 | 0.96 | 0.42 | 0.95 | 8.54 |

## Liên quan
- [[LoCoMo]]