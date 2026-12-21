---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Điều khiển chuyển động và thao tác toàn thân cho robot dạng người — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Điều khiển chuyển động và thao tác toàn thân cho robot dạng người]] · 3 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Điều khiển robot dạng người (humanoid) đòi hỏi sự phối hợp nhịp nhàng giữa di chuyển và thao tác chính xác với môi trường xung quanh. Framework ExtendBFM giải quyết thách thức này bằng cách mở rộng mô hình nền tảng hành vi (BFM) với mục tiêu học chung: vừa thỏa mãn các ràng buộc động học toàn thân vừa dự báo sự tiến hóa của môi trường phản hồi lại hành động của robot, đi kèm giao diện điều khiển gắn nhãn tiếp xúc (contact labels). Ở mảng học từ dữ liệu con người, [[Radar — Điều khiển chuyển động và thao tác toàn thân cho robot dạng người|EgoTrack]] đề xuất quy trình hai giai đoạn tận dụng video góc nhìn người thứ nhất (egocentric human demonstrations). Sau khi tiền huấn luyện trên 308.000 tập dữ liệu rendered từ video công khai, EgoTrack áp dụng điều khiển học lặp (iterative learning control) để tinh chỉnh lệnh điều khiển; kết quả đạt tỷ lệ thành công quy trình 63,2% trên robot Unitree G1 (gấp đôi so với phương pháp chỉ dùng điều khiển từ xa teleoperation). Đối với bài toán thao tác 3D trong không gian sống, HOI2ROI giải quyết hiện tượng trượt vị trí và va chạm nội thất khi kết nối mô hình tạo HOI với bộ theo dõi SONIC. Nhờ kỹ thuật bẻ hướng ẩn trực tuyến (online latent steering) và tăng cường dữ liệu nhận biết lỗi (flaw-aware augmentation), HOI2ROI cho phép robot tái hiện chính xác các thao tác di chuyển vật thể trên benchmark 346 tác vụ HOI2ROI-Bench.

---

## Nguồn (3)
- [[2026-12-18_radar_HOI2ROI_Toward_Reliable_Indoor|HOI2ROI: Toward Reliable Indoor Humanoid Loco-Manipulation from Generated Human-Object Interaction]] · [link](https://arxiv.org/abs/2612.26246) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Extending_Behavior_Foundation_|Extending Behavior Foundation Models for Interaction-Aware Humanoid Control]] · [link](https://arxiv.org/abs/2612.26057) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_EgoTrack_Learning_Humanoid_Loc|EgoTrack: Learning Humanoid Loco-Manipulation from Human Egocentric Demonstrations]] · [link](https://arxiv.org/abs/2612.25410) · 📅 Thu, 17 Dec 2026 00:00:00 -0500