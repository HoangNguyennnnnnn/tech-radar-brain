---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-10-19'
---

# Ứng dụng Chuyên biệt và Giải pháp Kỹ thuật — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng Chuyên biệt và Giải pháp Kỹ thuật]] · 15 nguồn · 🗓 2026-10-15

## Tổng hợp đầy đủ

Phần này tổng hợp các dự án và ứng dụng chuyên biệt, thể hiện sự đa dạng trong việc áp dụng công nghệ để giải quyết các vấn đề cụ thể hoặc tạo ra trải nghiệm mới.

Trong lĩnh vực quản lý tri thức, **EdgeQuake (3)** là một hệ thống Graph-RAG hiệu suất cao được viết bằng Rust. Nó chuyển đổi tài liệu thành đồ thị tri thức để cải thiện khả năng truy xuất và tạo sinh thông tin. EdgeQuake chạy với Docker, [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] và bất kỳ LLM nào (đám mây hoặc cục bộ). **Open Ontologies (41)** là một công cụ được viết bằng Rust, giúp lập kế hoạch, áp dụng và hoàn tác các thay đổi đối với một ontology sản xuất, cung cấp báo cáo phạm vi ảnh hưởng và bằng chứng có thể kiểm tra lại.

Về giao diện người dùng và sáng tạo, **Open Intelligent UI (11)** là một framework UI tạo sinh mã nguồn mở. Giao diện chat của nó biến câu hỏi thành giải thích, so sánh và các công cụ làm việc tương tác. Được xây dựng với CopilotKit và AG-UI, agent có thể chọn giữa câu trả lời văn bản, thành phần native hoặc UI tương tác tùy chỉnh. **Anatomy (27)** là một trình khám phá giải phẫu người 3D tương tác, được xây dựng bằng Three.js với GPT 5.6 Sol. **ArtCraft (48)** là một IDE cho các nghệ sĩ, cung cấp engine tạo hình có chủ đích cho việc tạo hình ảnh và video AI tương tác, với các công cụ trực quan để đạt được kết quả chính xác và lặp lại.

Trong lĩnh vực bảo mật và phân tích, **Decepticon (22)** là một Autonomous Hacking Agent cho Red Team, có cả sản phẩm thương mại đám mây và CLI mã nguồn mở. Nó hỗ trợ macOS, Linux, Windows và có thể tích hợp với Claude Code hoặc Codex. **ALEAPP (32)** (Android Logs Events And Protobuf Parser) là một công cụ pháp y kỹ thuật số để phân tích log và sự kiện Android, có sẵn các bản phát hành pre-built cho Windows, macOS, Linux. **Shodan Python (52)** là thư viện Python và CLI chính thức cho Shodan, công cụ tìm kiếm các thiết bị kết nối Internet, cung cấp quyền truy cập vào dữ liệu Shodan để tự động hóa tác vụ và tích hợp.

Đối với giải trí và phần cứng, **slot (19)** là một CFW (Custom Firmware) tùy chỉnh, tập trung vào Game Boy cho Anbernic RG SP, hỗ trợ các tựa game GBA, GBC, GB. Frontend của nó được viết bằng Rust, với sự hỗ trợ của Claude Opus. **ALVR (50)** là một dự án cho phép stream game VR từ PC đến headset qua Wi-Fi, hỗ trợ Apple Vision Pro, Quest, Pico, Vive Focus và chạy trên Windows, Linux. **AnyPS5 (53)** là một công cụ tự động port các executable của PS5 sang Linux và Windows, bao gồm relinker và triển khai các thư viện prx hệ thống mà không cần giả lập. **ok-wuthering-waves (58)** là một chương trình tự động hóa dựa trên nhận dạng hình ảnh cho game Wuthering Waves, hỗ trợ chạy nền và mô phỏng thao tác người dùng qua giao diện Windows.

Trong các tiện ích hệ thống và phát triển, **cmux (37)** là một terminal macOS dựa trên Ghostty với các tab dọc và thông báo cho AI coding agent, được xây dựng để đa nhiệm, tổ chức và lập trình. Nó bao gồm trình duyệt trong ứng dụng, SSH và chế độ Claude Code Teams. **OpenCore Legacy Patcher (51)** là một dự án Python cho phép chạy và mở khóa các tính năng của macOS trên các máy Mac được hỗ trợ và không được hỗ trợ, hỗ trợ macOS Big Sur trở lên trên các máy Mac cũ từ năm 2007.

Cuối cùng, **F1 Race Replay (33)** là một ứng dụng Python để trực quan hóa dữ liệu và phát lại các sự kiện cuộc đua Công thức 1 với điều khiển tương tác và giao diện đồ họa, hiển thị vị trí lái xe theo thời gian thực, xe an toàn và dữ liệu telemetry.

## Nguồn (15)
- [[2026-10-15_radar_raphaelmansuyedgequake|raphaelmansuy/edgequake]] · [link](https://github.com/raphaelmansuy/edgequake)
- [[2026-10-13_radar_CopilotKitOpenIntelligentUI|CopilotKit/OpenIntelligentUI]] · [link](https://github.com/CopilotKit/OpenIntelligentUI)
- [[2026-10-12_radar_BrandonKowalskislot|BrandonKowalski/slot]] · [link](https://github.com/BrandonKowalski/slot)
- [[2026-10-12_radar_BitterSecurityDecepticon|BitterSecurity/Decepticon]] · [link](https://github.com/BitterSecurity/Decepticon)
- [[2026-10-10_radar_thebuggeddevanatomy|thebuggeddev/anatomy]] · [link](https://github.com/thebuggeddev/anatomy)
- [[2026-10-10_radar_abrignoniALEAPP|abrignoni/ALEAPP]] · [link](https://github.com/abrignoni/ALEAPP)
- [[2026-10-10_radar_IAmTomShawf1-race-replay|IAmTomShaw/f1-race-replay]] · [link](https://github.com/IAmTomShaw/f1-race-replay)
- [[2026-10-09_radar_manaflow-aicmux|manaflow-ai/cmux]] · [link](https://github.com/manaflow-ai/cmux)
- [[2026-10-09_radar_fabio-rovaiopen-ontologies|fabio-rovai/open-ontologies]] · [link](https://github.com/fabio-rovai/open-ontologies)
- [[2026-10-07_radar_storytoldartcraft|storytold/artcraft]] · [link](https://github.com/storytold/artcraft)
- [[2026-10-07_radar_alvr-orgALVR|alvr-org/ALVR]] · [link](https://github.com/alvr-org/ALVR)
- [[2026-10-07_radar_dortaniaOpenCore-Legacy-Patche|dortania/OpenCore-Legacy-Patcher]] · [link](https://github.com/dortania/OpenCore-Legacy-Patcher)
- [[2026-10-07_radar_achilleanshodan-python|achillean/shodan-python]] · [link](https://github.com/achillean/shodan-python)
- [[2026-10-07_radar_boykopovarAnyPS5|boykopovar/AnyPS5]] · [link](https://github.com/boykopovar/AnyPS5)
- [[2026-10-06_radar_ok-oldkingok-wuthering-waves|ok-oldking/ok-wuthering-waves]] · [link](https://github.com/ok-oldking/ok-wuthering-waves)

## Liên quan
- [[Radar — AI Chuyên sâu- RAG Đồ thị, An ninh Mạng, Tái tạo 3D & Khoa học]]