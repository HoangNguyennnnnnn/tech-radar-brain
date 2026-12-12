---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-03
---

# Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn]] · 6 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Dưới đây là bản ghi chú tổng hợp tin công nghệ đã được tích hợp đầy đủ thông tin cũ và mới, trình bày gọn gàng theo dạng gạch đầu dòng:
***
# TỔNG HỢP TIN CÔNG NGHỆ: AI AGENT VÀ KHẢ NĂNG THAO TÁC THIẾT BỊ
Khả năng tự động hóa tác vụ end-to-end của [[AI Agent]] đang mở rộng mạnh mẽ sang hệ điều hành máy tính (Computer Use), thiết bị di động (Phone Use / Device Control) và môi trường nhà thông minh mà không còn phụ thuộc hoàn toàn vào việc nhận diện hình ảnh nguyên bản.
### 1. Công nghệ thao tác giao diện & Thiết bị (Computer Use / Phone Use)
- **Phone Harness (Bài 3)**:
  - Cho phép các agent như Claude Code hay Codex thao tác trực tiếp trên điện thoại thật (cuộn, chạm, nhập dữ liệu, đọc màn hình) mà không cần can thiệp hệ thống hay cài đặt phần mềm lên điện thoại.
  - Hỗ trợ iPhone thông qua ứng dụng iPhone Mirroring trên macOS 15+ (với iOS 18+) và Android thông qua kết nối ADB trên macOS, Linux, Windows.
  - Nhận diện văn bản và gửi lệnh vuốt/chạm/gõ; đồng thời cung cấp hạ tầng cloud điện thoại ảo hóa với số điện thoại thật và xác thực 2FA.
- **[[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn|agent-desktop]] - Vercel Labs (Bài 19)**:
  - Giải pháp CLI và thư viện C đa nền tảng ([[Radar — Công Cụ Tối Ưu Hệ Điều Hành, Mạng & Tối Ưu Máy Tính|macOS]], [[Radar — Hệ điều hành & Tương tác người dùng|Windows]], Linux) giúp [[AI Agent]] vận hành ứng dụng desktop thông qua cây truy cập ([[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn|Accessibility Tree]]) của hệ điều hành.
  - Trả về cấu trúc/ảnh chụp trạng thái dưới dạng JSON chứa các mã định danh/tham chiếu (`ref`) của thành phần tương tác. Agent thực hiện hành động qua `ref`, loại bỏ hoàn toàn việc khớp điểm ảnh (pixel matching) bằng hình ảnh và duy trì dữ liệu nhạy cảm cục bộ.
- **Skill Recorder - Microsoft**:
  - Ứng dụng ghi lại màn hình và thao tác thực tế (click chuột, chuyển cửa sổ, nhập bàn phím, lệnh terminal, lời thoại).
  - Sử dụng GitHub Copilot CLI để phân tích ý định (intent) và tái cấu trúc hành động thành danh sách các bước có mục đích.
  - Đóng gói thành tệp kỹ năng chuẩn `SKILL.md` hoặc quy trình tự động hóa (Automation) tương thích với Microsoft Copilot Studio, Microsoft Copilot Cowork và Scout.
