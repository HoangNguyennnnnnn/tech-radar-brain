---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Giao thức git-signoff xác thực trách nhiệm người lập trình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức git-signoff xác thực trách nhiệm người lập trình]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Trong bối cảnh AI Agent tạo ngày càng nhiều mã nguồn, hoạt động phê duyệt (review) của con người dễ biến thành việc bấm duyệt qua loa (rubber-stamping). Bài báo ra mắt giao thức `git-signoff` nhằm bắt buộc con người phải hiểu mã nguồn trước khi gộp (merge). 

Trước khi thực hiện commit, agent AI sẽ đóng vai người phỏng vấn để hỏi lập trình viên theo 4 khía cạnh kỹ thuật. Nếu lập trình viên trả lời đạt yêu cầu, agent sẽ khởi tạo một [[Radar — Giao thức git-signoff xác thực trách nhiệm người lập trình|Git Signoff Attestation]] ([[Radar — Giao thức git-signoff xác thực trách nhiệm người lập trình|GSA]]) lưu vào `refs/notes/signoff`. [[Radar — Giao thức git-signoff xác thực trách nhiệm người lập trình|GSA]] mã hóa toàn bộ dữ liệu gồm: commit được duyệt, mã định danh người duyệt, mô tả rủi ro đã chấp nhận và nhật ký buổi phỏng vấn. Cơ chế này buộc con người duy trì trách nhiệm giải trình và nắm rõ bản chất mã nguồn mà agent tạo ra.

---

## Nguồn (1)
- [[2026-12-10_radar_git-signoff_Bringing_Human_Acc|git-signoff: Bringing Human Accountability Back to Agent-Powered Research]] · [link](https://arxiv.org/abs/2612.13894) · 📅 Thu, 10 Dec 2026 00:00:00 -0500