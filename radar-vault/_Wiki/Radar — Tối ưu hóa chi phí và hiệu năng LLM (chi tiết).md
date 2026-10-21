---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-21
---

# Tối ưu hóa chi phí và hiệu năng LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa chi phí và hiệu năng LLM]] · 4 nguồn · 🗓 2026-08-21

## Tổng hợp đầy đủ

- **FreeLLMAPI**: Giải pháp [[Radar — Ứng dụng AI cá nhân & Công cụ hỗ trợ đời sống|proxy]] tương thích với OpenAI giúp tổng hợp các gói miễn phí từ 29 nhà cung cấp LLM (với 358 endpoint mô hình khác nhau). Hệ thống tự động định tuyến thông minh, chuyển đổi dự phòng (failover) khi bị giới hạn tần suất (rate limit) và mã hóa khóa bảo mật, phù hợp cho mục đích thử nghiệm cá nhân.
- **RTK**: Công cụ proxy dòng lệnh siêu nhẹ viết bằng Rust (<10ms overhead). RTK chặn các đầu ra của lệnh shell (như `git diff`, `cargo test`, `ls`) và nén chúng lại (ví dụ: chỉ hiển thị các bài test thất bại, rút gọn cấu trúc thư mục) trước khi đưa vào ngữ cảnh của LLM, giúp tiết kiệm đáng kể chi phí token đầu vào.
- **[[Radar — Tối ưu hóa chi phí và hiệu năng LLM|Caveman]]**: Một kỹ năng dành cho Claude Code. Phiên bản Caveman 2 không chỉ rút gọn câu trả lời của agent (giảm số lượng từ) mà còn sử dụng một proxy cục bộ để nén những gì agent đọc (lược bỏ schema công cụ, lịch sử dư thừa) giúp giảm 33.2% token đầu vào trong các bài benchmark.
- **MTPLX**: Ứng dụng chạy LLM cục bộ trên macOS tận dụng các đầu dự đoán đa token (MTP heads) có sẵn trong các mô hình hiện đại như Qwen 3.5/3.6/3.8. MTPLX tự động dự đoán trước vài token và xác thực chúng trong một lượt xử lý duy nhất (batched forward pass), giúp tăng tốc độ suy luận từ 1.6x đến 2.24x trên chip Apple Silicon (M4/M5) mà không cần mô hình nháp (draft model) phụ trợ hay làm thay đổi phân phối đầu ra của mô hình gốc.

## Nguồn (4)
- [[2026-08-21_radar_tashfeenahmedfreellmapi|tashfeenahmed/freellmapi]] · [link](https://github.com/tashfeenahmed/freellmapi)
- [[2026-08-21_radar_rtk-airtk|rtk-ai/rtk]] · [link](https://github.com/rtk-ai/rtk)
- [[2026-08-21_radar_JuliusBrusseecaveman|JuliusBrussee/caveman]] · [link](https://github.com/JuliusBrussee/caveman)
- [[2026-08-20_radar_youssofalMTPLX|youssofal/MTPLX]] · [link](https://github.com/youssofal/MTPLX)