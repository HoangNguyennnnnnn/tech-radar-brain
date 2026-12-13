---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-09-09'
---

# Cơ sở hạ tầng dữ liệu và Tối ưu hóa hiệu năng AI (Databases & High-Performance — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ sở hạ tầng dữ liệu và Tối ưu hóa hiệu năng AI (Databases & High-Performance]] · 5 nguồn · 🗓 2026-09-07

## Tổng hợp đầy đủ

- **SpacetimeDB** (bài 9): Cơ sở dữ liệu quan hệ kiêm máy chủ ứng dụng. Lập trình viên tải trực tiếp logic nghiệp vụ (viết bằng Rust, C#, TS, C++) vào cơ sở dữ liệu. SpacetimeDB biên dịch và chạy logic này bên trong DB thông qua WebAssembly, tự động đồng bộ hóa trạng thái đến các client kết nối thời gian thực, loại bỏ hoàn toàn nhu cầu về máy chủ trung gian, container hay Kubernetes.
- **SGLang & Miles (Tối ưu hóa LLM/VLM)**:
  - **SGLang** (bài 21) là framework phục vụ (serving) hiệu năng cao cho LLM và mô hình đa phương thức. Framework này liên tục cập nhật hỗ trợ "day-0" cho các mô hình mới như Kimi K3, [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|DeepSeek-V4]], GLM5.2 NVFP4, và chạy bản địa trên cả [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|TPU]] (qua SGLang-Jax) lẫn GPU [[Radar — Phần cứng & Kiến trúc hạ tầng tối ưu cho AI Agent|NVIDIA GB300 NVL72]] (tăng hiệu năng suy luận lên tới 25 lần).
  - **Miles** (bài 20) là framework học tăng cường (Reinforcement Learning) cấp doanh nghiệp dành cho quá trình post-training mô hình quy mô lớn. Miles kết hợp SGLang để tạo dữ liệu đầu ra (rollout) tốc độ cao và Megatron-LM để huấn luyện phân tán, hỗ trợ các định dạng số chính xác thấp như MXFP8 và NVFP4 trên kiến trúc Blackwell.
- **Lưu trữ hiệu năng cao**:
  - **RustFS** (bài 37) là hệ thống lưu trữ đối tượng phân tán, tương thích S3 viết bằng Rust dưới giấy phép Apache 2.0. Thử nghiệm cho thấy RustFS đạt tốc độ nhanh hơn 2.3 lần so với MinIO đối với các payload đối tượng nhỏ (4KB), tối ưu cho data lake và tải công việc AI.
  - **GreptimeDB** (bài 40) là cơ sở dữ liệu quan sát (observability) mã nguồn mở, cho phép lưu trữ đồng thời metrics, logs và traces trên một công cụ lưu trữ dạng cột duy nhất chạy trên hạ tầng lưu trữ đối tượng, hỗ trợ truy vấn [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]] và PromQL trực tiếp mà không cần di chuyển dữ liệu giữa các DB khác nhau.

---

## Nguồn (5)
- [[2026-09-07_radar_clockworklabsSpacetimeDB|clockworklabs/SpacetimeDB]] · [link](https://github.com/clockworklabs/SpacetimeDB)
- [[2026-09-06_radar_radixarkmiles|radixark/miles]] · [link](https://github.com/radixark/miles)
- [[2026-09-06_radar_sgl-projectsglang|sgl-project/sglang]] · [link](https://github.com/sgl-project/sglang)
- [[2026-09-05_radar_rustfsrustfs|rustfs/rustfs]] · [link](https://github.com/rustfs/rustfs)
- [[2026-09-06_radar_GreptimeTeamgreptimedb|GreptimeTeam/greptimedb]] · [link](https://github.com/GreptimeTeam/greptimedb)

## Liên quan
- [[Radar — Cơ sở dữ liệu, Môi trường Phát triển và Quản lý Hệ thống]]