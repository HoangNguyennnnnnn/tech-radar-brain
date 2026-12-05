---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
- 2026-06-21_250419413_Mem0_Building_Production-Ready
updated: '2026-12-06'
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

- **Loại thực thể (Type):** Dataset / Benchmark / Method
- **Tên gọi khác (Aliases):** LoCoMo, LoCoMo dataset, Tập dữ liệu LoCoMo, LOCOMO Dataset, LOCOMO Benchmark, Bộ dữ liệu LOCOMO, Local Context Memory, Phương pháp LoCoMo, Bộ nhớ Ngữ cảnh Cục bộ
- **Tóm tắt (Summary):** LoCoMo vừa là tập dữ liệu chuẩn hóa dạng hội thoại nhiều phiên quy mô dài hạn, vừa là phương pháp và khung quản lý bộ nhớ ngữ cảnh (Local Context Memory) dùng làm chuẩn đối chiếu cho các hệ thống [[Long-Term Memory (AI)]] và [[Large Language Model|mô hình ngôn ngữ lớn]]. Tập dữ liệu gồm 7,512 cặp câu hỏi-đáp trải dài tối đa 35 phiên với độ dài trung bình 9K token mỗi đoạn hội thoại, được sử dụng để đánh giá các kiến trúc bộ nhớ như [[A-MEM (Agentic Memory)]], [[MemGPT]], [[ReadAgent]] và [[MemoryBank]].

## Tổng quan và Thông số Kỹ thuật

Trong hệ sinh thái đánh giá khả năng ghi nhớ dài hạn, LoCoMo đóng vai trò là một tập dữ liệu chuẩn (benchmark) đồng thời là một phương pháp đối chiếu (baseline method). Bộ dữ liệu được thiết kế xoay quanh các cấu trúc hội thoại nhiều phiên với quy mô ngữ cảnh lớn và khối lượng truy vấn phong phú:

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

## Kiến trúc Quản lý Bộ nhớ Ngữ cảnh

Khi xét dưới dạng một khung phương pháp (Local Context Memory), LoCoMo được thiết kế để tách biệt và quản lý hai lớp bộ nhớ chính trong một hệ thống hội thoại AI:
- **Bộ nhớ ngắn hạn (short‑term memory):** Lưu trữ bản tóm tắt nhanh của mỗi phiên, cho phép mô hình truy cập ngay các thông tin vừa mới được tạo ra mà không cần tính toán lại toàn bộ lịch sử.
- **Bộ nhớ dài hạn (long‑term memory):** Nhận các *observations* từ các phiên ngắn hạn, gắn kèm **tham chiếu** (reference) tới lượt hội thoại gốc, và lưu trữ chúng một cách bền vững để tái sử dụng trong các tương tác sau.

Đặc điểm nổi bật của kiến trúc LoCoMo là **đồ thị sự kiện thời gian** (temporal event graph) được nhúng vào cấu trúc bộ nhớ. Đồ thị này mô hình hoá các sự kiện đời người (ví dụ: sinh nhật, quyết định quan trọng) và các mối quan hệ nhân quả giữa chúng, cho phép hệ thống **truy vết** (traceability) và **định hướng** (causal reasoning) qua các phiên hội thoại khác nhau. Nhờ vậy, khi người dùng hỏi về một sự kiện trong quá khứ, LoCoMo có thể nhanh chóng truy xuất các nút liên quan trong đồ thị, cung cấp câu trả lời có ngữ cảnh sâu hơn và giảm thiểu hiện tượng [[Hallucination (LLM)|hallucination]].

Việc lưu trữ tham chiếu tới lượt hội thoại trong bộ nhớ dài hạn giúp duy trì tính truy xuất được (retrievability) và độ tin cậy (reliability) của thông tin, đồng thời hỗ trợ các mô-đun như [[MemoryBank]], [[A-MEM (Agentic Memory)]], và các hệ thống RAG (Retrieval‑Augmented Generation) khác trong việc kết hợp (fusion) dữ liệu lịch sử với ngữ cảnh hiện tại. Kiến trúc này góp phần giải quyết một phần vấn đề **[[Lost in the Middle Problem|Lost in the Middle]]** và **[[Context Bottleneck]]**, tạo nền tảng cho các mô hình [[Long-Context Language Model Inference]] và [[Agentic RAG]] duy trì mạch truy vấn dài hạn mà không mất thông tin quan trọng.

## Phân loại Câu hỏi Đánh giá

