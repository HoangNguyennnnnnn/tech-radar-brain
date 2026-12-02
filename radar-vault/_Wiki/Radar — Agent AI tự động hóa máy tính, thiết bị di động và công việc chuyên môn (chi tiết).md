---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-02
---

# Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn]] · 6 nguồn · 🗓 2026-12-02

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
- **agent-desktop - Vercel Labs (Bài 19)**:
  - Giải pháp CLI và thư viện C đa nền tảng (macOS, Windows, Linux) giúp [[AI Agent]] vận hành ứng dụng desktop thông qua cây truy cập (Accessibility Tree) của hệ điều hành.
  - Trả về cấu trúc/ảnh chụp trạng thái dưới dạng JSON chứa các mã định danh/tham chiếu (`ref`) của thành phần tương tác. Agent thực hiện hành động qua `ref`, loại bỏ hoàn toàn việc khớp điểm ảnh (pixel matching) bằng hình ảnh và duy trì dữ liệu nhạy cảm cục bộ.
- **Skill Recorder - Microsoft**:
  - Ứng dụng ghi lại màn hình và thao tác thực tế (click chuột, chuyển cửa sổ, nhập bàn phím, lệnh terminal, lời thoại).
  - Sử dụng GitHub Copilot CLI để phân tích ý định (intent) và tái cấu trúc hành động thành danh sách các bước có mục đích.
  - Đóng gói thành tệp kỹ năng chuẩn `SKILL.md` hoặc quy trình tự động hóa (Automation) tương thích với Microsoft Copilot Studio, Microsoft Copilot Cowork và Scout.

### 2. Ứng dụng chuyên biệt theo lĩnh vực
- **Bán hàng - Harvey (Bài 47)**: [[AI Agent]] [[Radar — Xu hướng đầu tư, kinh doanh và triển khai AI trong doanh nghiệp|kinh doanh]] tự hoạt động, thực hiện tìm kiếm khách hàng tiềm năng, soạn thảo email cá nhân hóa và quản lý phản hồi nhằm đặt lịch hẹn. Chạy trực tiếp thông qua tài khoản Claude Pro/Max hoặc ChatGPT Codex sẵn có mà không phát sinh chi phí API.
- **Nghiên cứu khoa học - PaperOrchestra (Bài 11)**: Khung multi-agent do [[Radar — Nền tảng Huấn luyện AI & Tự động hoá Viết Báo cáo Khoa học|Google Cloud AI Research]] giới thiệu, giúp tổng hợp ý tưởng và nhật ký thực nghiệm thành bài báo khoa học chuẩn LaTeX đầy đủ biểu đồ và tổng quan tài liệu.
- **Nhà thông minh - HA-MCP (Bài 54)**: Hệ sinh thái kết nối các trợ lý AI thông qua giao thức MCP để điều khiển thiết bị, truy vấn trạng thái và quản lý kịch bản tự động hóa trong Home Assistant.

## Nguồn (6)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)