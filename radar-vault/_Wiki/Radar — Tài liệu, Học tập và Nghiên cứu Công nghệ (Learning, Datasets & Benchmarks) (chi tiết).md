---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-07
---

# Tài liệu, Học tập và Nghiên cứu Công nghệ (Learning, Datasets & Benchmarks) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tài liệu, Học tập và Nghiên cứu Công nghệ (Learning, Datasets & Benchmarks)]] · 15 nguồn · 🗓 2026-09-07

## Tổng hợp đầy đủ

- **Đánh giá và Nghiên cứu AI**:
  - **DeepSWE** (bài 44) là bộ [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] đo lường năng lực của các coding agent trên 113 tác vụ kỹ thuật phần mềm dài hạn, thực tế lấy từ các kho mã nguồn mở hoạt động (TypeScript, Go, Python, JS, Rust). Hệ thống sử dụng định dạng tác vụ Harbor với môi trường Docker cô lập và các bộ xác thực (verifier) nghiêm ngặt để chấm điểm dựa trên hành vi thực tế của mã nguồn thay vì so sánh khớp ký tự.
  - **WeatherNext 2 (WN2)** (bài 28) là mô hình dự báo khí quyển và bão nhiệt đới tầm trung toàn cầu do Google DeepMind và Google Research phát triển, kế thừa từ [[Radar — AI cho năng lượng, khí hậu và ô nhiễm — toà nhà, carbon, phát thải, thời tiết|GraphCast]] và GenCast, cung cấp dữ liệu dự báo hàng ngày qua Google Cloud, WeatherLab và OpenMeteo.
  - **Thuật toán đề xuất của X** (bài 38): Bản cập nhật mã nguồn thuật toán "For You" của X làm rõ cơ chế tính trọng số xếp hạng. Trọng số của các hành động (Thích, Chia sẻ, Báo cáo, Chặn) được áp dụng trực tiếp lên *xác suất dự đoán* của hành động đó dựa trên hành vi lịch sử của người dùng, chứ không phải nhân trực tiếp vào số lượng tương tác thô (ví dụ: 1 lượt báo cáo không đơn thuần triệt tiêu 468 lượt thích).
  - **Exploitarium** (bài 30) là kho lưu trữ các mã khai thác lỗ hổng (PoC) công khai, trong đó tác giả tiết lộ đã sử dụng mô hình GPT-5.3 để tự động hóa hoàn toàn quy trình fuzzing dưới sự giám sát chặt chẽ của con người.
- **Tài nguyên học tập và Thư viện**:
  - **Hugging Face Datasets** (bài 14) cung cấp thư viện gọn nhẹ giúp tải nhanh các tập dữ liệu công cộng (với trình tải một dòng lệnh) và tiền xử lý dữ liệu hiệu quả cho các mô hình học máy.
  - **ML-From-Scratch** (bài 27) chứa các bản triển khai thuần túy bằng NumPy của các thuật toán học máy cơ bản (từ hồi quy tuyến tính, CNN đến học tăng cường sâu) nhằm mục đích giúp người học dễ dàng tiếp cận bản chất toán học bên trong mô hình.
  - **System Design 101** (bài 53) giải thích trực quan các khái niệm hệ thống phức tạp (gRPC, NAT, Load Balancer, API Gateway, HTTP/2) bằng hình ảnh đơn giản, hỗ trợ ôn luyện phỏng vấn thiết kế hệ thống.
  - **Awesome Rust** (bài 39) là danh sách tuyển chọn các tài nguyên, thư viện và ứng dụng viết bằng Rust trên nhiều lĩnh vực.
  - **Prompts.chat** (bài 47) (trước đây là Awesome ChatGPT Prompts) là thư viện prompt mã nguồn mở lớn nhất thế giới, đi kèm sách hướng dẫn kỹ thuật prompt tương tác gồm 25 chương.
  - **Fmt** (bài 59) là thư viện định dạng hiện đại cho C++, cung cấp giải pháp thay thế nhanh và an toàn hơn cho stdio của C và iostreams của C++.