Hệ thống 7,512 cặp câu hỏi-đáp trong LoCoMo được phân chia thành 5 danh mục/thể loại đánh giá chính nhằm kiểm tra các khía cạnh suy luận khác nhau:
- **Single-hop (Single Hop):** Các câu hỏi [[Information retrieval|truy xuất thông tin]] trực tiếp từ một điểm dữ liệu duy nhất trong ngữ cảnh.
- **Multi-hop (Multi Hop):** Các câu hỏi đòi hỏi kết nối nhiều mẩu thông tin phân tán qua các lượt thoại khác nhau.
- **Temporal:** Các câu hỏi liên quan đến suy luận trình tự thời gian và sự thay đổi trạng thái theo thời gian.
- **Open-domain (Open Domain):** Các câu hỏi mở rộng liên hệ với tri thức miền rộng hơn trong bối cảnh cuộc đối thoại.
- **Adversarial (viết dạng *Adversial* trong một số bảng mở rộng):** Các câu hỏi thử thách/đối kháng được tích hợp trong các kịch bản đánh giá mở rộng đối chiếu hiệu năng mô hình. Ban đầu trong thiết kế cốt lõi của bộ dữ liệu gốc, loại câu hỏi đối kháng bị loại bỏ do không có đáp án chuẩn để đối chiếu và chấm điểm tự động, nhưng sau đó đã được bổ sung vào bộ benchmark đối chiếu chuẩn mực.

## Đánh giá Hiệu năng và Kết quả Thực nghiệm

Khi đóng vai trò là một phương pháp thực thi trên các mô hình nền như GPT-4o-mini, GPT-4o hay Claude 3.5 Haiku, LoCoMo được đặt lên bàn cân cùng các kiến trúc bộ nhớ khác như [[ReadAgent]], [[MemoryBank]], [[MemGPT]] và [[A-MEM (Agentic Memory)]]. Các chỉ số đánh giá chính bao gồm [[F1 Score]], [[BLEU]], [[METEOR]], [[Sentence-BERT|SBERT]], xếp hạng trung bình và độ dài token trung bình tiêu thụ. Theo ghi nhận đánh giá đối với các mô hình dựa trên GPT, [[A-MEM (Agentic Memory)]] đạt hiệu năng ít nhất gấp đôi so với LoCoMo và [[MemGPT]] trong các nhiệm vụ Multi‑Hop.

### So sánh Hiệu năng trên Nền tảng GPT-4o-mini

Trên mô hình nền GPT-4o-mini, khi đánh giá bằng chỉ số [[F1 Score]] và [[BLEU]] qua 5 thể loại câu hỏi của tập dữ liệu LoCoMo, phương pháp LoCoMo đạt độ dài token trung bình là 16,910 — tương đương mức tiêu thụ ngữ cảnh của [[MemGPT]] (16,977 token) nhưng cao hơn nhiều so với [[A-MEM (Agentic Memory)]] (2,520 token), [[ReadAgent]] (643 token) và [[MemoryBank]] (432 token). Phương pháp LoCoMo đồng hạng nhì về xếp hạng trung bình với [[MemGPT]] ở mức 2.4 cho cả F1 và BLEU (đứng sau [[A-MEM (Agentic Memory)]] ở mức 1.2), đồng thời dẫn đầu ở hạng mục Adversarial với F1 đạt 69.23 và BLEU đạt 68.75.

| Phương pháp (GPT-4o-mini) | Multi Hop (F1 / BLEU) | Temporal (F1 / BLEU) | Open Domain (F1 / BLEU) | Single Hop (F1 / BLEU) | Adversarial (F1 / BLEU) | Xếp hạng TB (F1 / BLEU) | Độ dài token TB |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LoCoMo** | 25.02 / 19.75 | 18.41 / 14.77 | 12.04 / 11.16 | 40.36 / 29.05 | 69.23 / 68.75 | 2.4 / 2.4 | 16,910 |
| **[[ReadAgent]]** | 9.15 / 6.48 | 12.60 / 8.87 | 5.31 / 5.12 | 9.67 / 7.66 | 9.81 / 9.02 | 4.2 / 4.2 | 643 |
| **[[MemoryBank]]** | 5.00 / 4.77 | 9.68 / 6.99 | 5.56 / 5.94 | 6.61 / 5.16 | 7.36 / 6.48 | 4.8 / 4.8 | 432 |
| **[[MemGPT]]** | 26.65 / 17.72 | 25.52 / 19.44 | 9.15 / 7.44 | 41.04 / 34.34 | 43.29 / 42.73 | 2.4 / 2.4 | 16,977 |
| **[[A-MEM (Agentic Memory)]]** | 27.02 / 20.09 | 45.85 / 36.67 | 12.14 / 12.00 | 44.65 / 37.06 | 50.03 / 49.47 | 1.2 / 1.2 | 2,520 |

### So sánh Hiệu năng trên Nền tảng GPT-4o

