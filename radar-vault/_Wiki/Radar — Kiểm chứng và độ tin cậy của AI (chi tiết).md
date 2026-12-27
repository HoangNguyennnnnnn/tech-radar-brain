---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-27
status: draft
source_count: 4
---

# Kiểm chứng và độ tin cậy của AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiểm chứng và độ tin cậy của AI]] · 4 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Các nghiên cứu mới tập trung đo lường và nâng cao độ chính xác của agent AI trong kỹ thuật phần mềm và đánh giá tài liệu:
- **Đánh giá Agent Lập trình Game (Bài 6):** Bộ benchmark 3DGameAgentBench thử nghiệm 25 cấu hình agent qua 65 trò chơi 3D trình duyệt với 529 yêu cầu thay đổi liên tục. Kết quả cho thấy 25/53 bản build vượt qua bài kiểm tra ở lượt cuối lại thất bại ở các bài kiểm tra yêu cầu trước đó, phản ánh nguy cơ agent làm hỏng tính năng cũ khi thêm tính năng mới.
- **Cảnh báo kiểm tra chéo mô hình (Bài 49):** Khuyên lập trình viên và kỹ sư khi dùng các mô hình lớn như Claude Opus 5.6 cần chủ động kiểm tra lại dự án/kỹ năng bằng các nhà cung cấp AI khác để phát hiện lỗi tiềm ẩn.
- **Xác minh Phản biện Khoa học refereekit (Bài 53):** Mô hình AI đưa ra trích dẫn kèm số trang, sau đó script tự động kiểm tra đối chiếu. Thử nghiệm trên 100 bài báo arXiv cho thấy tỷ lệ trích dẫn bịa đặt giảm về gần như bằng 0.
- **Bảo đảm An toàn cho Agent qua RPA (Bài 54):** Residual Proof Admission kết hợp chứng chỉ điều kiện để xác định rủi ro bị bỏ sót khi chứng minh mã nguồn. Thử nghiệm trên SMT-LIB với Z3 đã loại bỏ chính xác các trường hợp mã vi phạm yêu cầu mà bộ kiểm chứng thông thường bỏ qua.

---

## Nguồn (4)
- [[2026-12-26_radar_3DGameAgentBench_Evaluating_Co|3DGameAgentBench: Evaluating Coding Agents under Changing Game Requirements]] · [link](https://arxiv.org/abs/2612.41291) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-27_radar_If_using_Opus_56_check_your_pr|If using Opus 5.6, check your projects and skills with a different provider]] · [link](https://www.reddit.com/r/claude/comments/1ytw0ew/warning_if_you_have_been_using_opus_56_check_your/) · 📅 Sat, 26 Dec 2026 15:33:02 +0000
- [[2026-12-23_radar_Models_Quote_Code_Verifies_Hum|Models Quote, Code Verifies, Humans Judge: Lessons for AI-Assisted Peer Review]] · [link](https://arxiv.org/abs/2612.31590) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Beyond_Verified_Code_Residual_|Beyond Verified Code: Residual Proof Admission for Agentic Engineering]] · [link](https://arxiv.org/abs/2612.33645) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
