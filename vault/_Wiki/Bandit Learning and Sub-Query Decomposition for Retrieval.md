---
type: concept
source_count: 1
sources:
- '[[2026-07-23_251018633_QueryDecomp-Bandit|2026-07-23 251018633 QueryDecomp-Bandit]]'
status: draft
tags:
- type/concept
updated: '2026-09-18'
summary: Khung phương pháp tích hợp học tập băng-địt và phân rã truy vấn phụ để tối
  ưu hóa độ chính xác khi truy hồi tài liệu phức tạp.
aliases:
- Query Decomposition for RAG- Balancing Exploration-Exploitation
---

# Bandit Learning and Sub-Query Decomposition for Retrieval

Khung phương pháp tích hợp học tập băng-địt (bandit learning) và phân rã truy vấn phụ cấp tầng (hierarchical sub-query decomposition) nhằm tối ưu hóa độ chính xác và độ đa dạng khi truy hồi tài liệu từ các tập dữ liệu đa ngôn ngữ và phức tạp.

## Phương pháp và Công thức Toán học

Việc ước tính độ liên quan của tài liệu dựa trên thông tin thứ hạng (rank information) và phán quyết của con người mang lại mức tăng 35% về độ chính xác ở cấp độ tài liệu (document-level precision) cùng với mức tăng 15% chỉ số $\alpha\text{-nDCG}$. Trong khi đó, việc ước tính phân phối Bernoulli giúp thúc đẩy các ước tính độ liên quan tăng thêm 17% so với phương pháp đi tuần tự theo danh sách đã được xếp hạng. Khi xem xét phương phân rã truy vấn phụ đa cấp (multi-level sub-query decomposition), phương pháp này đem lại mức tăng độ chính xác 30% so với việc chọn toàn bộ tài liệu từ một mức phân rã đơn lẻ.

Thuật toán chính thực hiện Lấy mẫu Thompson trong Không gian Rời rạc (Algorithm 1) sử dụng các truy vấn phụ $S = \{s_1, \dots, s_K\}$ cùng với một ngân sách tài nguyên $b$. 

Chính sách phần thưởng nhận biết tính đa dạng dựa trên giới hạn cận trên tin cậy kết hợp Bernoulli top-$k$ được định nghĩa trong phương trình sau:
\[
r(a_t, n)
\]
trong đó công thức này kết hợp đồng thời độ liên quan, tính mới dựa trên độ tương tự cô-sin ([[Cosine similarity]] novelty), và một số hạng giới hạn cận trên tin cậy (upper confidence bound term).

Các siêu tham số được lựa chọn cho khung huấn luyện bao gồm số lượng quan sát tối thiểu $n = 4$, ngưỡng thông tin $\tau = 0.77$, và hệ số kế thừa $\lambda = 0.91$. Riêng đối với chính sách phần thưởng lõm đa dạng (diversity concave reward policy), các siêu tham số được thiết lập lần lượt là $a = 5$ và $b = 15$.

## Hiệu năng Thực nghiệm và So sánh Dataset

Các thử nghiệm diện rộng đã được triển khai trên hai tập dữ liệu lớn là [[NeuCLIR Dataset]] và [[ResearchyQuestions Dataset]]. Cụ thể, tập dữ liệu [[NeuCLIR Dataset]] chứa khoảng 3 triệu tài liệu tiếng Trung, 5 triệu tài liệu tiếng Nga và 2 triệu tài liệu tiếng Persian (Ba Tư). Độ dài trung bình của mỗi yêu cầu người dùng trên [[NeuCLIR Dataset]] là $51.95 \pm 19.46$ từ. Trong quy trình xử lý, các yêu cầu này được phân rã thành $k = 16$ truy vấn phụ thông qua các lệnh gọi LLM (sử dụng các prompt chuyên biệt như prompt 6 và prompt 7), sau đó công cụ tìm kiếm tiến hành truy hồi $n = 10$ tài liệu cho mỗi truy vấn phụ được sinh ra. Ngược lại, tập [[ResearchyQuestions Dataset]] bao gồm 100 nghìn câu hỏi phức tạp từ Bing có tính phi sự kiện, đa góc nhìn và đòi hỏi phải phân rã; phiên bản cuối cùng dùng cho đánh giá thực nghiệm rút gọn còn 140 trường hợp.

Bảng dưới đây tổng hợp hiệu suất của các chính sách khai thác (exploitation) và khám phá (exploration) trên các benchmark:

| Chiến lược / Chính sách | Tập dữ liệu ([[NeuCLIR Dataset]]) | Tập dữ liệu ([[ResearchyQuestions Dataset]]) | Ghi chú & Ngân sách tài liệu |
| :--- | :--- | :--- | :--- |
| Chính sách chỉ khai thác (Exploitation-only) | Độ chính xác: $0.57$ | Độ chính xác: $0.14$ | Đánh giá trên tập dữ liệu gốc |
| Chính sách chỉ khám phá (Exploration-only) | Độ chính xác: $0.55$ | Độ chính xác: $0.14$ | Đánh giá trên tập dữ liệu gốc |
| Bernoulli top-$k$ ($k = 5$) | *Cải thiện vượt trội* | *Tối ưu hóa đa dạng* | Đạt mức tăng 24% so với biểu diễn tuần tự với ngân sách $b = 10\%$ |

Bên cạnh đó, việc lựa chọn một tập con tài liệu có liên quan giúp thúc đẩy hiệu năng sinh báo cáo ở hạ nguồn (report generation), cụ thể ghi nhận mức tăng từ 6.0–9.9% đối với độ hỗ trợ trích dẫn (citation support), 6.7–8.5% đối với độ bao phủ hạt thông tin (nugget coverage), và 7.3–9.6% đối với độ hỗ trợ câu (sentence support). Các báo cáo tiếp tục được tạo trên [[NeuCLIR Dataset|NeuCLIR24]] bằng cách sử dụng các tập con tài liệu được truy hồi bởi các chính sách với ngân sách $b = [20\%; 30\%]$.

## Tài trợ và Công nhận Nghiên cứu

Nghiên cứu này nhận được sự hỗ trợ một phần từ Hội đồng Nghiên cứu Hà Lan (Dutch Research Council (NWO)) thông qua các mã dự án 024.004.022, NWA.1389.20.183 và KICH3.LTP.20.006. Ngoài ra, nghiên cứu cũng nhận được tài trợ từ Liên minh Châu Âu (European Union) theo các thỏa thuận tài trợ số 101070212 và số 101201510.

## Liên quan
- [[Information retrieval]]
- [[GraphRAG]]
- [[Bản đồ — Các biến thể RAG SOTA]]
- [[Bản đồ — Các biến thể RAG SOTA]]

## Cập nhật [2026-09-18]

Trang này mô tả việc áp dụng khung [[Multi-Armed Bandit (MAB)]] để tối ưu hóa [[Query Decomposition (RAG)]] và truy hồi tài liệu theo ngân sách hạn hẹp.

## Liên quan
- [[qmd]]
- [[GraphRAG]]
- Bandit Learning and Sub-Query Decomposition for Retrieval
- [[Multimodal RAG]]
- [[Re-ranking (RAG)]]
- [[Query Rewriting (RAG)]]