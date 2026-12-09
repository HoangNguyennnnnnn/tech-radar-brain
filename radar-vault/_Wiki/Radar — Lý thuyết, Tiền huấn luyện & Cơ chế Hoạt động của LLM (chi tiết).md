---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-09'
status: draft
source_count: 5
---

# Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM]] · 5 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Một loạt nghiên cứu đi sâu vào cơ chế lý thuyết và kỹ thuật huấn luyện mô hình ngôn ngữ lớn. Về hiện tượng Grokking, thử nghiệm trên ma trận 3x3x3 chỉ ra rằng độ trùng lặp quan hệ quyết định việc mô hình có học được các mục tiêu giữ lại (held-out targets) hay không, còn dung lượng mô hình quyết định việc tiếp thu đó có làm mất dữ liệu đã học trước đó không. Đối với lộ trình học (curriculum learning), thay vì sắp xếp lại tập dữ liệu thô vốn thiếu nhất quán, phương pháp Generative Curriculum Learning chủ động sinh dữ liệu tổng hợp theo cấp độ từ dễ đến khó, giúp tăng từ 3–6 điểm % độ chính xác giải toán trên các mô hình 0.6B và 1.7B. Về động lực học độ dốc, nghiên cứu về Critical Sequence Length ($S^*$) chứng minh nhiễu độ dốc gồm hai phần: phần giảm theo $1/S$ và ngưỡng sàn gây ra do tương quan giữa các token trong cùng tài liệu; vượt quá $S^*$, tăng độ dài chuỗi chỉ thêm ngữ cảnh chứ không giảm nhiễu. So sánh kiến trúc Olmo, lớp tuần hoàn trong mô hình lai (hybrid) giúp duy trì trạng thái ngữ nghĩa tài liệu tốt hơn, trong khi lớp chú ý thuần túy mạnh hơn ở việc sao chép $n$-gram và khớp ký tự phân cách. Ngoài ra, trong bài toán quên dữ liệu (unlearning), khung Reference-Calibrated Unlearning xây dựng mô hình tham chiếu LoRA chỉ chứa dữ liệu cần giữ để điều hướng quá trình ngừng sớm (early stopping) và chắt lọc kiến thức, tránh làm suy giảm hiệu năng ngoài mong muốn.

---

## Nguồn (5)
- [[2026-12-04_radar_How_Far_Should_Unlearning_Go_R|How Far Should Unlearning Go? Reference-Calibrated LLM Unlearning with Retain-Only Proxies]] · [link](https://arxiv.org/abs/2612.03711) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Grokking_Is_a_High-Overlap_Hig|Grokking Is a High-Overlap, High-Capacity Regime of Ordinary Training]] · [link](https://arxiv.org/abs/2612.03180) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Generative_Curriculum_Learning|Generative Curriculum Learning]] · [link](https://arxiv.org/abs/2612.04319) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Critical_Sequence_Length_A_Not|Critical Sequence Length: A Note on How Document Structure Bounds Gradient-Noise Reduction]] · [link](https://arxiv.org/abs/2612.03183) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Comparing_Transformers_and_Hyb|Comparing Transformers and Hybrid Models at the Token Level]] · [link](https://arxiv.org/abs/2606.20936) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tinh chỉnh và Căn chỉnh Mô hình Ngôn ngữ lớn bằng Học tăng cường]]