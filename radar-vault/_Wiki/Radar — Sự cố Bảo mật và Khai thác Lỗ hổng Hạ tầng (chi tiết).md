---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-29
status: draft
source_count: 3
---

# Sự cố Bảo mật và Khai thác Lỗ hổng Hạ tầng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sự cố Bảo mật và Khai thác Lỗ hổng Hạ tầng]] · 3 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Hạ tầng công nghệ thông tin đối mặt với nhiều sự cố an ninh nghiêm trọng. Ngày 26/12/2026, công ty Lava phát hiện hacker lợi dụng lỗ hổng Zero-day chiếm quyền kiểm soát hạ tầng Ansible Galaxy—kho chứa các bộ sưu tập tự động hóa chính thức của Red Hat. Red Hat đã xác nhận sự cố và buộc phải đưa Ansible Galaxy sang trạng thái offline để ngăn chặn việc người dùng tải về các bản cập nhật chứa mã độc. Trong khi đó, tại hội nghị 40C3, các chuyên gia bảo mật trình diễn chuỗi khai thác toàn diện trạm Starlink User Terminal: từ phân tích firmware, lợi dụng lỗ hổng RCE trên bộ cấp phát bộ nhớ `mallocng` của thư viện `musl`, đến leo thang đặc quyền Kernel để thoát khỏi sandbox qua kết nối mạng LAN. Cuối cùng, thông tin mã nguồn của hệ điều hành cổ điển Windows 3.1 rò rỉ ra ngoài cũng tạo nên mối quan tâm lớn về lưu trữ lịch sử phần mềm và an ninh hệ thống cũ.

## Nguồn (3)
- [[2026-12-29_radar_A_SpaceX_Odyssey_Hacking_the_S|A SpaceX Odyssey: Hacking the Starlink User Terminal]] · [link](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) · 📅 Mon, 28 Dec 2026 13:07:00 +0000
- [[2026-12-28_radar_Windows_31_source_code_leaked|Windows 3.1 source code leaked]] · [link](https://www.osnews.com/story/147188/windows-3-1-source-code-leaked/) · 📅 Sun, 27 Dec 2026 16:58:30 +0000
- [[2026-12-29_radar_Major_breach_of_Ansibles_offic|Major breach of Ansible's official registry]] · [link](https://lava.security/blog/ansible-galaxy-compromise) · 📅 Mon, 28 Dec 2026 17:00:54 +0000
