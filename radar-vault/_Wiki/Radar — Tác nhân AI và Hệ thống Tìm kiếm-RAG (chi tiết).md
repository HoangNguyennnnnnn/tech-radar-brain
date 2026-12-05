---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-07-21'
---

# Tác nhân AI và Hệ thống Tìm kiếm/RAG — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tác nhân AI và Hệ thống Tìm kiếm-RAG]] · 4 nguồn · 🗓 2026-07-19

## Tổng hợp đầy đủ

- **Chạy [[Radar — Tác nhân AI và Hệ thống Tìm kiếm-RAG|Claude Code]] an toàn**: [[Radar — Hệ sinh thái AI Agent & Khung điều phối cho Lập trình|Claude Code]] (đặc biệt khi bật flag `--dangerously-skip-permissions`) mang lại rủi ro bảo mật lớn nếu chạy trực tiếp trên máy chính. Hướng dẫn chi tiết cách biến một máy Mac phụ thành máy luôn bật để Claude Code kiểm soát hoàn toàn (cho phép sử dụng máy tính), kết nối qua SSH từ máy chính hoặc qua ứng dụng Claude trên điện thoại.
- **SearchOS quản lý tiến trình tìm kiếm**: Khắc phục tình trạng các tác nhân tìm kiếm đơn lẻ hoặc đa tác nhân bị rơi vào vòng lặp vô tận khi tìm kiếm thất bại. SearchOS chuyển trạng thái tìm kiếm ngầm định thành trạng thái chia sẻ rõ ràng (SOCM) gồm: Frontier Task, Evidence Graph, Coverage Map, và Failure Memory. Hệ thống áp dụng cơ chế lập lịch song song đường ống để tối ưu hóa hiệu suất và thông lượng.
- **SmartRAG trên thiết bị di động**: Giải quyết mâu thuẫn giữa chi phí tính toán của LLM lớn và tài nguyên hạn chế của thiết bị cạnh. SmartRAG sử dụng [[Radar — Tác nhân AI và Hệ thống Tìm kiếm-RAG|EvoNER]] (bộ nhận diện thực thể có tên có thể học liên tục) để mở rộng nhãn mà không cần huấn luyện lại LLM xương sống, lưu trữ tri thức trong đồ thị MRGraph 3 lớp. LLM chỉ được gọi cho các tác vụ giá trị cao như lập kế hoạch và tổng hợp câu trả lời, giúp mô hình 1.7B lượng tử hóa đạt hiệu suất suy luận đa bước cạnh tranh với các mô hình lớn gấp 18 lần.
- **Đo lường hiệu quả sử dụng công cụ**: Thay vì đo lường gián tiếp qua độ chính xác, nghiên cứu đề xuất đo lường trực tiếp tỷ lệ cuộc gọi công cụ hữu ích trong quỹ đạo của tác nhân. Tiện ích công cụ biên (marginal tool utility) được xác định cho từng cuộc gọi bằng phương pháp LLM-as-a-Judge để loại bỏ các công cụ không cần thiết, hướng tới xây dựng các bộ công cụ tinh gọn.

---

## Nguồn (4)
- [[2026-07-18_radar_Setting_up_your_spare_Mac_for_|Setting up your spare Mac for Claude Code to control, a step-by-step guide]] · [link](https://ykdojo.github.io/claude-controls-mac/) · 📅 Sat, 18 Jul 2026 16:12:08 +0000
- [[2026-07-18_radar_SearchOS-V1_Towards_Robust_Ope|SearchOS-V1: Towards Robust Open-Domain Information-Seeking Agent Collaboration]] · [link](https://arxiv.org/abs/2607.15257) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_SmartRAG_Native_Graph-Based_RA|SmartRAG: Native Graph-Based RAG for Mobile Device]] · [link](https://arxiv.org/abs/2607.14661) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Eta_Given_Delta_Defining_LLM_T|Eta Given Delta: Defining LLM Tool Efficiency With Marginal Tool Utility]] · [link](https://arxiv.org/abs/2607.14108) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 18 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — AI Agent tự trị tấn công hạ tầng của Hugging Face]]
- [[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents)]]