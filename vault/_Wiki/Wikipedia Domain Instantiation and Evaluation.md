---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Wikipedia Domain Instantiation and Evaluation

- **Type:** Nghiên cứu Thực nghiệm Miền Bách khoa toàn thư
- **Summary:** Đánh giá thực nghiệm mô hình [[Online WiCER framework]] trên cơ sở dữ liệu chỉnh sửa bản sửa đổi Wikipedia, sử dụng Tỷ lệ Chỉnh sửa Bất thường (AER) để phân tích động lực học cập nhật tri thức.
- **Aliases:** Wikipedia Domain Instantiation, Wikipedia Domain Evaluation, Wikipedia Domain Instantiation and Evaluation

## Tập dữ liệu và Phương pháp Đánh giá AER
Miền Wikipedia thu thập siêu dữ liệu bản sửa đổi cho 25 thực thể thuộc năm danh mục trong cửa sổ hai năm từ 2024 đến 2025. Đánh giá QA cuối cùng trên 119 cặp khớp sử dụng Tỷ lệ Chỉnh sửa Bất thường (Abnormal Edit Ratio - AER) làm vận tốc chỉnh sửa được chuẩn hóa theo lát cắt ngang (cross-sectionally normalized edit velocity). 

Trong thực nghiệm này, hiện tượng thiên vị lựa chọn thực thể (entity selection bias) đã xuất hiện do việc lựa chọn trước 25 bài báo có tốc độ chỉnh sửa cao. Các chiến lược truy hồi và biên dịch trong môi trường này bao gồm:
- **No Wiki:** Đạt điểm QA thấp nhất ở mức $3.80$.
- **FIFO và Oracle:** Đạt điểm QA tối đa ở mức $4.74 \pm 0.60$ với mẫu $N = 232$.
- **[[Online WiCER]]:** Đạt điểm QA tổng hợp là $4.57 \pm 0.74$ với mẫu $N = 119$.

## Kết quả Hối hận và So sánh Hiệu năng
Khác với miền tài chính mang lại mức hối hận âm, việc sử dụng điểm số AER trong môi trường Wikipedia tạo ra hối hận dương là $+16.0$ tổng cộng và $+0.13$ mỗi bước so với mô hình Oracle. Bối cảnh ngữ cảnh phong phú liên tục cải thiện điểm số, so sánh giữa No Wiki (đạt $3.80$) và Oracle (đạt $4.74$). 

Toàn bộ quá trình biên dịch đầy đủ trong hệ thống kế thừa các đảm bảo hội tụ của [[WiCER]], hội tụ trong tối đa 2 vòng lặp nhờ áp dụng cơ chế tinh chỉnh lấy cảm hứng từ [[CEGAR (Counterexample-Guided Abstraction Refinement)]] kết hợp [[Fact Pinning]].

## Liên quan
- [[Applied ontology]]
- [[Abnormal Edit Ratio (AER)]]
- [[BatchWiCER and Academic References]]
- [[Online WiCER]]
- [[Finance domain instantiation (Online WiCER)]]