---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-04
status: draft
source_count: 3
---

# Bảo mật Edge, Giám sát OOD & Dịch chuyển Cảm biến — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật Edge, Giám sát OOD & Dịch chuyển Cảm biến]] · 3 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Đánh giá độ tin cậy của mô hình AI khi triển khai trên phần cứng biên (Edge) đòi hỏi xem xét cả yếu tố độ chính xác lẫn mức tiêu thụ tài nguyên. Để giám sát OOD tại thời gian chạy (runtime), nghiên cứu sử dụng HMM mã hóa chuỗi độ nghiêm trọng kích hoạt theo từng lớp của các mạng cùng họ kiến trúc, cải thiện độ căn chỉnh trong cùng họ lên 5,25 lần và duy trì chỉ số AUROC ổn định (khoảng lệch tối đa 0,009) khi thử nghiệm trên mô hình chưa từng thấy. Ở mảng cảm biến biên, ES-Suite xây dựng bộ benchmark đa tác vụ (phát hiện, phân đoạn, captioning) phản ánh sự thay đổi thiết bị chụp, cho thấy mức tự động phơi sáng để lại khoảng trống hiệu năng lớn và độ tin cậy dự đoán không đồng nghĩa với hiệu quả chọn góc chụp. Cuối cùng, phân tích mức tiêu thụ năng lượng của IDS trên Raspberry Pi 4B/5 chỉ ra rằng năng lượng tiêu thụ của bộ phát hiện có thể suy ra từ độ trễ khi biết đặc tính nguồn thiết bị, và cả 3 mức độ phân giải cảnh báo (nhi phân, họ tấn công, lớp chi tiết) đều có thể đạt tối ưu Pareto tùy thuộc vào chế độ phục vụ và ngân sách bộ nhớ.

---

## Nguồn (3)
- [[2026-12-04_radar_Family-Conditioned_Hidden_Mark|Family-Conditioned Hidden Markov Models for Cross-Architecture Out-of-Distribution Monitoring]] · [link](https://arxiv.org/abs/2612.03863) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Energy-Aware_Intrusion_Detecti|Energy-Aware Intrusion Detection Granularity for IoT Gateways]] · [link](https://arxiv.org/abs/2612.02529) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_ES-Suite_A_Multi-Task_Benchmar|ES-Suite: A Multi-Task Benchmark and Measurement Study of Environment-Sensor Shifts]] · [link](https://arxiv.org/abs/2612.03112) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