### 2. Ứng dụng chuyên biệt theo lĩnh vực
- **Bán hàng - Harvey (Bài 47)**: [[AI Agent]] [[Radar — Xu hướng đầu tư, kinh doanh và triển khai AI trong doanh nghiệp|kinh doanh]] tự hoạt động, thực hiện tìm kiếm khách hàng tiềm năng, soạn thảo email cá nhân hóa và quản lý phản hồi nhằm đặt lịch hẹn. Chạy trực tiếp thông qua tài khoản Claude Pro/Max hoặc ChatGPT Codex sẵn có mà không phát sinh chi phí API.
- **Nghiên cứu khoa học - PaperOrchestra (Bài 11)**: Khung multi-agent do [[Radar — Nền tảng Huấn luyện AI & Tự động hoá Viết Báo cáo Khoa học|Google Cloud AI Research]] giới thiệu, giúp tổng hợp ý tưởng và nhật ký thực nghiệm thành bài báo khoa học chuẩn LaTeX đầy đủ biểu đồ và tổng quan tài liệu.
- **[[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|Nhà thông minh]] - [[Radar — Trợ lý AI desktop cục bộ, ứng dụng bàn làm việc và tự động hóa tác vụ|HA-MCP]] (Bài 54)**: Hệ sinh thái kết nối các trợ lý AI thông qua giao thức MCP để điều khiển thiết bị, truy vấn trạng thái và quản lý kịch bản tự động hóa trong Home Assistant.
- **Phone Harness (Bài 3):** Dự án mở ra giải pháp kết nối các agent như Claude Code, Codex tương tác và điều khiển điện thoại thông minh thực tế. Thao tác cuộn, nhấn, nhập liệu, đọc màn hình và xử lý các tác vụ phức tạp (như đặt xe hay xác thực 2FA) được thực hiện thông qua iPhone Mirroring ([[Radar — Công Cụ Tối Ưu Hệ Điều Hành, Mạng & Tối Ưu Máy Tính|macOS]]) hoặc kết nối ADB (Android) mà không cần can thiệp hệ thống hay cài thêm phần mềm lên điện thoại.
- **[[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn|agent-desktop]] (Bài 19):** [[Radar — Công cụ mã nguồn mở, Lập trình và Ứng dụng năng suất|Công cụ mã nguồn mở]] dạng CLI và thư viện C dành cho [[Radar — Công Cụ Tối Ưu Hệ Điều Hành, Mạng & Tối Ưu Máy Tính|macOS]], [[Radar — Hệ điều hành & Tương tác người dùng|Windows]] và Linux cho phép [[AI Agent]] đọc và vận hành ứng dụng desktop thông qua cây trợ năng (OS [[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn|Accessibility Tree]]) của hệ điều hành. Thay vì chụp ảnh màn hình và đối soát điểm ảnh dễ sai lệch, mỗi phần tử giao diện được gán một mã tham chiếu (ref) dạng dữ liệu cấu trúc JSON, giúp agent tương tác chính xác, nhanh chóng và ổn định mà không cần dùng kỹ thuật so khớp pixel.
- **Harvey (Bài 49):** [[AI Agent]] bán hàng vận hành tự động trong quy trình tìm kiếm khách hàng triển vọng, viết email tiếp cận cá nhân hóa, phản hồi thắc mắc và đặt lịch hẹn. Hệ thống sử dụng trực tiếp tài khoản đăng ký Claude Pro/Max hoặc ChatGPT qua CLI tương ứng để thực hiện cuộc gọi mô hình, loại bỏ chi phí tính theo token API.
- **Skill Recorder:** Ứng dụng desktop do Microsoft phát triển, cho phép người dùng ghi lại phiên làm việc thực tế (gồm nhấp chuột, chuyển đổi cửa sổ, lệnh terminal và lời thuyết minh). Thông qua GitHub Copilot CLI, công cụ tự động phân tích ý định cùng các bước thực hiện để đóng gói thành tệp `SKILL.md` hoặc quy trình tự động hóa (Automation), giúp agent ưu tiên dùng lệnh CLI hoặc API thay vì lặp lại thao tác nhấp chuột UI thủ công.
Công nghệ [[AI Agent]] điều khiển thiết bị (Computer/Phone Use) tiếp tục có các bước tiến thực dụng. Công cụ Phone Harness cho phép các agent như Claude Code hoặc Codex truy cập điện thoại iOS (thông qua tính năng iPhone Mirroring trên macOS) hoặc Android (qua adb) để thực hiện các thao tác thực tế như mở ứng dụng, tìm kiếm thông tin và đặt dịch vụ mà không cần cài đặt phần mềm lên thiết bị hay bẻ khóa hệ thống.
Đối với môi trường máy tính để bàn, dự án agent-desktop của Vercel Labs cung cấp công cụ CLI và thư viện C đa nền tảng (macOS, Windows, Linux). Bằng cách truy xuất cấu trúc cây accessibility của hệ điều hành dưới dạng JSON chứa các tham chiếu (ref), agent có thể tương tác trực tiếp với phần mềm desktop mà không cần đến kỹ thuật so khớp điểm ảnh (pixel matching).
Ở khía cạnh tạo kỹ năng cho agent, Microsoft giới thiệu Skill Recorder – ứng dụng desktop ghi lại quá trình thao tác màn hình của người dùng (nhấp chuột, chuyển đổi cửa sổ, lệnh terminal, lời thoại). Sản phẩm tích hợp GitHub Copilot SDK để phân tích mục đích và chuyển đổi chuỗi hành động đó thành tệp quy trình `SKILL.md` hoặc quy trình tự động hóa (Automation) có thể tái sử dụng cho các trợ lý Microsoft Autopilots hay Copilot Studio.
---
Các công cụ mở rộng khả năng điều khiển thiết bị (Computer/Phone Use) cho [[AI Agent]] đang phát triển mạnh mẽ nhằm thay thế tương tác hình ảnh (pixel matching) bằng dữ liệu cấu trúc:
- **Phone Harness**: Cho phép các AI agent như Claude Code, Codex điều khiển điện thoại iOS (thông qua tính năng iPhone Mirroring trên macOS) hoặc Android (qua giao tiếp adb) từ xa. Agent có thể cuộn, chạm, gõ và đọc màn hình mà không cần cài đặt phần mềm trên thiết bị hay can thiệp hệ thống.
- **[[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn|agent-desktop]]**: [[Radar — Công cụ mã nguồn mở, Lập trình và Ứng dụng năng suất|Công cụ mã nguồn mở]] từ Vercel Labs hỗ trợ các hệ điều hành macOS, Windows, Linux. Thay vì chụp màn hình và phân tích điểm ảnh, công cụ trích xuất cây truy cập (Accessibility Tree) dưới dạng dữ liệu JSON chứa mã định danh (`ref`) cho từng phần tử giao diện, giúp agent tương tác chính xác trong quy trình khép kín.
- **Skill Recorder**: Ứng dụng máy tính từ Microsoft cho phép người dùng ghi lại một phiên làm việc thực tế (chặt chẽ giữa cú nhấp chuột, chuyển đổi cửa sổ, lệnh terminal và lời thoại). Dựa trên GitHub Copilot CLI, công cụ tự động tái cấu trúc hành động thành các quy trình SKILL.md hoặc kịch bản tự động hóa tái sử dụng cho các trợ lý như Copilot Studio hoặc Microsoft Copilot Cowork.

## Nguồn (6)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)