---
type: concept
aliases:
- HippoRAG
source_count: 1
sources:
- 2026-07-23_240514831_HippoRAG
status: draft
summary: Phương pháp truy hồi tăng cường lấy cảm hứng từ cấu trúc bộ nhớ con người,
  tối ưu hóa truy vấn đa chặng bằng cách mô phỏng vùng hải mã.
tags:
- type/concept
updated: '2026-10-03'
---

# Hippocampus (HippoRAG)

Hippocampus (HippoRAG) (hoặc HippoRAG) là phương pháp truy hồi tăng cường thế hệ mới lấy cảm hứng từ cấu trúc bộ nhớ dài hạn của con người, tích hợp các thành phần mô phỏng vùng [[Neocortex (HippoRAG)]] và vùng đệm vỏ não để tối ưu hóa truy vấn đa chặng ([[Multi-hop Question Answering (QA)]]).

## Cơ chế Sinh học và Nguyên lý Hoạt động
Hệ thống trí nhớ con người được cấu thành từ ba thành phần chính, chịu trách nhiệm thực hiện hai tiến trình cốt lõi là phân tách mẫu (pattern separation) và hoàn thiện mẫu (pattern completion). Trong đó, tiểu vùng CA3 sub-region thực thi một mạng lưới nơ-ron kết nối dày đặc, đóng vai trò cốt lõi cho các hệ thống bộ nhớ phụ thuộc ngữ cảnh. Hippocampus (HippoRAG) mô phỏng trực tiếp nguyên lý này bằng cách kết hợp một mạng lưới các mối liên kết (web of associations) trong chỉ mục hải mã và [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] tìm kiếm đồ thị để xác định mức độ liên quan và truy hồi văn bản. 

Phương pháp này sử dụng toàn bộ các thành phần có sẵn (off-the-shelf) mà không cần huấn luyện thêm bất kỳ trọng số nào. Khi tích hợp kiến thức mới, Hippocampus (HippoRAG) có thể cập nhật liên tục bằng cách đơn giản là thêm các cạnh mới vào [[Knowledge Graph|đồ thị tri thức]] của nó. Quá trình lập chỉ mục (indexing process) tạo ra một ma trận $P$ có kích thước $|N| cụm \times |P|$ văn bản, biểu diễn tần suất xuất hiện của mỗi cụm danh từ (noun phrase) trong từng đoạn văn bản.

## Thuật toán Truy hồi và Tối ưu hóa Đồ thị
Để mô phỏng quá trình tìm kiếm đồ thị hiệu quả trong truy hồi trực tuyến (online retrieval), Hippocampus (HippoRAG) tận dụng Personalized [[PageRank]] algorithm (PPR). Thuật toán PPR này được chạy trên hệ thống phần cứng gồm hai bộ vi xử lý AMD EPYC 7513 32-Core. Hệ số giảm chấn (damping factor) của PPR được thiết lập cố định ở mức $0.5$.

Bên cạnh đó, các siêu tham số cấu hình chính trong quá trình vận hành bao gồm ngưỡng đồng nghĩa $\tau$ (synonymy threshold) được đặt ở mức $0.8$, và LLM mặc định sử dụng là GPT-3.5-turbo-1106 với nhiệt độ (temperature) bằng $0$.

## Đánh giá Hiệu năng và Benchmark Đa Chặng
Hippocampus (HippoRAG) vượt trội hơn các phương pháp tối tân hiện nay (state-of-the-art) với mức cải thiện lên tới 20% trên các bài toán hỏi đáp đa chặng. Cấu hình đọc QA (QA reader) sử dụng top 5 đoạn văn bản được truy hồi làm ngữ cảnh kèm theo chiến lược prompt 1-shot [[Chain-of-Thought]] (CoT). Số bước suy luận tối đa được thiết lập là 2 cho [[HotpotQA (Benchmark)]] và [[2WikiMultiHopQA (Benchmark)]], trong khi đối với [[MuSiQue (Benchmark)]], số bước suy luận tối đa được ấn định là 4.

Các đánh giá thực nghiệm trên các bộ dữ liệu quy mô lớn thể hiện qua bảng so sánh hiệu năng của Hippocampus (HippoRAG) khi kết hợp với ColBERTv2:

| Bộ dữ liệu Benchmark | Số lượng Đoạn văn | Số lượng Node Độc lập | Recall@2 (%) | Recall@5 (%) |
| :--- | :--- | :--- | :--- | :--- |
| [[MuSiQue (Benchmark)]] | 11,656 | 91,729 | 40.9 | 51.9 |
| [[2WikiMultiHopQA (Benchmark)]] | 6,119 | 42,694 | 70.7 | 89.1 |
| [[HotpotQA (Benchmark)]] | 9,221 | 82,157 | 60.5 | 77.7 |

Về mặt chi phí và tốc độ truy hồi trực tuyến, phương pháp truy hồi một bước (single-step retrieval) của Hippocampus (HippoRAG) rẻ hơn từ 10 đến 30 lần và nhanh hơn từ 6 đến 13 lần so với các phương pháp truy hồi lặp đi lặp lại như [[IRCoT (Iterative Retrieval with Chain-of-Thought)]]. Khi kết hợp đồng thời với [[IRCoT (Iterative Retrieval with Chain-of-Thought)]], Hippocampus (HippoRAG) mang lại mức cải thiện bổ sung lên tới 4% và 20% trên cùng một tập dữ liệu. Khoảng cách hiệu năng về độ bao phủ toàn bộ (all-recall) sử dụng top 5 văn bản giữa Hippocampus (HippoRAG) và ColBERTv2 tăng thêm từ 3% đến 6% trên MuSiQue và từ 20% đến 38% trên 2WikiMultiHopQA.

## Phân tích Lỗi và Nền tảng Tham chiếu
Trong quá trình phân tích 100 trường hợp lỗi của Hippocampus (HippoRAG) trên tập dữ liệu MuSiQue:
- Các giới hạn về [[Named entity recognition|Nhận dạng Thực thể]] Có tên (NER limitations) chiếm **48%** tổng số lỗi.
- [[Open Information Extraction (OpenIE)|Trích xuất thông tin mở]] (OpenIE) không chính xác hoặc bị thiếu chiếm **28%** số lỗi.
- Thuật toán Personalized [[PageRank]] algorithm (PPR) đóng góp **24%** số lỗi còn lại.

Nghiên cứu này nhận được sự tài trợ một phần từ các quỹ NSF OAC 2112606, NIH R01LM014199, ARL W911NF2220144 và Cisco. Các công trình học thuật nền tảng liên quan bao gồm hướng dẫn nghiên cứu mô hình ngôn ngữ và [[Knowledge Graph|đồ thị tri thức]] của Pan et al., cùng các công trình từ các tác giả như H. Eichenbaum, T. H. Haveliwala, và ColBERTv2.

## Liên quan
- [[Hybrid Retrieval (GraphRAG)]]
- [[RAPTOR (RAG)]]
- [[GraphRAG]]