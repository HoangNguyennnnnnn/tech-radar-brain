---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-26'
---

# Khung phát triển và Điều phối AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển và Điều phối AI Agent]] · 5 nguồn · 🗓 2026-09-24

## Tổng hợp đầy đủ

- **[[Radar — Khung phát triển và Điều phối AI Agent|Google AX]]**: Là một runtime điều phối agentic có thông lượng cao, hoạt động tương tự như Kubernetes nhưng dành riêng cho các tác vụ của [[AI Agent]]. AX giải quyết các vấn đề về tích lũy trạng thái, cô lập mạng và kiểm soát chi phí của agent bằng cách cung cấp các sandbox an toàn và khả năng mở rộng quy mô lên tới hàng tỷ tác vụ trên mỗi cụm máy chủ.
- **Flue Framework**: Khác với các SDK thông thường, Flue cho phép nhà phát triển xây dựng các agent tự trị bằng TypeScript thông qua các harness lập trình được. Agent có thể tự động tái hiện lỗi, chẩn đoán nguyên nhân gốc rễ và tự sửa lỗi trong các môi trường container cục bộ hoặc từ xa.
- **Agent Lightning (Microsoft)**: Khung huấn luyện RL gọn nhẹ chỉ với khoảng 3.500 dòng code. Nó cho phép agent tương tác trực tiếp với mô hình thông qua proxy mà không cần thay đổi công cụ hay ngữ cảnh. Thử nghiệm thực tế với mô hình Qwen3.5-9B trên SWE-bench Verified giúp cải thiện tỷ lệ giải quyết lỗi từ 41.8% lên 56.4% chỉ với 6.000 mẫu huấn luyện.
- **Strands Agents**: SDK mã nguồn mở chạy trực tiếp trong tiến trình của nhà phát triển (không cần control plane lưu trữ). Nó tích hợp sẵn các tính năng quản lý vòng đời agent (giới hạn lượt, ngân sách token, hủy bỏ), bộ nhớ, đa agent và truy vết (tracing).
- **iii**: Nền tảng giúp kết nối, phát hiện và phản hồi thời gian thực với mọi dịch vụ trong hệ thống. Các tiến trình (TypeScript, Python, Rust) đăng ký dưới dạng "worker" trong danh mục trực tuyến, cho phép [[AI Agent]] dễ dàng khám phá chức năng, gọi lệnh và theo dõi vết thực thi.

---

## Nguồn (5)
- [[2026-09-24_radar_googleax|google/ax]] · [link](https://github.com/google/ax)
- [[2026-09-21_radar_withastroflue|withastro/flue]] · [link](https://github.com/withastro/flue)
- [[2026-09-20_radar_iii-hqiii|iii-hq/iii]] · [link](https://github.com/iii-hq/iii)
- [[2026-09-20_radar_microsoftagent-lightning|microsoft/agent-lightning]] · [link](https://github.com/microsoft/agent-lightning)
- [[2026-09-19_radar_strands-agentsharness-sdk|strands-agents/harness-sdk]] · [link](https://github.com/strands-agents/harness-sdk)

## Liên quan
- [[Radar — Môi trường thực thi, Sandbox & Điều phối Agent]]