---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-21'
status: draft
source_count: 4
---

# Học kỹ năng thao tác khéo léo và tự thích ứng cho robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học kỹ năng thao tác khéo léo và tự thích ứng cho robot]] · 4 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Học thao tác khéo léo (dexterous manipulation) đòi hỏi sự kết hợp giữa thiết kế phần cứng, cảm biến xúc giác và thuật toán thích ứng. Nghiên cứu asFinger đề xuất quy trình Design-to-Learning (D2L), tạo đồng thời file CAD, mô hình MJCF và lưới in 3D cho ngón tay robot 0-DoF gắn da xúc giác mật độ cao, giúp ghi nhận 590 mẫu lật khối vuông trong 78 phút. Nền tảng DextraVerse chuẩn hóa giao diện giữa RL, học bắt chước (IL) và dữ liệu xúc giác; thử nghiệm chứng minh các biểu diễn lực cô đọng giúp tăng cường hiệu năng gắp nắm khéo léo. Đối với bài toán thích ứng môi trường triển khai, ProBE áp dụng tự dò tìm (task-agnostic probing) và học động lực học ngược để điều chỉnh các lớp mạng VLA mà không cần mẫu trình diễn mới, nâng tỷ lệ thành công từ 54,0% lên 87,7% trong mô phỏng LIBERO và 92,4% trên robot UR10e thực tế. Cuối cùng, SkillGEM khai thác các sai biệt giữa ý định và kết quả quan sát khi thao tác quần áo để trích xuất thành thư viện kỹ năng tái sử dụng, giúp robot mở phẳng 7 loại áo T-shirt mới với tỷ lệ 93,3% (so với 52,4% của mô hình gốc).

---

## Nguồn (4)
- [[2026-12-18_radar_asFinger_Harnessing_Parametric|asFinger: Harnessing Parametric Design for Robot Learning with A Simple Finger]] · [link](https://arxiv.org/abs/2612.26141) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_DextraVerse_A_Unified_Platform|DextraVerse: A Unified Platform for Tactile-Rich Bimanual Dexterous Manipulation]] · [link](https://arxiv.org/abs/2612.25982) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Demonstration-Free_VLA_Adaptat|Demonstration-Free VLA Adaptation by Inferring Actions from Task-Agnostic Probing]] · [link](https://arxiv.org/abs/2612.25949) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_SkillGEM_Agentic_Skill_Discove|SkillGEM: Agentic Skill Discovery through Action-Effect Mining - A Case Study on Real-World Robot Garment Manipulation]] · [link](https://arxiv.org/abs/2612.25417) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phân rã tác vụ thao tác hai tay theo độ kết nối thời gian]]
- [[Radar — Thao tác khéo léo với sự hỗ trợ từ tiếp xúc môi trường]]