---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-20
---

# Mô hình AI tạo sinh & Công nghệ đa phương tiện — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI tạo sinh & Công nghệ đa phương tiện]] · 6 nguồn · 🗓 2026-09-20

## Tổng hợp đầy đủ

# KẾT QUẢ (bản đã tích hợp = giữ hết cũ + thêm mới):

- **Dự báo chuỗi thời gian với TimesFM 3.0**: Mô hình decoder-only (chỉ giải mã) được huấn luyện trước của Google Research nâng cấp lên phiên bản 3.0, hỗ trợ dự báo chuỗi thời gian đa biến bản xứ (tự nhiên), hỗ trợ biến đồng biến (covariates) trong quá khứ và tương lai, đạt hiệu năng zero-shot vượt trội. Mô hình được tích hợp trong BigQuery ML, Google Sheets và Vertex Model Garden.
- **Tạo video dài với LongCat-Video**: Mô hình 13.6B parameters (tham số) của Meituan thống nhất các tác vụ Text-to-Video, Image-to-Video và Video-Continuation. Được huấn luyện trước trên các tác vụ kéo dài video, mô hình kết hợp kỹ thuật Block Sparse Attention, chiến lược tạo thô-đến-tinh (coarse-to-fine) và học tăng cường phản hồi từ con người đa phần thưởng (multi-reward RLHF/GRPO) để tạo ra các video dài vài phút ở độ phân giải 720p, 30fps mà không bị trôi màu hay giảm chất lượng.
- **Lập trình video với Remotion**: Cho phép các nhà phát triển và AI Agent tạo video bằng mã nguồn React. Remotion hỗ trợ kết xuất hàng loạt (batch rendering) hàng triệu video trên hạ tầng tự lưu trữ (Lambda, Vercel) và cung cấp các kỹ năng chuyên biệt để Agent có thể tự viết code tạo video.
- **Thị giác máy tính với Supervision**: Thư viện Python của Roboflow đóng vai trò là cầu nối trung lập với các mô hình thị giác máy tính (Ultralytics, Transformers, MMDetection). Nó cung cấp các khối dựng sẵn để tải dữ liệu, đếm vùng thời gian thực và vẽ các hộp nhận diện (annotators).
- **Trích xuất thực thể và quan hệ với GLiNER2**: Họ mô hình mã hóa điều kiện theo schema cho các tác vụ NER (nhận dạng thực thể có tên), phân loại văn bản, trích xuất dữ liệu cấu trúc và quan hệ. GLiNER2 hỗ trợ hai kiến trúc: span (GLiNER2 - lưới span cố định) và boundary (GLiNER2.5 - cặp start/end thưa thớt). Mô hình được tối ưu hóa cho CPU, đảm bảo quyền riêng tư 100% cục bộ.
- **Xử lý thông tin tài chính với QuantMind**: Khung xử lý thông tin tài chính định lượng, chuyển đổi các nguồn tài liệu thô (báo cáo, tin tức) thành tri thức tài chính có định dạng, nguồn dẫn và mốc thời gian rõ ràng. Dự án được tái cấu trúc vào tháng 07/2026 để trở nên thân thiện với các coding agent tự động xây dựng pipeline.

## Nguồn (6)
- [[2026-09-20_radar_fastino-aiGLiNER2|fastino-ai/GLiNER2]] · [link](https://github.com/fastino-ai/GLiNER2)
- [[2026-09-19_radar_google-researchtimesfm|google-research/timesfm]] · [link](https://github.com/google-research/timesfm)
- [[2026-09-19_radar_LLMQuantquant-mind|LLMQuant/quant-mind]] · [link](https://github.com/LLMQuant/quant-mind)
- [[2026-09-18_radar_meituan-longcatLongCat-Video|meituan-longcat/LongCat-Video]] · [link](https://github.com/meituan-longcat/LongCat-Video)
- [[2026-09-18_radar_remotion-devremotion|remotion-dev/remotion]] · [link](https://github.com/remotion-dev/remotion)
- [[2026-09-17_radar_roboflowsupervision|roboflow/supervision]] · [link](https://github.com/roboflow/supervision)