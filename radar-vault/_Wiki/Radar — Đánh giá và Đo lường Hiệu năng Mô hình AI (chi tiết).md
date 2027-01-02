---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2027-01-02
status: draft
source_count: 3
---

# Đánh giá và Đo lường Hiệu năng Mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá và Đo lường Hiệu năng Mô hình AI]] · 3 nguồn · 🗓 2027-01-02

## Tổng hợp đầy đủ

Đánh giá và phân tích chuyên sâu LLM đang có những bước tiến mới qua các công trình nghiên cứu:

1. **Giảm biến số đánh giá (MMNA)**: Kỹ thuật Multi-Model Neyman Allocation (MMNA) ứng dụng lý thuyết IRT giai đoạn 3 giúp phân bổ mẫu thích ứng, khắc phục tình trạng phân bổ trọng số không đều. Dưới ngân sách hẹp (8 mẫu/mục), MMNA giảm sai số MSE bình thường 10%-20% so với lấy mẫu đều.

2. **Định danh mô hình (MAGE)**: MAGE mô hình hóa cơ chế tự chú ý (self-attention) dưới dạng đồ thị có trọng số ma trận để trích xuất 3 chỉ số năng lượng chú ý làm "dấu vân tay". Phương pháp này giúp phát hiện chính xác nguồn gốc mô hình (ví dụ: xác định mô hình DeepSeek chắt lọc thuộc dòng Llama hay Qwen) và duy trì độ ổn định ngay cả sau khi tinh chỉnh LoRA.

3. **Thiết kế thử nghiệm Ablation (ABForge)**: ABForge tái cấu trúc các thử nghiệm tiêu giảm từ văn bản bài báo nghiên cứu thông qua cơ chế kiểm toán generator-auditor. Mô hình ABForge-8B được huấn luyện qua SFT và GRPO đã vượt qua nhiều mô hình mã nguồn mở lớn hơn trên bộ dữ liệu Ablation-Eval (1.000 mẫu chuẩn).

---

## Nguồn (3)
- [[2027-01-02_radar_Variance_Reduction_in_LLM_Eval|Variance Reduction in LLM Evaluation via Unbiased Adaptive Allocation]] · [link](https://arxiv.org/abs/2612.43785) · 📅 2026-12-30T00:00:00.000Z
- [[2027-01-02_radar_MAGE_Matrix-Weighted_Attention|MAGE: Matrix-Weighted Attention Graph Energies for LLM Family Fingerprinting]] · [link](https://arxiv.org/abs/2612.50197) · 📅 Fri, 01 Jan 2027 00:00:00 -0500
- [[2027-01-02_radar_ABForge_Advancing_Experimental|ABForge: Advancing Experimental Reasoning in LLMs from Verification Targets to Controlled Ablation Design]] · [link](https://arxiv.org/abs/2612.49973) · 📅 2027-01-01T00:00:00.000Z
