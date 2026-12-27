---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-27
status: draft
source_count: 2
---

# Thuật toán điều hướng tự hành và lập kế hoạch di chuyển cho Robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thuật toán điều hướng tự hành và lập kế hoạch di chuyển cho Robot]] · 2 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Hệ thống DANCER giải quyết thách thức điều hướng tốc độ cao cho quadrotor trong môi trường chướng ngại vật dày đặc mà chỉ sử dụng cảm biến trên thân. Bằng cách tích hợp bộ ước lượng ngữ cảnh lịch sử độ sâu và vận tốc, cùng với hàm mất mát tầm nhìn (look-ahead loss) và bộ điều tiết động lực học dựa trên tính phẳng (flatness-based regularizer), DANCER cho phép drone thực hiện chuyển động né tránh sớm và đạt vận tốc tới 9.4 m/s trong thực tế.

Trong khi đó, NavCompose tập trung vào không gian biểu diễn cho bài toán điều hướng bằng mục tiêu hình ảnh. Thay vì chỉ phụ thuộc vào giám sát hành động, NavCompose tiên phong học các chuyển giao thị giác tương đối có tính đóng (composable) và liên tục giữa các khung hình. Khi đóng băng phần backbone và chỉ huấn luyện một đầu dự đoán waypoint siêu nhẹ, NavCompose đạt độ chính xác hàng đầu nhưng đòi hỏi ít dữ liệu gán nhãn hơn và tối ưu thời gian suy luận.

---

## Nguồn (2)
- [[2026-12-23_radar_DANCER_Learning_Agile_Visual_F|DANCER: Learning Agile Visual Flight through Clutter]] · [link](https://arxiv.org/abs/2612.32090) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Learning_Composable_Transition|Learning Composable Transition Representations for Visual Navigation]] · [link](https://arxiv.org/abs/2612.32110) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
