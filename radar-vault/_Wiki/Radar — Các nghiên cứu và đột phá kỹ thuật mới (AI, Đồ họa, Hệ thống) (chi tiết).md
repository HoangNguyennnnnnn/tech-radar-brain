---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-16
---

# Các nghiên cứu và đột phá kỹ thuật mới (AI, Đồ họa, Hệ thống) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Các nghiên cứu và đột phá kỹ thuật mới (AI, Đồ họa, Hệ thống)]] · 15 nguồn · 🗓 2026-07-16

## Tổng hợp đầy đủ

- **Đột phá từ [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI|NVIDIA]]**:
  - *DeepStream 9.1 [[Radar — Tùy chỉnh và Mở rộng Khả năng AI|Skills]]*: Giải quyết hạn chế của hệ thống giám sát 2D bằng cách cung cấp khả năng [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video|theo dõi đối tượng]] 3D liên tục khi di chuyển giữa các góc nhìn của nhiều camera khác nhau mà không cần cấu hình thủ công phức tạp.
  - *CUDA 13.3*: Bổ sung tập lệnh PTX cho phép thực hiện phép nhân không nhớ (carryless multiplication) trực tiếp trên GPU, một tính năng vốn chỉ có trên CPU x86 suốt 15 năm qua, giúp tăng tốc đáng kể các thuật toán mã hóa xác thực, mã sửa lỗi và chứng minh tri thức không (zero-knowledge proofs).
  - *OpenUSD*: Cung cấp khung làm việc mở rộng giúp các nhà phát triển xây dựng nhanh các runtime USD nhẹ hơn cho AI vật lý, tích hợp dữ liệu CAD và mô phỏng.
