---
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Giả lập, Đồ họa và Đa phương tiện — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giả lập, Đồ họa và Đa phương tiện]] · 11 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **ALVR (Air Light VR)**: Dự án mã nguồn mở cho phép truyền phát các tựa game VR từ PC chạy Windows/Linux (yêu cầu GPU NVIDIA/AMD/Intel hỗ trợ mã hóa video) sang các thiết bị kính thực tế ảo độc lập như Apple Vision Pro, Meta Quest (1/2/3/3S/Pro), Pico (Neo 3/4), Vive Focus 3 qua mạng Wi-Fi.
- **Công nghệ giả lập và tái cấu trúc**:
  - **AnyPS5**: Công cụ tự động chuyển đổi tệp thực thi của PS5 sang định dạng gốc của Linux và Windows mà không cần giả lập phần cứng hay chạy tiến trình runtime riêng biệt. Dự án tích hợp bộ biên dịch lại shader sang định dạng SPIR-V và hỗ trợ tay cầm qua SDL.
  - **touchHLE**: Trình giả lập mức cao (High-level emulator) viết bằng Rust dành cho các ứng dụng iOS đời đầu (iPhone OS 2.x, 3.x và iOS 4.0.x). Thay vì mô phỏng trực tiếp phần cứng iPhone, touchHLE tự đóng vai trò là hệ điều hành iOS và cung cấp các triển khai riêng của các framework hệ thống (UIKit, Foundation, OpenGL ES).
  - **benilla**: Client game World of Warcraft 1.12.1 được viết lại hoàn toàn từ đầu bằng Rust và Bevy. Dự án tự xây dựng các bộ đọc định dạng tệp gốc (MPQ, BLP, DBC, ADT, M2, WMO), hệ thống kết xuất thế giới, đổ bóng, hoạt ảnh nhân vật và kết nối trực tiếp đến máy chủ qua giao thức gốc.
- **Đồ họa và Sáng tạo nội dung**:
  - **ArtCraft**: IDE dành cho nghệ sĩ và nhà làm phim kết hợp công cụ AI. Phần mềm hỗ trợ sắp đặt cảnh 3D, ghép ảnh 2D nhiều lớp, chuyển đổi hình ảnh thành lưới 3D (Image to 3D Mesh), thiết lập tư thế nhân vật và giữ nhất quán danh tính nhân vật qua nhiều khung hình.
  - **UniMate**: Mô hình thống nhất được chấp nhận tại hội thảo SIGGRAPH Asia 2026, cho phép tạo hoạt ảnh cho nhiều loại khung xương khác nhau (hai chân, bốn chân, chim, côn trùng, bò sát). Dự án đi kèm bộ dữ liệu UniML3D chứa 13.006 chuỗi chuyển động ghép cặp với văn bản mô tả.
  - **Vela**: Thư viện biểu đồ tài chính hiệu năng cao cho web phát triển bởi LuxAlgo. Vela sử dụng nhân kết xuất WebGL2 gốc (hỗ trợ fallback về Canvas2D) và giữ phần lõi không đầu (headless) để lập trình viên dễ dàng tùy biến giao diện và tích hợp các chỉ báo kỹ thuật.
  - **AutoShorts**: Ứng dụng desktop chạy cục bộ (Tauri 2, React, Rust, SQLite) giúp chuyển đổi video dài thành các đoạn clip ngắn định dạng dọc (9:16). Hệ thống tự động trích xuất âm thanh, chuyển ngữ bằng Deepgram, phân tích và xếp hạng độ lan truyền (viral) bằng DeepSeek hoặc Claude, sau đó tự động cắt khung hình bằng ffmpeg.
  - **ok-wuthering-waves**: Công cụ tự động hóa trò chơi Wuthering Waves (鸣潮) chạy ẩn dưới nền dựa trên công nghệ nhận diện hình ảnh, mô phỏng thao tác người dùng qua API [[Radar — Hệ điều hành & Tương tác người dùng|Windows]] mà không can thiệp vào bộ nhớ hay tệp tin game.
