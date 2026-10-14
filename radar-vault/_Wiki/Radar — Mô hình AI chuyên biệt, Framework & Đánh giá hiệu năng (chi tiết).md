---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-14'
---

# Mô hình AI chuyên biệt, Framework & Đánh giá hiệu năng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI chuyên biệt, Framework & Đánh giá hiệu năng]] · 5 nguồn · 🗓 2026-08-11

## Tổng hợp đầy đủ

- **[[Radar — Mô hình AI chuyên biệt, Framework & Đánh giá hiệu năng|Needle 2]]**: Mô hình 45 triệu tham số chạy gọn trong 28MB RAM nhờ kỹ thuật nén CQ2-bit (Cactus Quants). Needle 2 có khả năng gọi công cụ, trích xuất cấu trúc và tự động giới hạn token trong cửa sổ trượt 256 token, cạnh tranh sòng phẳng với các mô hình lớn hơn từ 5x đến 70x.
- **WeatherNext 2 (WN2)**: Mô hình dự báo khí quyển toàn cầu của Google DeepMind, cung cấp dữ liệu qua Google Cloud, WeatherLab và OpenMeteo. WN2 kế thừa và nâng cấp từ các mô hình GraphCast và GenCast trước đó.
- **Harvey LAB**: Bộ benchmark nguồn mở gồm tập dữ liệu tác vụ pháp lý thực tế (như rà soát phòng dữ liệu M&A) và hệ thống chấm điểm tự động bằng trọng tài LLM (LLM judge).
- **DSPy**: Khung phát triển giúp tối ưu hóa lời nhắc và trọng số mô hình một cách tự động thông qua mã Python có tính cấu trúc, thay thế cho việc thử sai lời nhắc thủ công.
- **Transformers**: Đóng vai trò cầu nối tương thích giữa các khung huấn luyện (Axolotl, [[Radar — Huấn luyện, Định tuyến và Tối ưu hóa Mô hình AI|Unsloth]]...) và các công cụ suy luận (vLLM, [[Radar — Trí tuệ nhân tạo ngoại tuyến và trích xuất dữ liệu cục bộ|llama.cpp]]...).

---

## Nguồn (5)
- [[2026-08-11_radar_cactus-computeneedle|cactus-compute/needle]] · [link](https://github.com/cactus-compute/needle)
- [[2026-08-11_radar_huggingfacetransformers|huggingface/transformers]] · [link](https://github.com/huggingface/transformers)
- [[2026-08-09_radar_stanfordnlpdspy|stanfordnlp/dspy]] · [link](https://github.com/stanfordnlp/dspy)
- [[2026-08-09_radar_harveyaiharvey-labs|harveyai/harvey-labs]] · [link](https://github.com/harveyai/harvey-labs)
- [[2026-08-09_radar_google-deepmindweathernext|google-deepmind/weathernext]] · [link](https://github.com/google-deepmind/weathernext)

## Liên quan
- [[Radar — Mô hình AI siêu nhỏ cho thiết bị Edge]]