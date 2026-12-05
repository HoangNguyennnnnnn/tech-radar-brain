---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250419413_Mem0_Building_Production-Ready
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
updated: '2026-12-06'
status: draft
source_count: 2
aliases: ["ReadAgent (EN)", "Phương pháp ReadAgent / Tác tử đọc ReadAgent (VI)"]
summary: "ReadAgent là hệ thống AI Agent xử lý tài liệu lớn nhờ mô phỏng hành vi đọc hiểu, cô đọng bộ nhớ và tra cứu tương tác của con người."
---

# ReadAgent

**ReadAgent** là một hệ thống [[AI Agent]] chuyên xử lý các tài liệu văn bản quy mô lớn dựa trên mô phỏng hành vi đọc hiểu, cô đọng bộ nhớ và tra cứu tương tác của con người.

- **Loại thực thể**: Hệ thống / Tác tử [[Large Language Model]]
- **Tên gọi / Bí danh (Aliases)**: ReadAgent, Read Agent
- **Type**: Concept / Method (Phương pháp quản lý bộ nhớ cho [[Large Language Model]])
- **Summary**: Phương pháp bộ nhớ và truy xuất cho [[Large Language Model]] với dữ liệu hiệu năng lưu trữ, thời gian truy xuất theo kích thước bộ nhớ và kết quả đánh giá trên hai biến thể `GPT-4o-mini ReadAgent` và `GPT-4o ReadAgent`.
- **Aliases**: ReadAgent (EN), Phương pháp ReadAgent / Tác tử đọc ReadAgent (VI)

## Tổng quan và Khả năng Xử lý

ReadAgent giải quyết các giới hạn về độ dài tài liệu mà [[Large Language Model]] thông thường gặp phải bằng cách tiếp cận theo từng giai đoạn nhận thức. Hệ thống đạt hiệu năng ấn tượng với khả năng xử lý tài liệu có độ dài lên tới 20 lần so với cửa sổ ngữ cảnh chuẩn của mô hình nền tảng.

## Kiến trúc và Cơ chế Vận hành

Cơ chế hoạt động của ReadAgent được tổ chức thành các thành phần chính:

| Giai đoạn / Cơ chế | Vai trò và Cách thức thực hiện |
| :--- | :--- |
| **Episode Pagination** | Thực hiện phân đoạn văn bản tại các ranh giới nhận thức tự nhiên thay vì áp dụng phương pháp cắt văn bản ngẫu nhiên. |
| **Memory Gisting** | Tóm tắt ngắn gọn từng đoạn văn bản đã phân chia, nhằm giảm số lượng token tiêu thụ nhưng vẫn bảo toàn nguyên vẹn ý nghĩa cốt lõi của nội dung. |
| **Interactive Lookup** | Đóng vai trò tra cứu tương tác, chỉ tiến hành truy xuất các đoạn văn bản gốc có liên quan nhất khi nhận được câu hỏi để đưa ra câu trả lời. |

## Hiệu năng bộ nhớ và thời gian truy xuất

Khi mở rộng quy mô kích thước bộ nhớ (memory size) qua bốn mức từ `1,000` đến `1,000,000`, phương pháp **ReadAgent** ghi nhận mức sử dụng dung lượng bộ nhớ và thời gian truy xuất (tính theo $\mu\text{s}$) tăng dần theo từng bậc quy mô:

| Kích thước bộ nhớ | Dung lượng sử dụng bộ nhớ | Thời gian truy xuất ($\mu\text{s}$) |
| :--- | :--- | :--- |
| 1,000 | 1.46 MB | $43.62 \pm 8.47\ \mu\text{s}$ |
| 10,000 | 14.65 MB | $484.45 \pm 93.86\ \mu\text{s}$ |
| 100,000 | 146.48 MB | $6,682.22 \pm 111.63\ \mu\text{s}$ |
| 1,000,000 | 1464.84 MB | $120,069.68 \pm 1,673.39\ \mu\text{s}$ |

## Đánh giá trên các biến thể mô hình

Hiệu năng của phương pháp **ReadAgent** được ghi nhận trên hai thực thể cấu hình mô hình là **GPT-4o-mini ReadAgent** và **GPT-4o ReadAgent** qua năm nhóm tác vụ (`Multi Hop`, `Temporal`, `Open Domain`, `Single Hop` và `Adversial`) dựa trên hai chỉ số là [[METEOR]] và `SBERT`.

### GPT-4o-mini ReadAgent

Sử dụng `GPT-4o-mini` kết hợp với phương pháp **ReadAgent**, biến thể **GPT-4o-mini ReadAgent** đạt các kết quả sau:

- **Multi Hop:** [[METEOR]] `5.46`, `SBERT` `28.67`
- **Temporal:** [[METEOR]] `4.76`, `SBERT` `45.07`
- **Open Domain:** [[METEOR]] `3.69`, `SBERT` `26.72`
- **Single Hop:** [[METEOR]] `8.01`, `SBERT` `26.78`
- **Adversial:** [[METEOR]] `8.38`, `SBERT` `15.20`

### GPT-4o ReadAgent

Khi triển khai `GPT-4o` cùng phương pháp **ReadAgent**, biến thể **GPT-4o ReadAgent** ghi nhận các mức điểm như sau:

- **Multi Hop:** [[METEOR]] `7.86`, `SBERT` `37.41`
- **Temporal:** [[METEOR]] `3.76`, `SBERT` `26.22`
- **Open Domain:** [[METEOR]] `4.42`, `SBERT` `30.75`
- **Single Hop:** [[METEOR]] `9.36`, `SBERT` `31.37`
- **Adversial:** [[METEOR]] `5.47`, `SBERT` `12.34`

### Bảng so sánh hai biến thể ReadAgent

| Biến thể | Multi Hop (METEOR / SBERT) | Temporal (METEOR / SBERT) | Open Domain (METEOR / SBERT) | Single Hop (METEOR / SBERT) | Adversial (METEOR / SBERT) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GPT-4o-mini ReadAgent** | 5.46 / 28.67 | 4.76 / 45.07 | 3.69 / 26.72 | 8.01 / 26.78 | 8.38 / 15.20 |
| **GPT-4o ReadAgent** | 7.86 / 37.41 | 3.76 / 26.22 | 4.42 / 30.75 | 9.36 / 31.37 | 5.47 / 12.34 |

## Liên quan
- [[MemoryBank]]

- [[A-MEM (Agentic Memory)]]
- [[Knowledge Integration (AI)]]
- [[Long-Term Memory (AI)]]
- [[METEOR]]