Sự giao thoa giữa [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính|đồ họa máy tính]], giả lập game và AI đang mang lại những công cụ sáng tạo mạnh mẽ. `ArtCraft` hoạt động như một môi trường phát triển tích hợp (IDE) dành cho các nhà làm phim và thiết kế, cho phép họ sắp xếp bối cảnh trong không gian 3D, ghép lớp hình ảnh 2D, chuyển đổi ảnh thành lưới 3D (3D Mesh) và tạo dáng nhân vật trước khi đưa vào các mô hình AI để tạo ra kết quả hình ảnh/video có tính nhất quán cao.
Trong lĩnh vực nghiên cứu hoạt ảnh, mô hình `UniMate` (được chấp nhận tại SIGGRAPH Asia 2026) đã giải quyết thách thức tạo chuyển động cho các cấu trúc xương khác nhau. Đi kèm với tập dữ liệu UniML3D gồm hơn 13.000 chuỗi chuyển động ghép cặp với văn bản, UniMate có thể tạo hoạt ảnh mượt mà cho cả động vật hai chân, bốn chân, chim, côn trùng và các vật thể khớp cứng.
Về mảng giả lập và bảo tồn trò chơi:
- `AnyPS5` là công cụ tự động chuyển đổi tệp thực thi của PS5 sang định dạng bản địa của Linux và Windows mà không cần lớp giả lập cồng kềnh, hỗ trợ biên dịch lại shader sang SPIR-V và ánh xạ tay cầm qua SDL.
- `touchHLE` sử dụng phương pháp giả lập bậc cao (HLE) viết bằng Rust để thay thế hệ điều hành iOS sơ khai, cho phép chạy trực tiếp các tựa game iPhone/iPad cũ (từ iPhone OS 2.x đến iOS 4.0.x) trên các hệ điều hành hiện đại và Android.
- `Benilla` là một dự án đầy tham vọng viết lại hoàn toàn client World of Warcraft phiên bản 1.12.1 bằng Rust và Bevy, tự xử lý toàn bộ chuỗi tệp tài nguyên (MPQ, BLP, DBC, ADT...) và giao thức mạng gốc mà không sử dụng bất kỳ mã nguồn gốc nào của Blizzard.
Bên cạnh đó, `ALVR` (Air Light VR) tiếp tục là giải pháp mã nguồn mở hàng đầu để truyền phát các tựa game VR từ PC chạy Windows/Linux đến các thiết bị kính thực tế ảo độc lập như Apple Vision Pro, Meta Quest, Pico và Vive Focus thông qua kết nối Wi-Fi.
---

## Nguồn (11)
- [[2026-10-07_radar_alvr-orgALVR|alvr-org/ALVR]] · [link](https://github.com/alvr-org/ALVR)
- [[2026-10-07_radar_storytoldartcraft|storytold/artcraft]] · [link](https://github.com/storytold/artcraft)
- [[2026-10-07_radar_boykopovarAnyPS5|boykopovar/AnyPS5]] · [link](https://github.com/boykopovar/AnyPS5)
- [[2026-10-06_radar_ok-oldkingok-wuthering-waves|ok-oldking/ok-wuthering-waves]] · [link](https://github.com/ok-oldking/ok-wuthering-waves)
- [[2026-10-05_radar_samwhosungbenilla|samwhosung/benilla]] · [link](https://github.com/samwhosung/benilla)
- [[2026-10-04_radar_touchHLEtouchHLE|touchHLE/touchHLE]] · [link](https://github.com/touchHLE/touchHLE)
- [[2026-10-04_radar_LuxAlgoVela|LuxAlgo/Vela]] · [link](https://github.com/LuxAlgo/Vela)
- [[2026-10-04_radar_Friedrich-MUniMate|Friedrich-M/UniMate]] · [link](https://github.com/Friedrich-M/UniMate)
- [[2026-10-02_radar_JayWebtechautoshorts|JayWebtech/autoshorts]] · [link](https://github.com/JayWebtech/autoshorts)
- [[2026-10-07_radar_dortaniaOpenCore-Legacy-Patche|dortania/OpenCore-Legacy-Patcher]] · [link](https://github.com/dortania/OpenCore-Legacy-Patcher)
- [[2026-10-04_radar_pablostanleyyoinks|pablostanley/yoinks]] · [link](https://github.com/pablostanley/yoinks)