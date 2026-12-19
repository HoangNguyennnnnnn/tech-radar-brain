---
type: entity
aliases:
- MinerU2.5-Pro
- MinerU
- MinerU 2.5 Pro
source_count: 1
sources:
- 2026-12-07_arxiv_260404771_MinerU25-Pro_Pushing_the_Limit
status: draft
summary: Mô hình VLM 1,2B chuyển PDF/ảnh tài liệu thành cấu trúc (bảng, công thức,
  bố cục); SOTA OmniDocBench v1.6 chỉ nhờ cải tiến dữ liệu, không đổi kiến trúc
tags:
- type/entity
updated: '2026-12-19'
---

# MinerU2.5-Pro (phân tích tài liệu hướng dữ liệu)

**MinerU2.5-Pro** (Shanghai AI Lab / OpenDataLab; spotlight NeurIPS 2026) là mô hình phân tích tài liệu (document parsing): đọc PDF/ảnh trang tài liệu và xuất ra văn bản có cấu trúc gồm bố cục, bảng, công thức [2026-12-07 arxiv 260404771 MinerU25-Pro Pushing the Limit](https://arxiv.org/abs/2604.04771).

## Ý chính: thắng bằng DỮ LIỆU, không đổi kiến trúc
Giữ nguyên kiến trúc 1,2B tham số của MinerU2.5 (VLM tách rời: phân tích bố cục + nhận dạng nội dung trong một mô hình, hỗ trợ độ phân giải gốc) và chỉ cải tiến dữ liệu + chiến lược huấn luyện.

## Cách xây dữ liệu
- **Diversity-and-Difficulty-Aware Sampling**: mở rộng dữ liệu huấn luyện từ dưới 10M lên 65,5M mẫu mà hạn chế lệch phân phối.
- **Cross-Model Consistency Verification**: dùng mức đồng thuận giữa nhiều mô hình khác nhau để đo độ khó của mẫu và sinh nhãn tin cậy.
- **Judge-and-Refine**: với mẫu khó, render kết quả rồi kiểm tra, sửa lặp lại để nâng chất lượng nhãn.

## Huấn luyện 3 giai đoạn
1. Pre-training quy mô lớn.
2. [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|Fine-tune]] trên mẫu khó.
3. Căn chỉnh bằng GRPO.

## Kết quả
- Sửa lỗi ghép phần tử trong cách chấm và thêm tập Hard → giao thức OmniDocBench v1.6.
- Đạt **95,69** trên OmniDocBench v1.6, hơn baseline cùng kiến trúc **2,71 điểm**, vượt mọi phương pháp hiện có kể cả mô hình lớn hơn **200 lần**.

## Phát hành
- Mã: github.com/opendatalab/MinerU; mô hình: opendatalab/MinerU2.5-Pro-2604-1.2B trên [[Hugging Face]].

## Chưa có trong nguồn
- Chất lượng với tài liệu tiếng Nhật/Việt chưa được nêu cụ thể trong phần đã đọc.

## Liên quan
- [[Radar — Đánh giá và huấn luyện mô hình ngôn ngữ]]
- [[Radar — -Hạ tầng dữ liệu & RAG cho AI-]]
- [[Multimodal AI]]