- **Hạ tầng cá nhân và Tài liệu**:
  - **Open Brain (OB1)** (bài 33) là lớp hạ tầng bộ nhớ cá nhân tự lưu trữ, kết hợp một cơ sở dữ liệu vector, một cổng AI và một kênh chat để mọi công cụ AI (Claude, ChatGPT, Cursor, Claude Code) có thể truy cập chung một nguồn ký ức duy nhất về người dùng mà không qua SaaS trung gian.
  - **Upstash Context7** (bài 18) giải quyết vấn đề LLM bị thiếu thông tin tài liệu lập trình mới nhất bằng cách tự động kéo tài liệu và ví dụ mã nguồn theo phiên bản trực tiếp từ nguồn vào prompt của người dùng qua CLI hoặc máy chủ MCP.
  - **GitHub Docs** (bài 26) công bố quy trình đồng bộ hóa tài liệu giữa kho lưu trữ công khai `github/docs` và kho nội bộ `github/docs-internal` của nhân viên GitHub.
  - **GitHub upload-artifact** (bài 6) thông báo kế hoạch ngừng hoạt động của phiên bản v3 (vào ngày 30/11/2024) và v1/v2 (vào ngày 30/06/2024), yêu cầu người dùng chuyển sang v4 để tải lên các artifact trong quy trình CI/CD.
  - **Fanqiang** (bài 48) là kho lưu trữ tổng hợp các công cụ và hướng dẫn vượt tường lửa (V2ray, Shadowsocks, Clash) dành cho người dùng tại Trung Quốc đại lục.

## Nguồn (15)
- [[2026-09-07_radar_actionsupload-artifact|actions/upload-artifact]] · [link](https://github.com/actions/upload-artifact)
- [[2026-09-07_radar_huggingfacedatasets|huggingface/datasets]] · [link](https://github.com/huggingface/datasets)
- [[2026-09-06_radar_upstashcontext7|upstash/context7]] · [link](https://github.com/upstash/context7)
- [[2026-09-06_radar_githubdocs|github/docs]] · [link](https://github.com/github/docs)
- [[2026-09-06_radar_eriklindernorenML-From-Scratch|eriklindernoren/ML-From-Scratch]] · [link](https://github.com/eriklindernoren/ML-From-Scratch)
- [[2026-09-06_radar_google-deepmindweathernext|google-deepmind/weathernext]] · [link](https://github.com/google-deepmind/weathernext)
- [[2026-09-06_radar_bikiniexploitarium|bikini/exploitarium]] · [link](https://github.com/bikini/exploitarium)
- [[2026-09-06_radar_Sumanth077Hands-On-AI-Engineer|Sumanth077/Hands-On-AI-Engineering]] · [link](https://github.com/Sumanth077/Hands-On-AI-Engineering)
- [[2026-09-06_radar_NateBJones-ProjectsOB1|NateBJones-Projects/OB1]] · [link](https://github.com/NateBJones-Projects/OB1)
- [[2026-09-05_radar_xai-orgx-algorithm|xai-org/x-algorithm]] · [link](https://github.com/xai-org/x-algorithm)
- [[2026-09-05_radar_rust-unofficialawesome-rust|rust-unofficial/awesome-rust]] · [link](https://github.com/rust-unofficial/awesome-rust)
- [[2026-09-05_radar_datacurve-aideep-swe|datacurve-ai/deep-swe]] · [link](https://github.com/datacurve-ai/deep-swe)
- [[2026-09-05_radar_fpromptschat|f/prompts.chat]] · [link](https://github.com/f/prompts.chat)
- [[2026-09-05_radar_bannedbookfanqiang|bannedbook/fanqiang]] · [link](https://github.com/bannedbook/fanqiang)
- [[2026-09-05_radar_ByteByteGoHqsystem-design-101|ByteByteGoHq/system-design-101]] · [link](https://github.com/ByteByteGoHq/system-design-101)