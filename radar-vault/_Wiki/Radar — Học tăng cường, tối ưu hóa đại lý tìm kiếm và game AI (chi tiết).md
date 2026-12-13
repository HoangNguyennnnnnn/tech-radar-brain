---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Học tăng cường, tối ưu hóa đại lý tìm kiếm và game AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học tăng cường, tối ưu hóa đại lý tìm kiếm và game AI]] · 4 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Các thuật toán [[Học tăng cường]] (RL) và tối ưu hóa chính sách đang giải quyết bài toán ra quyết định phức tạp trong không gian trạng thái lớn:
- SpireNet chứng minh rằng các chính sách học tăng cường bất đồng bộ (asynchronous RL) dành riêng cho từng nhân vật có thể làm chủ trò chơi thẻ bài chiến thuật Slay the Spire 2 ở cấp độ cao mà không cần dùng đến thuật toán tìm kiếm tại thời điểm chơi. Hệ thống cũng cho thấy tác động của việc can thiệp bên ngoài để hướng agent xây dựng bộ bài Shiv.
- [[Radar — Học tăng cường, tối ưu hóa đại lý tìm kiếm và game AI|ParetoPush]] phát hiện ra rằng độ tin cậy đáp án của các [[Radar — Agent tìm kiếm và deep research — huấn luyện, đánh giá, đa phương thức|agent tìm kiếm]] thường đạt đỉnh ở bước trung gian rồi giảm dần khi tiếp tục gọi công cụ. ParetoPush đưa mục tiêu phân bổ độ tin cậy này vào cập nhật dốc token-level của GRPO, giúp agent vừa nâng cao độ chính xác vừa đạt ranh giới tối ưu Pareto về số lần gọi công cụ.
- FXP* khắc phục tình trạng chơi quá an toàn của Fictitious Cross-Play trong bóng đá robot bằng cách loại bỏ các đối thủ không đem lại tín hiệu huấn luyện hữu ích và tổng hợp tin nhắn nhân quả giữa các đồng đội.
- Bài báo RLVR phân tích toán học lý do các phương pháp refill tĩnh không thể hiện thực hóa một số hàm mục tiêu mong muốn, đồng thời giới thiệu Stopped-Sum cho phép dừng lấy mẫu thích ứng khi cả kết quả thưởng thành công và thất bại đều xuất hiện.

---

## Nguồn (4)
- [[2026-12-10_radar_Which_Way_Does_the_Bias_Go_The|Which Way Does the Bias Go? The Implied Objectives of Reward-Dependent Sampling in RLVR]] · [link](https://arxiv.org/abs/2612.14065) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_ParetoPush_Expanding_the_Accur|ParetoPush: Expanding the Accuracy-Efficiency Frontier of Search Agents Beyond Their Natural Rollouts]] · [link](https://arxiv.org/abs/2612.14034) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Balanced_Population_Evolution_|Balanced Population Evolution for Coordinated Teamplay in Multi-Agent Robot Soccer]] · [link](https://arxiv.org/abs/2612.14348) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_SpireNet_Search-Free_Reinforce|SpireNet: Search-Free Reinforcement Learning across Six Characters in Slay the Spire 2]] · [link](https://arxiv.org/abs/2612.14299) · 📅 Thu, 10 Dec 2026 00:00:00 -0500