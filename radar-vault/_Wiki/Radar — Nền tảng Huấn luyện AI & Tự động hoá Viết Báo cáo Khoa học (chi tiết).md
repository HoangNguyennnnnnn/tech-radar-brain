---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-11-30
---

# Nền tảng Huấn luyện AI & Tự động hoá Viết Báo cáo Khoa học — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng Huấn luyện AI & Tự động hoá Viết Báo cáo Khoa học]] · 3 nguồn · 🗓 2026-11-30

## Tổng hợp đầy đủ

Tự động hóa nghiên cứu và nâng cấp [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|hạ tầng huấn luyện]] mô hình:
- **PaperOrchestra**: Phối hợp các agent chuyên biệt (Lập dàn ý, Duyệt tài liệu tham khảo, Viết chương, Tinh chỉnh nội dung, Vẽ biểu đồ). Hệ thống tự động tìm kiếm, tổng hợp tài liệu khoa học liên quan và xuất ra tệp mã nguồn LaTeX tuân thủ mẫu định dạng (template) của các hội nghị AI.
- **TorchTitan (PyTorch Native)**: Khung mã nguồn triển khai song song hóa N chiều (FSDP2, Tensor, Pipeline, Context, và Expert Parallelism) thông qua DeviceMesh và DTensor. Tích hợp TitanRL cho phép chạy chung định dạng mô hình và kernel giữa bộ huấn luyện (trainer) và engine sinh vLLM, hỗ trợ các kỹ thuật độ chính xác thấp MXFP8/NVFP4.
- **AI Engineering Hub**: Tài nguyên học tập phân cấp từ Cơ bản (22 dự án), Trung cấp (48 dự án) đến Nâng cao (23 dự án), tập trung vào triển khai hệ thống RAG phức tạp và ứng dụng [[AI Agent]] trong môi trường thực tế.

---

## Nguồn (3)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-21_radar_pytorchtorchtitan|pytorch/torchtitan]] · [link](https://github.com/pytorch/torchtitan)
- [[2026-11-03_radar_patchy631ai-engineering-hub|patchy631/ai-engineering-hub]] · [link](https://github.com/patchy631/ai-engineering-hub)