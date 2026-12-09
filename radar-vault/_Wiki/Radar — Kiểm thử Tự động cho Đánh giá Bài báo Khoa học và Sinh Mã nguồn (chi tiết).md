---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-09
status: draft
source_count: 3
---

# Kiểm thử Tự động cho Đánh giá Bài báo Khoa học và Sinh Mã nguồn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiểm thử Tự động cho Đánh giá Bài báo Khoa học và Sinh Mã nguồn]] · 3 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Sự phát triển của các đại lý AI trong tự động hóa quy trình phần mềm và thẩm định khoa học đang được đo lường bằng các bộ benchmark thực tế hơn. PreReviewBench thiết lập 7.292 kịch bản bài báo - tạp chí để đo năng lực sàng lọc của biên tập viên; kết quả cho thấy LLM xử lý tốt khâu kiểm tra phạm vi (scope fit) nhưng rất yếu trong việc định lượng đẳng cấp/chất lượng bài báo (caliber deficit). Trong mảng phát triển phần mềm, NL2FullStack chấm điểm các agent dựa trên 3 tầng kiểm thử khách quan (liêm chính CSDL, logic nghiệp vụ backend, nối dây giao diện); thử nghiệm cho thấy điểm yếu lớn nhất của các agent (như DeepSeek V4 Pro hay Claude) nằm ở tầng backend do tạo ra các logic chặn ghi sai lệch. Để hỗ trợ phản biện khoa học, Micro-Perturb cung cấp quy trình biến đổi dữ liệu tự động để đưa lỗi logic vào bản thảo, chỉ ra rằng các VLM hiện tại mới chỉ phát hiện được bất đồng logic rõ ràng chứ chưa nhận biết được các lỗi ngữ cảnh và phương pháp luận ẩn.

---

## Nguồn (3)
- [[2026-12-09_radar_PreReviewBench_Benchmarking_LL|PreReviewBench: Benchmarking LLMs for Editorial Desk Screening in Scholarly Publishing]] · [link](https://arxiv.org/abs/2612.11746) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_NL2FullStack_Evaluating_Data_M|NL2FullStack: Evaluating Data Modeling and Full-Stack Application Generation from Natural Language]] · [link](https://arxiv.org/abs/2612.11756) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Micro-Perturb_An_Automated_Per|Micro-Perturb: An Automated Perturbation-Based Framework for Evaluating LLMs on Table-Text Weakness Detection]] · [link](https://arxiv.org/abs/2612.13188) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
