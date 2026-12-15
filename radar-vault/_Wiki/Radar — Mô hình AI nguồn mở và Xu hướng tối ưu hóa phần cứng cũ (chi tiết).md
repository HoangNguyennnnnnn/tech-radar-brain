---
type: note
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-15'
---

# Mô hình AI nguồn mở và Xu hướng tối ưu hóa phần cứng cũ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI nguồn mở và Xu hướng tối ưu hóa phần cứng cũ]] · 3 nguồn · 🗓 2026-07-16

## Tổng hợp đầy đủ

- **Sự ra mắt của Inkling**: Sau một năm rưỡi hoạt động kín tiếng, Thinking Machines Lab của Mira Murati đã công bố mô hình Inkling. Khác với các mô hình đóng của OpenAI hay Anthropic, Inkling được phát hành dưới dạng nguồn mở (open-weight) để các nhà phát triển bên ngoài có thể tải về và tùy chỉnh trực tiếp. Mô hình sử dụng kiến trúc Mixture-of-Experts (MoE) giúp tối ưu hóa chi phí và tốc độ vận hành bằng cách chỉ kích hoạt 41 tỷ tham số trong tổng số 975 tỷ tham số cho mỗi tác vụ. Hiện tại, Inkling hỗ trợ đầu vào đa phương tiện nhưng chỉ giới hạn đầu ra ở dạng văn bản, mã nguồn và dữ liệu cấu trúc. Hãng cũng giới thiệu bản xem trước Inkling-Small với 12 tỷ tham số kích hoạt để giảm chi phí và độ trễ.
- **Tối ưu hóa trên phần cứng cũ**: Một thử nghiệm thực tế đã chứng minh khả năng vận hành mô hình ngôn ngữ hiện đại trên phần cứng lỗi thời. Bằng cách sử dụng công cụ `ik_llama.cpp` và khoảng 25 cờ cấu hình được lựa chọn cẩn thận, một máy chủ HP StoreVirtual 13 năm tuổi (chạy chip dual Xeon E5-2690 v2 từ năm 2013, bộ nhớ DDR3, chỉ hỗ trợ tập lệnh AVX1 và không có GPU) đã chạy thành công mô hình Gemma 4 26B-A4B (định dạng lượng tử hóa Q8_0) với tốc độ đọc khoảng 5,2 tokens/giây và tốc độ đánh giá prompt đạt 16 tokens/giây. Thử nghiệm này nhấn mạnh tầm quan trọng của kỹ năng hiểu sâu mô hình để giải quyết các bài toán thực tế thay vì phụ thuộc vào các dịch vụ đám mây đắt đỏ.

---

## Nguồn (3)
- [[2026-07-16_radar_Inkling_Our_Open-Weights_Model|Inkling: Our Open-Weights Model]] · [link](https://thinkingmachines.ai/news/introducing-inkling/) · 📅 Wed, 15 Jul 2026 18:12:45 +0000
- [[2026-07-16_radar_Thinking_Machines_amps_up_its_|Thinking Machines amps up its bet against one-size-fits-all AI with its first open model, Inkling]] · [link](https://techcrunch.com/2026/07/15/thinking-machines-amps-up-its-bet-against-one-size-fits-all-ai-with-its-first-open-model-inkling/) · 📅 Wed, 15 Jul 2026 18:04:06 +0000
- [[2026-07-16_radar_Running_Gemma_4_26B_at_5_token|Running Gemma 4 26B at 5 tokens/sec on a 13-year-old Xeon with no GPU]] · [link](https://www.neomindlabs.com/2026/06/08/running-gemma-4-26b-at-5-tokens-sec-on-a-13-year-old-xeon-with-no-gpu/) · 📅 Wed, 15 Jul 2026 15:34:05 +0000

## Liên quan
- [[Radar — Thị phần và Sự Phát triển của Mô hình Mã nguồn Mở]]
- [[Radar — Phát triển Mô hình AI nguồn mở & Công cụ Agent]]
- [[Radar — Kỷ nguyên Tác nhân AI (Agentic AI)- Từ phần cứng chuyên dụng đến tối ưu hóa hệ t]]