---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-12
---

# Mô hình và công cụ mới cho phần cứng hạn chế và tối ưu hóa tác vụ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình và công cụ mới cho phần cứng hạn chế và tối ưu hóa tác vụ]] · 6 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Nhiều giải pháp kỹ thuật mới giúp tối ưu hóa việc vận hành và huấn luyện AI trên các phần cứng tiêu chuẩn:
1. **Tối ưu suy luận MoE với Myla (Bài 4)**: Trình vận hành Myla biến CPU thành động cơ tính toán đồng cấp với GPU, quản lý việc lưu trữ trọng số và tính toán MoE dựa trên băng thông PCIe. Myla đạt tốc độ nhanh hơn 1.35 lần so với llama.cpp trên các hệ thống phần cứng cũ.
2. **Vận hành SLM bảo mật trên PGX (Bài 8)**: Đội ngũ Dharma-AI triển khai giải pháp xử lý dữ liệu nội bộ cho doanh nghiệp trên máy trạm Lenovo ThinkStation PGX (128GB unified memory), cho phép tinh chỉnh 2 mô hình, định lượng và phục vụ đồng thời 4 mô hình cục bộ nhằm ngăn rò rỉ dữ liệu.
3. **Mô hình học tại chỗ Knack (Bài 17)**: Mô hình 0.8B này tự cập nhật trực tiếp trong quá trình phản hồi tác vụ reranking/phân loại, đạt điểm trung bình 0.675 trên 19 benchmark, vượt qua mô hình giáo viên 27B với tốc độ xử lý nhanh gấp 69 lần.
4. **Huấn luyện trên không gian trọng số với Theta (Bài 34)**: Weight Space Labs ra mắt Theta (3B) — mô hình nền tảng đầu tiên xử lý dữ liệu đầu vào là chính các trọng số mạng thần kinh (trích xuất từ 50,000 mô hình trên [[Hugging Face]]), cho phép mã hóa và chỉnh sửa mô hình trực tiếp trong không gian ẩn (latent space).
5. **AWS SageMaker AI Optimizer (Bài 39)**: Amazon bổ sung đại lý tự động kết nối các bước tạo [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|dữ liệu tổng hợp]] ([[Radar — Phương pháp Tạo Dữ liệu Tổng hợp và Tinh chỉnh Mô hình Ngôn ngữ|synthetic data]]), kiểm tra chất lượng và [[Radar — Mô hình ngôn ngữ lớn & Kỹ thuật tối ưu|fine-tuning]] [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]] (Qwen3.5-4B) bằng LoRA, giúp giảm độ lỗi (loss) từ 0.0623 xuống 0.0115.

---

## Nguồn (6)
- [[2026-12-10_radar_Myla_Maximizing_Yield_on_Lean_|Myla: Maximizing Yield on Lean Hardware for Resource-Constrained MoE Inference]] · [link](https://arxiv.org/abs/2612.13878) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_What_You_Can_Build_in_24_Hours|What You Can Build in 24 Hours with Small Language Models on a Lenovo ThinkStation PGX (NVIDIA GB10)]] · [link](https://huggingface.co/blog/Dharma-AI/lenovo-nvidia-hackathon-thinkstation-pgx) · 📅 Wed, 09 Dec 2026 19:14:53 GMT
- [[2026-12-10_radar_Knack_Sample-Efficient_On-the-|Knack: Sample-Efficient On-the-Job Learning for Fixed-Option and Ranking Tasks]] · [link](https://arxiv.org/abs/2612.14239) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Budget-Conditioned_Operator_Sc|Budget-Conditioned Operator Scheduling for Language Model Program Search]] · [link](https://arxiv.org/abs/2612.14209) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Theta_A_foundation_model_train|Theta – A foundation model trained on neural network weights directly]] · [link](https://weightspacelabs.ai/theta/) · 📅 Wed, 09 Dec 2026 14:59:58 +0000
- [[2026-12-12_radar_Amazon_adds_SageMaker_AI_optim|Amazon adds SageMaker AI optimizer to streamline data preparation]] · [link](https://digestai.news/story/amazon-adds-sagemaker-ai-optimizer-to-streamline-data-preparation?utm_source=rss) · 📅 Thu, 10 Dec 2026 17:09:29 GMT