---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-25
---

# Ứng dụng AI trong Tài chính & Giao dịch định lượng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Tài chính & Giao dịch định lượng]] · 4 nguồn · 🗓 2026-07-25

## Tổng hợp đầy đủ

- **Nền tảng giao dịch định lượng VeighNa**: Đánh dấu cột mốc 10 năm phát triển, VeighNa 4.0 bổ sung module `vnpy.alpha` lấy cảm hứng từ dự án Qlib của Microsoft. Module này cung cấp công cụ kỹ thuật đặc trưng (feature engineering) hỗ trợ tập đặc trưng Alpha 158, tích hợp các thuật toán học máy phổ biến như Lasso, LightGBM, MLP để huấn luyện mô hình dự đoán và quản lý toàn bộ quy trình từ dữ liệu, kiểm thử lịch sử (backtesting) đến giao dịch thực tế.
- **Mô hình nền tảng Kronos**: `Kronos` giải quyết bài toán dữ liệu tài chính có độ nhiễu cao bằng cấu trúc Transformer decoder-only hai giai đoạn. Đầu tiên, một bộ mã hóa (tokenizer) chuyên dụng sẽ lượng tử hóa dữ liệu K-line đa chiều (OHLCV) thành các token rời rạc có thứ bậc. Sau đó, mô hình Transformer tự hồi quy lớn sẽ tiến hành tiền huấn luyện trên các token này để phục vụ cho nhiều tác vụ định lượng khác nhau. Dự án đã công bố mã nguồn tinh chỉnh (fine-tuning) và trang demo dự báo trực quan cho cặp giao dịch BTC/USDT.

## Nguồn (4)
- [[2026-07-25_radar_vnpyvnpy|vnpy/vnpy]] · [link](https://github.com/vnpy/vnpy)
- [[2026-07-25_radar_shiyu-coderKronos|shiyu-coder/Kronos]] · [link](https://github.com/shiyu-coder/Kronos)
- [[2026-07-24_radar_vnpyvnpy|vnpy/vnpy]] · [link](https://github.com/vnpy/vnpy)
- [[2026-07-24_radar_shiyu-coderKronos|shiyu-coder/Kronos]] · [link](https://github.com/shiyu-coder/Kronos)