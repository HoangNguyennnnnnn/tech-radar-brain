---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Tương tác người - robot và giám sát thực thi mã điều khiển — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tương tác người - robot và giám sát thực thi mã điều khiển]] · 4 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Sự hợp tác an toàn giữa con người và robot phụ thuộc vào khả năng dự đoán lẫn nhau và cơ chế giám sát thực thi. Framework [[Radar — Tương tác người - robot và giám sát thực thi mã điều khiển|EventGate]] kết hợp InteractFormer để định vị thời điểm chuyển giao trạng thái tác vụ qua tương tác bàn tay - vật thể, hạn chế suy luận thừa và tăng tính chủ động hỗ trợ của robot. Thí nghiệm tâm lý trên 32 người cho thấy khi robot di chuyển kém dự đoán (LP motion), người vận hành có xu hướng can thiệp sớm và thường xuyên hơn để sửa chính bản chất chuyển động của robot chứ không phải lỗi vị trí mục tiêu. Đối với nhóm đa robot, LLM2RBTP ứng dụng LLM để khởi tạo các cây hành vi được xác minh tĩnh và mô phỏng hợp đồng (contract simulation), đạt tỷ lệ hoàn thành 85% trên thử nghiệm phần cứng thực tế. Ngoài ra, FMSA giải quyết bài toán kiểm lỗi trong lập trình robot (Code as Policies) bằng cách huấn luyện một mô hình giám sát nhanh (Fast Monitor) với phương pháp GRPO phân tầng động, giúp phát hiện sai số thực thi và yêu cầu LLM (Slow Agent) sửa lại mã lệnh kịp thời mà không cần đặt lại (reset) kịch bản.

---

## Nguồn (4)
- [[2026-12-18_radar_EventGate_Hand-Object_Interact|EventGate: Hand-Object Interaction-Weighted Event Gating for Proactive Robotic Assistance]] · [link](https://arxiv.org/abs/2612.26362) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Correct_Me_Not_Effect_of_Robot|Correct Me (Not): Effect of Robot Motion Predictability on Human Corrections]] · [link](https://arxiv.org/abs/2612.26165) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_LLM2RBTP_Verified_Multi-Robot_|LLM$^{2}$RBTP: Verified Multi-Robot Behavior Tree Planning and Runtime Adaptation]] · [link](https://arxiv.org/abs/2612.26157) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Fast_Monitor_Slow_Agent_Learni|Fast Monitor, Slow Agent: Learning Phase-Aware Monitors for Robot Code Policies via Dynamically Stratified GRPO]] · [link](https://arxiv.org/abs/2612.26338) · 📅 Thu, 17 Dec 2026 00:00:00 -0500