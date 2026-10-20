---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-10-20
status: draft
source_count: 3
---

# Mô hình AI Nhẹ, Lượng hóa 1-bit & Dịch thuật Đa ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI Nhẹ, Lượng hóa 1-bit & Dịch thuật Đa ngôn ngữ]] · 3 nguồn · 🗓 2026-10-20

## Tổng hợp đầy đủ

Tối ưu hóa kích thước mô hình và triển khai dịch thuật/nhận dạng giọng nói trên thiết bị đầu cuối:
- **BitNet & bitnet.cpp (Microsoft)**: Công bố mô hình nhúng 1-bit đầu tiên (BitNet-embedding-0.6B/270M) mang lại chất lượng tương đương mô hình gốc nhưng tăng tốc vượt trội khi chạy trên CPU. Kỹ thuật lượng hóa I2_S giữ nguyên độ chính xác ở mức 2 bit cho mỗi trọng số. Bộ công cụ `bitnet.cpp` cũng phát hành VibeASR.cpp, cho phép nhận dạng giọng nói ASR thời gian thực với hệ số thời gian thực RTF < 1 trên kiến trúc CPU x86 (AVX2) và ARM (NEON).
- **Hy-MT2 (Tencent Hunyuan)**: Họ mô hình dịch thuật đa ngôn ngữ "suy nghĩ nhanh" bao gồm các kích thước 1.8B, 7B và 30B-A3B (MoE). Nhờ lượng hóa cực hạn AngelSlim 1.25-bit, phiên bản 1.8B giảm dung lượng lưu trữ xuống chỉ còn 440 MB và tăng 1.5 lần tốc độ suy luận, phù hợp để chạy trên thiết bị di động. Mô hình ra mắt kèm bộ benchmark đánh giá khả năng tuân thủ chỉ thị dịch IFMTBench.
- **Mimi**: Ứng dụng dịch phụ đề thời gian thực hỗ trợ hiển thị đè màn hình. Người dùng có thể tùy chọn dịch qua API cloud (Google Gemini, AliCloud) hoặc chạy hoàn toàn cục bộ trên macOS (sử dụng Apple Speech cho nhận dạng giọng nói và Apple Translation cho dịch thuật văn bản mà không cần API key).

---

## Nguồn (3)
- [[2026-10-14_radar_microsoftBitNet|microsoft/BitNet]] · [link](https://github.com/microsoft/BitNet)
- [[2026-10-11_radar_Tencent-HunyuanHy-MT2|Tencent-Hunyuan/Hy-MT2]] · [link](https://github.com/Tencent-Hunyuan/Hy-MT2)
- [[2026-10-10_radar_yuxinoMimi|yuxino/Mimi]] · [link](https://github.com/yuxino/Mimi)
