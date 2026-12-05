---
type: concept
tags:
- type/concept
sources:
- 2026-09-23_arxiv_240811857_Hermes_3_Technical_Report
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Hermes 3 Supervised Fine-Tuning Dataset", "Tập dữ liệu SFT Hermes 3"]
summary: "Tập dữ liệu tinh chỉnh có giám sát (SFT) dùng để tối ưu khả năng suy luận và định hình hành vi cho dòng Hermes 3."
---

# Hermes 3 SFT Dataset

**Hermes 3 SFT Dataset**
(Type: Dataset)
Tập dữ liệu tinh chỉnh có giám sát (SFT) được thiết kế để tối ưu hóa khả năng suy luận, thực thi tác vụ và định hình hành vi cho dòng mô hình [[Hermes 3 (LLM)]].

## Tổng quan và Quy trình xây dựng
Quá trình xây dựng tập dữ liệu **Hermes 3 SFT Dataset** được thực hiện trong giai đoạn từ tháng 3 năm 2024 đến tháng 8 năm 2024. Đây là thành phần dữ liệu then chốt trong [[Huấn luyện và Quy trình Đào tạo Hermes 3]], giúp các biến thể như [[Hermes 3 8B]], [[Hermes 3 70B]] và [[Hermes 3 405B]] đạt được hiệu suất cao trong các tác vụ hội thoại và suy luận phức tạp.

Tập dữ liệu hỗn hợp cuối cùng của Hermes 3 có quy mô tổng cộng khoảng 390 triệu token. Cấu trúc của tập dữ liệu này được phân tách rõ rệt giữa thành phần đầu vào và đầu ra để tối ưu hóa quá trình học của [[Large Language Model]]:
- **Input token**: 120 triệu token.
- **Output token**: 270 triệu token (chiếm 69% tổng lượng dữ liệu).

Trong quá trình tối ưu hóa, chỉ có 270 triệu output token này đóng góp vào hàm mất mát cross-entropy của optimizer, đảm bảo mô hình tập trung học cách tạo ra các phản hồi chất lượng dựa trên ngữ cảnh cho trước.

## Phân bổ hạng mục dữ liệu
Tập dữ liệu được chia thành 8 hạng mục chiến lược, bao phủ từ hướng dẫn tổng quát đến các kỹ năng chuyên biệt như [[Hermes Function Calling]] và [[Agentic RAG]].

| Hạng mục | Tỷ lệ (%) | Số lượng token (triệu) |
| :--- | :---: | :---: |
| General Instructions | 60.6% | 236 |
| Domain Expert | 12.8% | 50 |
| Math | 6.7% | 26 |
| Roleplaying | 6.1% | 24 |
| Coding | 4.5% | 18 |
| Tool Use, Agentic, and RAG | 4.3% | 17 |
| Content Generation | 3.0% | 12 |
| Steering and Alignment | 2.5% | 10 |
| **Tổng cộng** | **100.0%** | **390** |

## Vai trò và Đặc điểm kỹ thuật
Sự phân bổ dữ liệu trong **Hermes 3 SFT Dataset** phản ánh mục tiêu đa năng của [[AI Hermes (Nous Research)]]:
- **General Instructions**: Chiếm tỷ trọng lớn nhất (60.6%), đóng vai trò nền tảng cho khả năng hiểu và thực hiện mệnh lệnh đa dạng.
- **Domain Expert và Math**: Cung cấp 76 triệu token dữ liệu chất lượng cao để tăng cường tri thức chuyên sâu và khả năng giải quyết vấn đề logic.
- **Tool Use, Agentic, and RAG**: Dù chiếm 4.3%, hạng mục này cực kỳ quan trọng cho việc phát triển [[AI Agent]], hỗ trợ các quy trình [[Agentic RAG]] và khả năng gọi hàm chính xác.
- **Steering and Alignment**: Cung cấp 10 triệu token để điều chỉnh hành vi mô hình, tạo tiền đề cho các giai đoạn tối ưu hóa sau này như [[Hermes 3 DPO]].
- **Coding và Content Generation**: Đảm bảo mô hình có khả năng hỗ trợ lập trình và sáng tạo nội dung văn bản một cách tự nhiên.

Việc tập trung vào tỷ lệ output token cao ($69\%$) giúp mô hình học được cách trình bày lời giải và phản hồi một cách chi tiết, giảm thiểu hiện tượng [[Hallucination (LLM)]] và tăng cường độ tin cậy trong các hệ thống [[Advanced RAG]].

## Liên quan
- [[OpenHermes (Dataset)]]
- [[OpenHermes-2.5 Dataset và Cấu trúc Dữ liệu Tổng quan]]
- [[Hermes 3 (LLM) — Bảng số liệu (nguồn)]]