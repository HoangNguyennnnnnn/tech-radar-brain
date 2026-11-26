---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-11-25
---

# Khung phát triển Agent tự động hoá nghiên cứu và quy trình công việc — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển Agent tự động hoá nghiên cứu và quy trình công việc]] · 5 nguồn · 🗓 2026-11-25

## Tổng hợp đầy đủ

Các khung phát triển đang thúc đẩy việc tự động hóa các quy trình công việc phức tạp thông qua [[AI Agent]]:
- **Tự động hóa nghiên cứu**: `PaperOrchestra` của Google Cloud AI Research phối hợp các agent chuyên biệt (dàn ý, tổng hợp tài liệu tham khảo, viết nội dung, vẽ biểu đồ) để chuyển đổi ghi chú thử nghiệm thô thành bản thảo bài báo khoa học dạng LaTeX sẵn sàng nộp cho các hội nghị.
- **Agent lập trình tối giản**: `mini-swe-agent` cô đọng cấu trúc agent xuống còn khoảng 100 dòng mã Python, bỏ qua các cấu hình phức tạp nhưng vẫn đạt điểm số trên 74% trên bảng xếp hạng SWE-bench verified và vượt trội hơn trong một số bài kiểm tra điểm [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]].
- **Tự động hóa [[Radar — Xu hướng đầu tư, kinh doanh và triển khai AI trong doanh nghiệp|kinh doanh]] & Quy trình phần mềm**: `PR-Agent` là [[Radar — Công cụ mã nguồn mở, Lập trình và Ứng dụng năng suất|công cụ mã nguồn mở]] giúp tự động rà soát, nhận xét Pull Request trên GitHub/GitLab; `Harvey` hoạt động như một đại lý bán hàng tự động, tự tìm kiếm khách hàng tiềm năng, soạn nội dung email cá nhân hóa và quản lý phản hồi dựa trên gói đăng ký Claude/Codex có sẵn. `AgentScope 2.0` hỗ trợ xử lý quy trình thao tác chuẩn (SOP) và đàm thoại giọng nói qua WebRTC.

---

## Nguồn (5)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-21_radar_agentscope-aiagentscope|agentscope-ai/agentscope]] · [link](https://github.com/agentscope-ai/agentscope)
- [[2026-11-21_radar_SWE-agentmini-swe-agent|SWE-agent/mini-swe-agent]] · [link](https://github.com/SWE-agent/mini-swe-agent)
- [[2026-11-02_radar_The-PR-Agentpr-agent|The-PR-Agent/pr-agent]] · [link](https://github.com/The-PR-Agent/pr-agent)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)