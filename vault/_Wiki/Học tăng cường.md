---
type: concept
aliases:
- Reinforcement Learning
- RL
summary: Học tăng cường (Reinforcement learning - RL), còn được gọi là lập trình động
  xấp xỉ, là một trong ba mô hình học máy cơ bản.
tags:
- type/concept
- auto-concept
sources:
- 2026-10-04_Reinforcement_learning_-_Wikipedia
updated: '2026-10-04'
status: draft
source_count: 1
---

# Học tăng cường

Học tăng cường (Reinforcement learning - RL), còn được gọi là lập trình động xấp xỉ, là một trong ba mô hình [[Machine Learning|học máy]] cơ bản. Lĩnh vực này tập trung vào cách một tác nhân thông minh (intelligent agent) thực hiện các hành động trong một môi trường năng động để tối đa hóa tín hiệu phần thưởng.

## Đặc điểm cốt lõi
*   **Tương tác:** Tác nhân học thông qua việc tương tác với môi trường, nhận trạng thái và phần thưởng, sau đó đưa ra quyết định.
*   **Đánh đổi Exploration–Exploitation:** Tác nhân phải cân bằng giữa việc thử các hành động mới để tìm hiểu môi trường (exploration) và sử dụng kiến thức hiện có để chọn hành động tốt nhất (exploitation).
*   **Mô hình hóa:** Vấn đề thường được mô hình hóa dưới dạng quá trình quyết định Markov (Markov decision process). Mục tiêu là học một chính sách (policy) giúp tối đa hóa phần thưởng tích lũy kỳ vọng.
*   **Sức mạnh:** RL sử dụng các mẫu để tối ưu hóa hiệu suất và sử dụng hàm xấp xỉ để xử lý các môi trường lớn.

## Ứng dụng
Học tăng cường phù hợp với các bài toán cần cân nhắc giữa phần thưởng ngắn hạn và dài hạn. Các ứng dụng thành công bao gồm:
*   Điều khiển robot và hệ thống lái xe tự động.
*   Lưu trữ năng lượng và máy phát điện quang điện.
*   Các trò chơi như Backgammon, Checkers và Go (AlphaGo).

## Hạn chế
*   **Thiếu khả năng mở rộng:** Thiếu các [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] có khả năng mở rộng tốt với số lượng trạng thái lớn hoặc không gian trạng thái vô hạn.
*   **Khám phá:** Việc chọn hành động ngẫu nhiên mà không có cơ chế thông minh thường dẫn đến hiệu suất kém.
*   **Quan sát:** Nếu tác nhân chỉ có quyền truy cập vào một tập hợp con các trạng thái hoặc dữ liệu bị nhiễu (quan sát một phần), bài toán trở nên phức tạp hơn so với trường hợp quan sát đầy đủ.

## Liên quan
- [[Expert Systems]]