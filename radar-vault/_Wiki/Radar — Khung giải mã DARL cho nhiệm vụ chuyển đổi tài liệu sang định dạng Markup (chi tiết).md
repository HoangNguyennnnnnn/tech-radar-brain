---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Khung giải mã DARL cho nhiệm vụ chuyển đổi tài liệu sang định dạng Markup — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung giải mã DARL cho nhiệm vụ chuyển đổi tài liệu sang định dạng Markup]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Các mô hình đa thức đa phương thức (MLLM) tự phản hồi (Autoregressive - AR) xử lý rất tốt nhiệm vụ chuyển đổi tài liệu sang dạng mã trích dẫn (Document-to-Markup), nhưng gặp hạn chế lớn về độ trễ do phải giải mã tuần tự. Ngược lại, các phương pháp khuếch tán song song tuy nhanh nhưng thường làm hỏng cấu trúc cú pháp. Đề xuất DARL (Diffusion AutoRegression with Look-ahead - arXiv:2612.30164v1) ra đời để giải quyết sự đánh đổi này.

DARL giới thiệu Khối Khuếch tán Trượt (Sliding Diffusion Block - SDB), duy trì một đoạn tiền tố AR đã xác minh tính đúng đắn cú pháp, đồng thời giải mã song song một cửa sổ các token tương lai. Để ổn định quá trình này, tác giả đưa vào hai kỹ thuật: OMTG (tạo quỹ đạo Monte Carlo trực tuyến) và DTPO (tối ưu hóa ưu đãi quỹ đạo khuếch tán) nhằm cân bằng thưởng ngắn hạn và dài hạn. Thử nghiệm trên OmniDocBench-1.5 và olmOCR-Bench chứng minh DARL giúp tăng tốc độ xử lý tới 2,3 lần mà không làm sụt giảm độ chính xác phân tích cú pháp.

---

## Nguồn (1)
- [[2026-12-22_radar_DARL_Efficient_Document-to-Mar|DARL: Efficient Document-to-Markup Generation via Look-Ahead Diffusion Trajectory Sampling]] · [link](https://arxiv.org/abs/2612.30164) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
