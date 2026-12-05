---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
- 2026-06-21_250419413_Mem0_Building_Production-Ready
updated: '2026-12-05'
status: draft
source_count: 2
summary: Tập dữ liệu hội thoại nhiều phiên dài hạn, đánh giá khả năng duy trì ngữ
  cảnh và truy hồi thông tin của hệ thống bộ nhớ dài hạn cho LLM.
aliases:
- LoCoMo dataset
- Tập dữ liệu LoCoMo
- LOCOMO Benchmark
- Bộ dữ liệu LOCOMO
---

# LoCoMo

- **Loại thực thể (Type):** Entity (Dataset / Benchmark)
- **Tên gọi khác (Aliases):** LoCoMo, LoCoMo dataset, Tập dữ liệu LoCoMo, LOCOMO Dataset, LOCOMO Benchmark, Bộ dữ liệu LOCOMO
- **Tóm tắt (Summary):** LoCoMo là tập dữ liệu chuẩn hóa dạng hội thoại nhiều phiên quy mô dài hạn, phục vụ việc đánh giá khả năng duy trì ngữ cảnh và truy hồi thông tin qua các phiên tương tác phức tạp của các hệ thống [[Long-Term Memory (AI)]] và [[Large Language Model|mô hình ngôn ngữ lớn]].

## Tổng quan và Thông số Kỹ thuật

Tập dữ liệu LoCoMo được thiết kế xoay quanh các cấu trúc hội thoại nhiều phiên với quy mô ngữ cảnh lớn và khối lượng truy vấn phong phú:

- **Quy mô và cấu trúc:** Bao gồm 10 cuộc hội thoại mở rộng, mỗi cuộc hội thoại có khoảng 600 lượt thoại kéo dài lên tới 35 phiên tương tác liên tiếp.
- **Dung lượng và độ dài ngữ cảnh:** Đạt mức trung bình 9K token cho mỗi đoạn hội thoại và trung bình 26 000 token cho mỗi cuộc hội thoại hoàn chỉnh.
- **Khối lượng truy vấn đánh giá:** Cung cấp kèm theo 200 câu hỏi cho mỗi cuộc hội thoại (tổng cộng 2 000 câu hỏi đánh giá trực tiếp), với quy mô truy vấn mở rộng đạt tổng cộng 7,512 câu hỏi‑đáp trên toàn bộ tập dữ liệu.

| Chỉ số kỹ thuật | Giá trị thống kê |
| :--- | :--- |
| **Số cuộc hội thoại mở rộng** | 10 cuộc hội thoại |
| **Số lượt thoại mỗi cuộc hội thoại** | ~600 lượt thoại |
| **Số lượng phiên tối đa (Sessions)** | Tới 35 phiên |
| **Độ dài trung bình mỗi đoạn hội thoại** | 9K token |
| **Dung lượng token trung bình mỗi cuộc hội thoại** | 26 000 token |
| **Số câu hỏi đánh giá mỗi cuộc hội thoại** | 200 câu hỏi |
| **Tổng số câu hỏi đánh giá cơ bản** | 2 000 câu hỏi |
| **Tổng số câu hỏi‑đáp (Q&A)** | 7,512 câu hỏi‑đáp |

## Phân loại Câu hỏi Đánh giá

Hệ thống câu hỏi trong LoCoMo được phân chia thành nhiều danh mục nhằm kiểm tra các khía cạnh suy luận khác nhau:
- **Single-hop:** Các câu hỏi [[Information retrieval|truy xuất thông tin]] trực tiếp từ một điểm dữ liệu duy nhất trong ngữ cảnh.
- **Multi-hop:** Các câu hỏi đòi hỏi kết nối nhiều mẩu thông tin phân tán qua các lượt thoại khác nhau.
- **Temporal:** Các câu hỏi liên quan đến suy luận trình tự thời gian và sự thay đổi trạng thái theo thời gian.
- **Open-domain:** Các câu hỏi mở rộng liên hệ với tri thức miền rộng hơn trong bối cảnh cuộc đối thoại.

Trong thiết kế của bộ dữ liệu, loại câu hỏi đối kháng (adversarial questions) đã bị loại bỏ hoàn toàn do không có đáp án chuẩn để đối chiếu và chấm điểm.

## Liên quan
- [[LongBench (Benchmark)]]
- [[DialSim]]
- [[Long-Term Memory (AI)]]