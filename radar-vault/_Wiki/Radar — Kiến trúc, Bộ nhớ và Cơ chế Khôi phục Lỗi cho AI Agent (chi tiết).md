---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-04
---

# Kiến trúc, Bộ nhớ và Cơ chế Khôi phục Lỗi cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiến trúc, Bộ nhớ và Cơ chế Khôi phục Lỗi cho AI Agent]] · 7 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Nhiều giải pháp kỹ thuật mới được phát triển nhằm tối ưu hóa bộ nhớ, khả năng lập kế hoạch và sửa lỗi cho [[AI Agent]]:

- **Bảo mật & Giới hạn công cụ**: TagOut giải quyết việc hạn chế công cụ bằng cách xóa định nghĩa công cụ bị cấm ở runtime và thêm thông báo chuyển hướng ngắn gọn, loại bỏ tình trạng gọi nhầm công cụ hoặc hứa thực hiện hành động không thể làm.
- **Quản lý rủi ro & Kế hoạch**: TURF (Trajectory Uncertainty via Risk Fusion) đo lường độ không chắc chắn của agent qua việc tổng hợp sai lệch giữa các lần chạy lại (rollout). SHARK chia sẻ backbone của mô hình thực thi để tạo ra lộ trình công cụ (roadmap) trước khi chạy, giúp tăng hiệu suất lên tới 6,64 điểm phần trăm trên các benchmark công cụ.
- **Tự học & Khôi phục lỗi**: PandaProbe là nền tảng mở giúp agent xem lại bằng chứng thất bại, tự đề xuất sửa đổi quy tắc vận hành và xác thực qua các phiên chạy tiếp theo mà không cần fine-tune lại trọng số. EDGAR tạo đồ thị phụ thuộc thực thi để giúp agent chọn bước khôi phục thích hợp (tiếp tục có hướng dẫn, rollback, hoặc khởi động lại).
- **Bộ nhớ dài hạn & Đánh giá tin cậy**: LongMemOS được viết bằng Rust, lưu trữ bộ nhớ append-only được mã hóa với cold start chỉ 167ms và tiêu tốn ~75MB RAM mà không tốn chi phí gọi LLM khi ghi. Causal Claim-to-Trust Graph giúp hệ thống giám sát phân biệt lỗi do thiếu bối cảnh, công cụ hỏng hay năng lực agent yếu để điều chỉnh mức độ ủy quyền chính xác.

---

## Nguồn (7)
- [[2026-12-04_radar_TagOut_Safely_Restricting_Agen|TagOut: Safely Restricting Agent Tools Without Over-Refusal or False Promises]] · [link](https://arxiv.org/abs/2612.04470) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_TURF_Outcome-Grounded_Uncertai|TURF: Outcome-Grounded Uncertainty Quantification for Tool-Interacting LLM Agents]] · [link](https://arxiv.org/abs/2612.04571) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_SHARK_A_Sequential_Head_for_Ag|SHARK: A Sequential Head for Agentic Roadmaps over Evolving ToolKits]] · [link](https://arxiv.org/abs/2612.05225) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_PandaProbe_Agents_That_Learn_f|PandaProbe: Agents That Learn from Mistakes by Revising Their Own Rules]] · [link](https://arxiv.org/abs/2612.05227) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_LongMemOS_Zero-LLM-Write_Deter|LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents]] · [link](https://arxiv.org/abs/2612.04831) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_EDGAR_Experience-_and_Graph-Gu|EDGAR: Experience- and Graph-Guided Recovery for Agentic Reasoning]] · [link](https://arxiv.org/abs/2612.05065) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Causal_Claim-to-Trust_Graph_Ca|Causal Claim-to-Trust Graph: Calibrating Long-Horizon Trust from Claim-Level Failure Provenance]] · [link](https://arxiv.org/abs/2612.04824) · 📅 Fri, 04 Dec 2026 00:00:00 -0500