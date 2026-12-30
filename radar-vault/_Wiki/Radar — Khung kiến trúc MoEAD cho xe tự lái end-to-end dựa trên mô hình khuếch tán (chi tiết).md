---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-30
status: draft
source_count: 1
---

# Khung kiến trúc MoEAD cho xe tự lái end-to-end dựa trên mô hình khuếch tán — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung kiến trúc MoEAD cho xe tự lái end-to-end dựa trên mô hình khuếch tán]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

Việc triển khai các mô hình nền tảng VLA hàng tỷ tham số cho xe tự lái gặp trở ngại lớn về bộ nhớ và năng lượng tính toán theo thời gian thực. Khung kiến trúc MoEAD chứng minh rằng chuyên môn hóa kiến trúc và chia sẻ tính toán có thể cải thiện năng lực lập kế hoạch mà không cần tăng kích thước mô hình. Chỉ với 12,56M tham số có thể huấn luyện thêm trên backbone ResNet-34 đóng nén, MoEAD phân chia 4 expert xử lý các hành vi lái xe riêng biệt qua cơ chế định tuyến Top-2.

Để giải quyết tình trạng mất cân bằng độ dốc giữa các expert khi huấn luyện đa nhánh, nghiên cứu đề xuất thuật toán AnchorGrad giúp thiết lập ranh giới chuẩn độ dốc tương đối mà không phát sinh thêm chi phí suy luận. Đánh giá trên 12.146 cảnh thử nghiệm của NAVSIM cho thấy MoEAD đạt điểm số lái xe dự đoán 89,98/100. Về mặt hiệu năng, hệ thống chạy mượt mà ở tốc độ 110,4 FPS với CUDA Graph replay và chỉ chiếm 322 MB bộ nhớ GPU.

---

## Nguồn (1)
- [[2026-12-30_radar_MoEAD_Efficient_Heterogeneous_|MoEAD: Efficient Heterogeneous Behavior Mixture-of-Experts for Real-Time End-to-End Diffusion Driving]] · [link](https://arxiv.org/abs/2612.43201) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