- **Firefox chạy trong WebAssembly**: Một dự án thử nghiệm độc đáo đã biên dịch thành công toàn bộ trình duyệt Firefox (bao gồm công cụ Gecko, các thành phần giao diện và công cụ JS Spidermonkey) sang WebAssembly để chạy trực tiếp trên một thẻ `<canvas>` của trình duyệt khác. Dự án sử dụng giao thức WISP để truyền dữ liệu TCP qua websockets và tiêu tốn hơn 25.000 USD chi phí token (Opus/Fable) cho việc nghiên cứu JIT và gỡ lỗi.
- **Bộ giải mã misa77**: Một codec nén dữ liệu mới được tối ưu hóa để giảm thiểu các nhánh rẽ và tận dụng tối đa khả năng xử lý ngoài thứ tự (out-of-order) của các nhân CPU x86-64 hiện đại. Kết quả thử nghiệm trên tập dữ liệu Silesia cho thấy misa77 đạt tốc độ giải nén từ 4.274 đến 5.219 MB/s, nhanh gấp đôi so với mức 2.505 MB/s của LZ4, dù tốc độ nén chậm hơn nhiều.
- **Khai tử Debian 32-bit**: Phiên bản Debian 12.15 đánh dấu điểm dừng cuối cùng của nhánh hỗ trợ thông thường cho Debian 12 trước khi chuyển giao cho đội ngũ LTS (hỗ trợ đến năm 2028). Đây cũng là dấu mốc kết thúc hỗ trợ chính thức cho kiến trúc x86 32-bit. Kể từ Debian 13 (Trixie), người dùng bắt buộc phải sử dụng CPU 64-bit hoặc tự biên dịch nhân hệ điều hành riêng nếu muốn chạy trên phần cứng 32-bit cũ.
- **Sự cố màn hình BIOS tại Paris**: Một biển báo kỹ thuật số trong thang máy khách sạn Novotel gần tháp Eiffel bị treo ở màn hình cấu hình BIOS American Megatrends, vô tình tiết lộ hệ thống này sử dụng cấu hình phần cứng khá mạnh mẽ so với nhu cầu hiển thị thông tin cơ bản: chip Intel Core i5-10210U (CometLake thế hệ thứ 10) và 8 GB RAM.
- **Cá nhân hóa không cần cookie tại Airbnb**: Hệ thống "Proximity Features" giải quyết bài toán đề xuất cho lượng lớn người dùng chưa đăng nhập hoặc truy cập lần đầu từ các kênh quảng cáo trả phí. Bằng cách sử dụng dữ liệu geo-IP và thuật toán phân cụm thích ứng, hệ thống gom nhóm khoảng 1.000 người dùng ở gần nhau về mặt địa lý để tạo ra các tín hiệu đề xuất chung mà không cần lưu trữ mã định danh cá nhân lâu dài, đảm bảo tuân thủ các quy định nghiêm ngặt về quyền riêng tư.
- **Thương vụ M&A của Whatnot**: Ứng dụng mua sắm livestream Whatnot đã mua lại Shaped, một công ty chuyên về hệ thống tìm kiếm và đề xuất thời gian thực. Thương vụ này giúp giải quyết bài toán đề xuất đặc thù của thương mại điện tử trực tiếp, nơi lượng hàng tồn kho, các phiên đấu giá và nhu cầu của người mua thay đổi liên tục theo từng giây.
- **Các nghiên cứu học thuật nổi bật**:
  - *Mechanistic World Models* ([[Radar — Các nghiên cứu khoa học nổi bật về AI (arXiv)|arXiv]]:2607.12474v1): Đề xuất một mô hình [[Radar — Cập Nhật Trợ Lý Sáng Tạo và Tính Năng AI Doanh Nghiệp|thiết kế AI]] mới đặt các cơ chế giải thích được làm trung tâm của biểu diễn và tính toán, hướng tới việc giúp AI tự động khám phá các quy luật khoa học thay vì chỉ dừng lại ở việc dự báo kết quả dựa trên dữ liệu.
  - *Internet of Agentic Things (IoAT)* ([[Radar — Các nghiên cứu khoa học nổi bật về AI (arXiv)|arXiv]]:2607.12662v1): Khung kiến trúc tích hợp [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]], [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|IoT]], hệ thống vật lý không gian mạng và [[Radar — AI trong khoa học xã hội — mô phỏng dân số, truyền thông, lịch sử|bản sao số]] (digital twins) thành một hệ thống điều phối vòng lặp kín, ứng dụng thử nghiệm trong quản lý tòa [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|nhà thông minh]].
  - *Machine [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|Unlearning]] (GSUO)* (arXiv:2607.11975v1): Khung tối ưu hóa giúp mô hình AI "[[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]]" đi các dữ liệu nhạy cảm một cách chính xác bằng cách sử dụng các tín hiệu dẫn đường mịn, tránh tình trạng [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] quá mức làm hỏng hiệu năng mô hình hoặc [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] chưa đủ gây rò rỉ thông tin.
  - *ReDiTT* (arXiv:2607.12391v1): Mô hình khuếch tán điều kiện tăng cường truy xuất trong không gian ẩn, giúp cải thiện độ chính xác và tính đa dạng của các dự báo [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|chuỗi thời gian]] không đồng bộ trong dài hạn.
  - *Dự báo danh mục đầu tư NAVIS* (arXiv:2607.12067v1): Mô hình học máy đồ thị thời gian đạt điểm số NDCG thử nghiệm vượt trội (0.9127) trong việc dự báo tỷ trọng danh mục đầu tư của các quỹ lớn dựa trên dữ liệu biểu mẫu SEC Form 13F.
  - *Xác thực nguồn gốc ảnh tổng hợp* (arXiv:2607.12052v1): Nghiên cứu chỉ ra rằng độ chính xác của việc xác định công cụ tạo ảnh AI (generator) đạt đỉnh ở các lớp biểu diễn trung gian của CLIP và DINOv2, đồng thời việc lựa chọn ảnh tham chiếu có ràng buộc ngữ nghĩa giúp cải thiện hiệu quả phân loại khi ngân sách dữ liệu hạn chế.
  - *Mô hình [[Radar — Suy luận đặc tả phần mềm ẩn bằng phương pháp Neuro-symbolic|Neuro-Symbolic]] giải Sudoku* (arXiv:2607.12711v1): Tích hợp bộ giải [[Radar — Kỹ thuật Tối ưu Thuật toán, Hợp nhất Mô hình và Giải mã Tri thức (LLM|MaxSAT]] vào quá trình suy luận của mô hình thị giác-ngôn ngữ (VLM) để đóng vai trò như một bộ kiểm tra tính nhất quán logic, giúp sửa lỗi và tăng tỷ lệ giải thành công các câu đố Sudoku dạng lưới.
  - *TSCA-Net* (arXiv:2607.11939v1): Khung dự báo quỹ đạo người đi bộ trong môi trường đông đúc bằng cách sử dụng cơ chế chú ý temporal-spatial clique và mạng Kolmogorov-Arnold (KAN) để tự động điều chỉnh độ phân giải lưới giải mã theo độ phức tạp của chuyển động.
  - *Ontological Inversion* (arXiv:2607.11958v1): Nghiên cứu dưới Nguyên lý Năng lượng Tự do (Free Energy Principle) chỉ ra sự phân tách rõ rệt giữa khả năng biểu diễn (những gì hệ thống có thể phân biệt) và hành vi mặc định (những gì hệ thống tự tạo ra khi không bị ràng buộc) khi một hệ thống AI chuyển dịch hoàn toàn mặc định sang một môi trường tổng hợp mới.

## Nguồn (15)
- [[2026-07-16_radar_Develop_Lightweight_USD_Runtim|Develop Lightweight USD Runtimes Faster with AI Agents]] · [link](https://developer.nvidia.com/blog/develop-lightweight-usd-runtimes-faster-with-ai-agents/feed/) · 📅 2026-07-15T21:57:41Z
- [[2026-07-16_radar_Build_a_Multi-Camera_3D_Tracki|Build a Multi-Camera 3D Tracking Application with NVIDIA DeepStream 9.1 Skills]] · [link](https://developer.nvidia.com/blog/build-a-multi-camera-3d-tracking-application-with-nvidia-deepstream-9-1-skills/feed/) · 📅 2026-07-15T21:52:06Z
- [[2026-07-16_radar_Show_HN_Firefox_in_WebAssembly|Show HN: Firefox in WebAssembly]] · [link](https://developer.puter.com/labs/firefox-wasm/) · 📅 Wed, 15 Jul 2026 21:00:17 +0000
- [[2026-07-16_radar_Building_Faster_Cryptography_w|Building Faster Cryptography with Carryless Multiplication in NVIDIA CUDA 13.3]] · [link](https://developer.nvidia.com/blog/building-faster-cryptography-with-carryless-multiplication-in-nvidia-cuda-13-3/feed/) · 📅 2026-07-15T17:37:26Z
- [[2026-07-16_radar_Whatnot_acquires_Shaped_to_pow|Whatnot acquires Shaped to power real-time live shopping recommendations]] · [link](https://techcrunch.com/2026/07/15/whatnot-acquires-shaped-to-power-real-time-live-shopping-recommendations/) · 📅 Wed, 15 Jul 2026 17:00:00 +0000
- [[2026-07-16_radar_Show_HN_misa77_-_a_codec_that_|Show HN: misa77 - a codec that decodes 2x faster than LZ4 (at better ratios)]] · [link](https://github.com/welcome-to-the-sunny-side/misa77) · 📅 Wed, 15 Jul 2026 15:58:59 +0000
- [[2026-07-16_radar_A_moment_of_silence_please_for|A moment of silence, please, for the final release of Debian on x86-32]] · [link](https://www.theregister.com/os-platforms/2026/07/15/a-moment-of-silence-please-for-the-final-release-of-debian-on-x86-32/5271198) · 📅 Wed, 15 Jul 2026 12:44:00 +0200
- [[2026-07-16_radar_Software_bloat_This_elevator_n|Software bloat? This elevator needs an 8GB Core i5]] · [link](https://www.theregister.com/offbeat/2026/07/15/software-bloat-this-elevator-needs-an-8gb-core-i5/5270901) · 📅 Wed, 15 Jul 2026 11:15:00 +0200
- [[2026-07-16_radar_From_Observation_to_Insight_Me|From Observation to Insight: Mechanistic World Models and the Quest for Autonomous Discovery]] · [link](https://arxiv.org/abs/2607.12474) · 📅 Wed, 15 Jul 2026 00:00:00 -0400
- [[2026-07-16_radar_Internet_of_Agentic_Things_Net|Internet of Agentic Things: Networked AI Agents for Closed-Loop IoT Orchestration]] · [link](https://arxiv.org/abs/2607.12662) · 📅 Wed, 15 Jul 2026 00:00:00 -0400
- [[2026-07-16_radar_Signal-Guided_Optimization_for|Signal-Guided Optimization for Machine Unlearning]] · [link](https://arxiv.org/abs/2607.11975) · 📅 Wed, 15 Jul 2026 00:00:00 -0400
- [[2026-07-16_radar_ReDiTT_Retrieval_Augmented_Con|ReDiTT: Retrieval Augmented Conditional Diffusion Transformers for Asynchronous Time Series]] · [link](https://arxiv.org/abs/2607.12391) · 📅 Wed, 15 Jul 2026 00:00:00 -0400
- [[2026-07-16_radar_Institutional_Equity_Holdings_|Institutional Equity Holdings Prediction Using Node Affinities of Dynamic Graphs]] · [link](https://arxiv.org/abs/2607.12067) · 📅 Wed, 15 Jul 2026 00:00:00 -0400
- [[2026-07-16_radar_Representation_and_Reference_S|Representation and Reference Selection in Training-Free Synthetic Image Attribution]] · [link](https://arxiv.org/abs/2607.12052) · 📅 Wed, 15 Jul 2026 00:00:00 -0400
- [[2026-07-16_radar_Proximity_Features_Privacy-Com|Proximity Features: Privacy-Compliant Cold-Start Personalization at Airbnb]] · [link](https://arxiv.org/abs/2607.12246) · 📅 Wed, 15 Jul 2026 00:00:00 -0400