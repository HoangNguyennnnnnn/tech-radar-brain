---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2027-01-02'
status: draft
source_count: 1
---

# Mô hình đa mô thức toàn song công MiniCPM-o 5.5 — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình đa mô thức toàn song công MiniCPM-o 5.5]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

MiniCPM-o 5.5 do OpenBMB phát triển là mô hình agent omni-modal mã nguồn mở xây dựng trên kiến trúc Mixture-of-Experts (MoE) 35B-A3B. Điểm đột phá của mô hình là khả năng tương tác toàn song công (full-duplex) nguyên bản, kết hợp nhận thức luồng âm thanh/video sống trực tiếp với khả năng suy luận và tự động gọi công cụ xử lý mà không làm gián đoạn cuộc trò chuyện.

Mô hình áp dụng kỹ thuật dồn kênh theo thời gian OmniAgent-Flow, cho phép xếp lịch nhận thức thị giác/thính giác, tạo tiếng nói và chạy công cụ trên một trục thời gian thống nhất. Nếu người dùng ngắt lời (barge-in), mô hình sẽ tự động thích ứng theo ý định mới ngay lập tức. MiniCPM-o 5.5 thiết lập kỷ lục SOTA mới cho các mô hình dưới 100B tham số, vượt trội hơn cả các phiên bản Gemini 4 Live hay GPT-Live-1 trên các bảng đánh giá năng lực tương tác thời gian thực.

---

## Nguồn (1)
- [[2026-12-30_radar_openbmbMiniCPM-o-5_5_model_any|openbmb/MiniCPM-o-5_5 — model any-to-any đang nổi trên Hugging Face]] · [link](https://huggingface.co/openbmb/MiniCPM-o-5_5) · 📅 2026-12-28T07:14:29.000Z

## Liên quan
- [[Radar — Mô hình Ngôn ngữ Đa mô thức và Tiếng nói Mới Ra mắt]]