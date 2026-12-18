---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-18
status: draft
source_count: 1
---

# Phương pháp Curricula Học Phân phối LLM Dưới Ràng buộc Hiếm — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp Curricula Học Phân phối LLM Dưới Ràng buộc Hiếm]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Khi yêu cầu LLM tạo văn bản tuân thủ các ràng buộc hiếm xuất hiện (như rào cản từ vựng phức tạp hoặc tiêu chí cá nhân hóa khắc nghiệt), các phương pháp tinh chỉnh chính sách phân phối (DPG) thường bị sụp đổ do không nhận được tín hiệu hồi đáp (reward sparsity). 
Nghiên cứu đề xuất chiến lược học theo giáo trình dựa trên phân vị. Thay vì ép mô hình đạt ngay mục tiêu khó, hệ thống tạo ra các mục tiêu trung gian dựa trên điểm số từ một bộ kiểm tra (verifier). Mô hình sẽ học qua từng nấc thang: biến thể *DPG-Step-Threshold* siêu dần ngưỡng điểm qua các phân vị trên, trong khi *DPG-Step-Moment* tăng dần các momen điểm số của mô hình gốc. Thử nghiệm với các ràng buộc từ vựng có tỷ lệ xuất hiện tự nhiên chỉ $10^{-6}$ chứng minh phương pháp này giúp mô hình tiệm cận phân phối mục tiêu một cách ổn định mà không làm biến dạng năng lực sinh ngữ cảnh.

---

## Nguồn (1)
- [[2026-12-18_radar_Climbing_the_Ladder_Quantile-b|Climbing the Ladder: Quantile-based Curricula for the Distributional Approximation of LLMs under Rare Constraints]] · [link](https://arxiv.org/abs/2612.26885) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
