---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-21'
---

# Tối ưu hóa và Độ tin cậy cho Robot dựa trên Vision-Language-Action (VLA) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa và Độ tin cậy cho Robot dựa trên Vision-Language-Action (VLA)]] · 4 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Các chính sách Vision-Language-Action (VLA) triển khai trên robot thường gặp khó khăn về độ trễ suy luận và khả năng chống nhiễu môi trường. [[Radar — Tối ưu hóa và Độ tin cậy cho Robot dựa trên Vision-Language-Action (VLA)|SIFT-VLA]] giải quyết nghẽn cổ chai tính toán bằng cách loại bỏ các token thị giác dư thừa trực tiếp trên không gian ẩn (hidden representations), kết hợp giữa độ liên quan hướng dẫn và tính đa dạng đặc trưng mà không cần giải phóng attention map, giữ nguyên tốc độ khi dùng FlashAttention. 

Về độ bền vững và khả năng lập kế hoạch, SGCR (Saliency-Guided Counterfactual Recomposition) khắc phục hiện tượng phụ thuộc vào chi tiết thừa của không gian làm việc bằng cách lấy đạo hàm loss để xác định vùng ít quan trọng và xáo trộn chúng trong lúc huấn luyện. Kỹ thuật này giúp robot thực tế nâng tỷ lệ thành công từ 41.4% lên 88.0% khi đối mặt với vật thể lạ và môi trường bừa bộn. Đối với nhiệm vụ dài hạn, Foresight-JEPA tích hợp khả năng dự đoán tiền tố trạng thái ẩn mà không cần hình ảnh mục tiêu (goal image), đạt 39.29% tỷ lệ hoàn thành tác vụ. Cuối cùng, phương pháp SPC tận dụng các VLM tiên tiến để trích xuất phần thưởng trung gian và thuộc tính trạng thái cấp cao nhằm hỗ trợ Critic trong học tăng cường ngoại chính sách (off-policy RL), giúp tăng tốc độ thực thi các thao tác tiếp xúc phức tạp gấp 2.64 lần.

---

## Nguồn (4)
- [[2026-12-17_radar_Semi-Privileged_Critics_for_Re|Semi-Privileged Critics for Real-World RL]] · [link](https://arxiv.org/abs/2612.23433) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_SIFT-VLA_Attention-Map-Free_Re|SIFT-VLA: Attention-Map-Free Relevance-Diversity Pruning for FlashAttention-Compatible Vision-Language-Action Inference]] · [link](https://arxiv.org/abs/2612.23894) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Learning_What_Not_to_See_Salie|Learning What Not to See: Saliency-Guided Counterfactual Recomposition for Robust Vision-Language-Action Policies]] · [link](https://arxiv.org/abs/2612.24176) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Internalizing_Sensorimotor_For|Internalizing Sensorimotor Foresight Without Goal Images: Brain-Inspired Goal-Free Predictive JEPA Approaches Calibrated Visual Subgoal Ceilings]] · [link](https://arxiv.org/abs/2612.24257) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot]]