Khi chuyển sang mô hình nền GPT-4o, phương pháp LoCoMo giữ nguyên độ dài token trung bình ở mức 16,910 (so với 16,987 của [[MemGPT]], 1,216 của [[A-MEM (Agentic Memory)]], 805 của [[ReadAgent]] và 569 của [[MemoryBank]]). Trên nền tảng này, thứ hạng trung bình của LoCoMo cải thiện lên mức 2.0 cho cả [[F1 Score]] và [[BLEU]], vượt qua [[MemGPT]] (2.4), [[ReadAgent]] (4.0) và [[MemoryBank]] (5.0), chỉ xếp sau [[A-MEM (Agentic Memory)]] (1.6). Đặc biệt, LoCoMo đạt kết quả cao ở hạng mục Single Hop (F1 61.56, BLEU 54.19) và Adversarial (F1 52.61, BLEU 51.13), trong khi các điểm số tại Temporal giảm xuống còn F1 9.09 và BLEU 5.78.

| Phương pháp (GPT-4o) | Multi Hop (F1 / BLEU) | Temporal (F1 / BLEU) | Open Domain (F1 / BLEU) | Single Hop (F1 / BLEU) | Adversarial (F1 / BLEU) | Xếp hạng TB (F1 / BLEU) | Độ dài token TB |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LoCoMo** | 28.00 / 18.47 | 9.09 / 5.78 | 16.47 / 14.80 | 61.56 / 54.19 | 52.61 / 51.13 | 2.0 / 2.0 | 16,910 |
| **[[ReadAgent]]** | 14.61 / 9.95 | 4.16 / 3.19 | 8.84 / 8.37 | 12.46 / 10.29 | 6.81 / 6.13 | 4.0 / 4.0 | 805 |
| **[[MemoryBank]]** | 6.49 / 4.69 | 2.47 / 2.43 | 6.43 / 5.30 | 8.28 / 7.10 | 4.42 / 3.67 | 5.0 / 5.0 | 569 |
| **[[MemGPT]]** | 30.36 / 22.83 | 17.29 / 13.18 | 12.24 / 11.87 | 60.16 / 53.35 | 34.96 / 34.25 | 2.4 / 2.4 | 16,987 |
| **[[A-MEM (Agentic Memory)]]** | 32.86 / 23.76 | 39.41 / 31.23 | 17.10 / 15.84 | 48.43 / 42.97 | 36.35 / 35.53 | 1.6 / 1.6 | 1,216 |

### Đánh giá theo Chỉ số METEOR và SBERT cho Phương pháp LoCoMo

Ngoài [[F1 Score]] và [[BLEU]], hai biến thể cấu hình **GPT-4o-mini LoCoMo** và **GPT-4o LoCoMo** còn được đánh giá chi tiết bằng các chỉ số ngữ nghĩa là [[METEOR]] và SBERT qua cả 5 thể loại câu hỏi. Với GPT-4o-mini kết hợp phương pháp LoCoMo, điểm số cao nhất rơi vào nhóm Adversial (Adversarial) với METEOR 63.28 và SBERT 71.93; trong khi GPT-4o kết hợp phương pháp LoCoMo lại đạt đỉnh ở nhóm Single Hop với METEOR 53.39 và SBERT 73.40.

| Biến thể mô hình + LoCoMo | Multi Hop (METEOR / SBERT) | Temporal (METEOR / SBERT) | Open Domain (METEOR / SBERT) | Single Hop (METEOR / SBERT) | Adversial (METEOR / SBERT) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **GPT-4o-mini LoCoMo** | 15.81 / 47.97 | 7.61 / 52.30 | 8.16 / 35.00 | 40.42 / 57.78 | 63.28 / 71.93 |
| **GPT-4o LoCoMo** | 16.34 / 53.82 | 7.21 / 32.15 | 8.98 / 43.72 | 53.39 / 73.40 | 47.72 / 56.09 |

### Kết quả Thực nghiệm trên Nền tảng Claude 3.5 Haiku

Trong thí nghiệm sử dụng mô hình nền **Claude 3.5 Haiku**, kết quả thực nghiệm của phương pháp LoCoMo (LoCoMo (Claude 3.5 Haiku)) được ghi nhận chi tiết qua 10 chỉ số tương ứng:

| Cột 1 | Cột 2 | Cột 3 | Cột 4 | Cột 5 | Cột 6 | Cột 7 | Cột 8 | Cột 9 | Cột 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 11.34 | 8.21 | 3.29 | 2.69 | 3.79 | 3.58 | 14.01 | 12.57 | 7.37 | 7.12 |

## Liên quan
- [[Self-Controlled Memory]]
- [[LCLM Architecture Search and Training Datasets]]
- [[LongBench (Benchmark)]]
- [[DialSim]]
- [[Long-Term Memory (AI)]]
- [[Mem0g|Mem0^g]]
- [[Mem0 — Bảng số liệu (nguồn)]]
- [[ReadAgent]]
- [[MemoryBank]]
- [[A-MEM (Agentic Memory)]]
- [[Agentic RAG]]
- [[Long-Context Language Model Inference]]
- [[Hallucination (LLM)]]
- [[MemGPT]]
- [[F1 Score]]
- [[BLEU]]
- [[METEOR]]