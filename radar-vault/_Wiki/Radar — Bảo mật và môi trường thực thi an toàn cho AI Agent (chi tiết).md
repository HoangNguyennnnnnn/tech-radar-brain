---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-09-03
---

# Bảo mật và môi trường thực thi an toàn cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật và môi trường thực thi an toàn cho AI Agent]] · 2 nguồn · 🗓 2026-09-03

## Tổng hợp đầy đủ

- **Mối đe dọa từ các kỹ năng của Agent**: Do các kỹ năng (skills) của AI agent (dùng cho Claude Code, Codex, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI...) thường được thực thi với quyền hạn cao và thiếu sự kiểm duyệt kỹ lưỡng, chúng trở thành mục tiêu dễ bị khai thác. Các rủi ro chính bao gồm tiêm lệnh (prompt injection), đánh cắp thông tin đăng nhập, rò rỉ dữ liệu ra ngoài và rủi ro chuỗi cung ứng.
- **Giải pháp bảo mật từ NVIDIA**:
  - `OpenShell` (9): Là một runtime bảo mật được thiết kế riêng cho AI agent. Công cụ này tạo ra các môi trường thực thi hộp cát (sandbox) được quản lý bởi các chính sách khai báo bằng tệp YAML. Các chính sách này ngăn chặn nghiêm ngặt việc truy cập tệp trái phép, rò rỉ dữ liệu và các hoạt động mạng không được kiểm soát. OpenShell hỗ trợ chạy trên Linux, macOS và Windows (qua WSL 2) sử dụng Docker, Podman hoặc ảo hóa MicroVM.
  - `SkillSpector` (15): Công cụ quét bảo mật tĩnh hỗ trợ nhiều định dạng đầu vào (Git repo, URL, tệp zip, thư mục). SkillSpector có khả năng phát hiện 71 mẫu lỗ hổng bảo mật thuộc 17 danh mục khác nhau. Công cụ này có thể được tích hợp trực tiếp như một công cụ trong phiên làm việc của agent để tự động quét trước khi cài đặt bất kỳ kỹ năng mới nào.

---

## Nguồn (2)
- [[2026-09-03_radar_NVIDIAOpenShell|NVIDIA/OpenShell]] · [link](https://github.com/NVIDIA/OpenShell)
- [[2026-09-03_radar_NVIDIASkillSpector|NVIDIA/SkillSpector]] · [link](https://github.com/NVIDIA/SkillSpector)