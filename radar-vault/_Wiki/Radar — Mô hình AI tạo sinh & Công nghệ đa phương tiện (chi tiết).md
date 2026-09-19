---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-09-19
status: draft
source_count: 4
---

# Mô hình AI tạo sinh & Công nghệ đa phương tiện — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI tạo sinh & Công nghệ đa phương tiện]] · 4 nguồn · 🗓 2026-09-19

## Tổng hợp đầy đủ

- **Dự báo chuỗi thời gian với TimesFM 3.0**: Mô hình decoder-only của Google Research nâng cấp lên phiên bản 3.0, hỗ trợ dự báo chuỗi thời gian đa biến bản xứ, hỗ trợ biến đồng biến (covariates) trong quá khứ và tương lai, đạt hiệu năng zero-shot vượt trội. Mô hình được tích hợp trong BigQuery ML, Google Sheets và Vertex Model Garden.
- **Tạo video dài với LongCat-Video**: Mô hình 13.6B parameters của Meituan thống nhất các tác vụ Text-to-Video, Image-to-Video và Video-Continuation. Nhờ kỹ thuật Block Sparse Attention và học tăng cường phản hồi từ con người đa phần thưởng (multi-reward RLHF/GRPO), mô hình có thể tạo ra các video dài vài phút ở độ phân giải 720p, 30fps mà không bị trôi màu hay giảm chất lượng.
- **Lập trình video với Remotion**: Cho phép các nhà phát triển và AI Agent tạo video bằng mã nguồn React. Remotion hỗ trợ kết xuất hàng loạt (batch rendering) hàng triệu video trên hạ tầng tự lưu trữ (Lambda, Vercel) và cung cấp các kỹ năng chuyên biệt để Agent có thể tự viết code tạo video.
- **Thị giác máy tính với Supervision**: Thư viện Python của Roboflow đóng vai trò là cầu nối trung lập với các mô hình thị giác máy tính (Ultralytics, Transformers, MMDetection). Nó cung cấp các khối dựng sẵn để tải dữ liệu, đếm vùng thời gian thực và vẽ các hộp nhận diện (annotators).

## Nguồn (4)
- [[2026-09-19_radar_google-researchtimesfm|google-research/timesfm]] · [link](https://github.com/google-research/timesfm)
- [[2026-09-18_radar_meituan-longcatLongCat-Video|meituan-longcat/LongCat-Video]] · [link](https://github.com/meituan-longcat/LongCat-Video)
- [[2026-09-18_radar_remotion-devremotion|remotion-dev/remotion]] · [link](https://github.com/remotion-dev/remotion)
- [[2026-09-17_radar_roboflowsupervision|roboflow/supervision]] · [link](https://github.com/roboflow/supervision)
