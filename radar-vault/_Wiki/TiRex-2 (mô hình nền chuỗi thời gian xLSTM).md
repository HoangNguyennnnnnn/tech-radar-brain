---
aliases:
- TiRex-2
- TiRex 2
- Generalizing TiRex to Multivariate Data and Streaming
source_count: 1
sources:
- 2026-12-07_arxiv_260701204_TiRex-2_Generalizing_TiRex_to_
status: draft
summary: Mô hình nền dự báo chuỗi thời gian đa biến dựa trên xLSTM, zero-shot, nhận
  covariate quá khứ và biết trước, streaming chi phí cố định (NeurIPS 2026 oral)
tags:
- type/entity
type: entity
updated: '2026-12-07'
---

# TiRex-2 (mô hình nền chuỗi thời gian xLSTM)

**TiRex-2** (NX-AI, nhóm Sepp Hochreiter; NeurIPS 2026 oral) là mô hình nền (foundation model) dự báo chuỗi thời gian, mở rộng TiRex đơn biến sang **dự báo đa biến** có **covariate quá khứ** và **covariate biết trước tương lai** [2026-12-07 arxiv 260701204 TiRex-2 Generalizing TiRex to ](https://arxiv.org/abs/2607.01204).

## Vấn đề
- Dự báo thực tế là tuần tự: dữ liệu đến liên tục, các biến biến đổi cùng nhau, một phần covariate biết trước (lịch, dự báo thời tiết).
- [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|Mô hình nền]] dạng Transformer nắm được quan hệ giữa các biến nhưng chi phí nạp mỗi quan sát mới tăng ít nhất tuyến tính theo độ dài ngữ cảnh, kể cả có KV cache.

## Phương pháp
- Thiết kế hồi quy lấy bộ nhớ làm trung tâm (xLSTM).
- **Bộ trộn thời gian hai chiều** + **bộ trộn biến bằng group-attention bất đối xứng**: dùng được covariate biết trước mà vẫn giữ biến mục tiêu nhân quả chặt → suy luận streaming với chi phí cố định cho mỗi patch, ở độ dài ngữ cảnh tuỳ ý.
- **Synthetic coupling pipeline**: ghép mẫu đa biến ngay khi train từ kho dữ liệu đơn biến lớn, bù cho việc thiếu đa dạng quan hệ giữa các biến.

## Số liệu
- 38,4M tham số hoạt động ở chế độ đơn biến, thêm 44,1M cho đa biến.
- GIFT-Eval: hơn Chronos-2-Synth (zero-shot) trên cả 4 thống kê, hơn Chronos-2 khi cùng kho dữ liệu.
- fev-bench: thắng 65–100% tác vụ trước mọi baseline trừ Chronos-2 (hoà khoảng một nửa); Chronos-2 vẫn dẫn điểm skill tổng, với số tham số hoạt động trung bình gấp 2,2 lần.

## Phát hành
- Trọng số mở trên Hugging Face (NX-AI/TiRex-2, cần đồng ý điều kiện), mã trên GitHub NX-AI/tirex-2.
- Bản "Pro" thương mại: streaming, chạy tối ưu trên thiết bị biên / PC công nghiệp, fine-tune, thêm phân loại & hồi quy.

## Hạn chế / chưa có trong nguồn
- Chưa có số đo tốc độ trên CPU cụ thể trong phần tóm tắt.
- Hướng mở tác giả nêu: covariate động.

## Liên quan
- [[Radar — AI dự báo & Tự động hóa thông minh]]
- [[Radar — AI cho năng lượng, khí hậu và ô nhiễm — toà nhà, carbon, phát thải, thời tiết]]