---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-15
---

# Đánh giá mô hình ngôn ngữ lớn qua dữ liệu tổng hợp và định kiến — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá mô hình ngôn ngữ lớn qua dữ liệu tổng hợp và định kiến]] · 3 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Các phát hiện quan trọng trong phương pháp luận đánh giá và định kiến của mô hình ngôn ngữ lớn:
- Định kiến vị trí trên [[Radar — Đánh giá mô hình ngôn ngữ lớn qua dữ liệu tổng hợp và định kiến|MetaTool Task2]] (Bài 48): Bài báo kiểm chứng nghi vấn liệu các benchmark có bị thổi phồng điểm số khi đáp án đúng luôn nằm ở vị trí đầu tiên hay không. Khi đảo vị trí công cụ đúng xuống cuối, các mô hình Qwen3 (0.6B đến 4B) không hề chọn công cụ đầu tiên một cách vô thức (<7.5%). Trái lại, chính vị trí đầu tiên mới là nơi mô hình đạt độ chính xác thấp nhất. Việc chuyển đáp án khỏi vị trí top 1 giúp tăng độ chính xác lên tới 23.3 điểm.
- SynthDocQA (Bài 50): Nhằm giải quyết tình trạng các bộ benchmark PDF tĩnh nhanh chóng bị rò rỉ vào dữ liệu huấn luyện, SynthDocQA cung cấp bộ sinh benchmark theo thời gian thực. Bằng cách kết hợp 5 trục độc lập của Document IR và 201.834 mẫu layout doanh nghiệp, hệ thống tạo ra 100 tài liệu PDF thử nghiệm (2.451 trang, 9.798 câu hỏi). Mô hình xuất sắc nhất đạt độ chính xác 56.8% trên bản render PDF.
- SwingState Benchmark (Bài 51): Đánh giá 7 LLM dự báo 506 cuộc đua bầu cử giữa kỳ Mỹ 2026. Giá giao dịch trên thị trường dự đoán Polymarket đạt điểm Brier tốt hơn tất cả các agent AI. Thí nghiệm cho thấy các agent AI bị thiếu kỹ năng lập kế hoạch tìm kiếm và thường kết luận vội vàng; nếu bắt buộc [[Radar — Agent tìm kiếm và deep research — huấn luyện, đánh giá, đa phương thức|agent tìm kiếm]] thêm 1 lần, điểm Brier giảm được 0.92 điểm. Kết hợp khả năng tìm kiếm của GPT-6 Luna và khả năng đọc của Claude Opus 5.5 mang lại kết quả tốt nhất.

---

## Nguồn (3)
- [[2026-12-15_radar_The_Answer_Is_Always_First_and|The Answer Is Always First, and That Is Where Small Models Are Weakest: Position Bias in LLM Tool Selection on MetaTool Task2]] · [link](https://arxiv.org/abs/2612.17348) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_SynthDocQA_Infinite_Ground_Tru|SynthDocQA: Infinite Ground Truth for File-Grounded Enterprise LLM Evaluation]] · [link](https://arxiv.org/abs/2612.17476) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_SwingState_Benchmarking_How_AI|SwingState: Benchmarking How AI Forecasters Search, Revise and Commit to Decisions]] · [link](https://arxiv.org/abs/2612.17741) · 📅 Mon, 14 Dec 2026 00:00:00 -0500