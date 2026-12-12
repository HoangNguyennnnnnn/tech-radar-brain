---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-12
---

# Tự động hóa quy trình thí nghiệm và thiết bị khoa học bằng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tự động hóa quy trình thí nghiệm và thiết bị khoa học bằng AI]] · 3 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Việc ứng dụng AI vào tự động hóa các phòng thí nghiệm khoa học đang chuyển từ việc thực thi lệnh cố định sang các hệ thống tự trị thông minh:
- Kính hiển vi EIMS (Embodied Intelligence Microscope): Công bố trên Nature Machine Learning, EIMS không chỉ thu thập dữ liệu thụ động mà tự đóng vòng lặp giữa ý định khoa học, nhận thức vật lý và hành vi thiết bị. Hệ thống tự sửa lỗi và theo dõi động lực phân bào do thuốc kích thích. Mã nguồn đã mở trên GitHub.
- SATO (SOPs through AI To Orders): Hệ thống lập lịch dựa trên LLM giải quyết bài toán chia ca và tối ưu hóa nguồn lực sản xuất batch. Thử nghiệm trên quy trình lên men thể rắn gồm 11 lô hàng và 37 giờ 40 phút lao động, SATO gom cụm công việc hiệu quả để hoàn thành trong 5 ca làm việc (thay vì 6 ca), giảm chi phí điện nhờ tránh các khung giờ giá cao.
- ProtoAsk: Trong các phòng thí nghiệm hóa học có các quy tắc an toàn riêng biệt, ProtoAsk xây dựng đồ thị ngữ cảnh - hành động để đánh giá mức độ rủi ro của các chuyển động do VLA đề xuất. Khi gặp tình huống chưa rõ quy trình, hệ thống sẽ dừng lại xin ý kiến chuyên gia và dùng chính dữ liệu sửa đổi đó để [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] lại VLA.

---

## Nguồn (3)
- [[2026-12-10_radar_SATO_A_Scheduling_Harness_for_|SATO: A Scheduling Harness for Turning SOPs into Single-Worker Work Orders]] · [link](https://arxiv.org/abs/2612.14434) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Researchers_present_Embodied_i|Researchers present Embodied intelligence microscope for agentic automation]] · [link](https://digestai.news/story/researchers-present-embodied-intelligence-microscope-for-agentic-autom?utm_source=rss) · 📅 Wed, 09 Dec 2026 00:00:00 GMT
- [[2026-12-10_radar_Asking_Only_When_Necessary_Sel|Asking Only When Necessary: Selective Human Intervention for Lab-Protocol-Aware VLA Adaptation]] · [link](https://arxiv.org/abs/2612.14004) · 📅 Thu, 10 Dec 2026 00:00:00 -0500