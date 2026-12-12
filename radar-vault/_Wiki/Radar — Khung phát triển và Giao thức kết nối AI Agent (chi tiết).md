---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-11-01'
---

# Khung phát triển và Giao thức kết nối AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển và Giao thức kết nối AI Agent]] · 5 nguồn · 🗓 2026-08-25

## Tổng hợp đầy đủ

- **[[Radar — Tăng trưởng và Dự báo Thị trường Bán dẫn AI|AWS]] [[Radar — Khung phát triển và Giao thức kết nối AI Agent|AgentCore]] CLI**: Công cụ dòng lệnh mới của Amazon giúp các nhà phát triển dễ dàng khởi tạo, chạy thử nghiệm dưới local và triển khai các [[AI Agent]] lên hạ tầng bảo mật quy mô lớn của [[Radar — Nền tảng Amazon Bedrock Claude Managed Agents|Amazon Bedrock]] [[Radar — Khung phát triển và Giao thức kết nối AI Agent|AgentCore]], hỗ trợ mọi framework và mô hình.
- **Model Context Protocol (MCP)**: Giao thức kết nối LLM với các nguồn dữ liệu và công cụ đang được chuẩn hóa. Kho lưu trữ `modelcontextprotocol/servers` chứa các triển khai tham chiếu chính thức sử dụng các SDK ngôn ngữ khác nhau (C#, Go, Python, Rust, TypeScript...) để hướng dẫn nhà phát triển xây dựng các kết nối an toàn.
- **RuVector**: Là một lớp lưu trữ bộ nhớ (memory substrate) viết bằng Rust dành riêng cho AI Agent cần ghi nhớ thông tin qua nhiều phiên làm việc. RuVector kết hợp local semantic embeddings (sử dụng mô hình all-MiniLM-L6-v2 tải về máy), truy xuất vector, mối quan hệ đồ thị (GNN) và học máy từ phản hồi thực tế mà không cần kết nối API bên ngoài hay cài đặt máy chủ cơ sở dữ liệu phức tạp.
- **OpenSRE (v0.1 Public Alpha)**: Khung làm việc nguồn mở đầu tiên dành cho các AI SRE (Site Reliability Engineering) Agent. Dự án hướng tới việc giải quyết các sự cố vận hành hệ thống thực tế (vốn phức tạp, ồn ào và khó mô phỏng hơn các tác vụ viết code thông thường) bằng cách kết nối hơn 60 công cụ giám sát hệ thống hiện có và tạo môi trường huấn luyện học sâu tăng cường (reinforcement learning).
- **Open Deep Research**: Dự án nguồn mở của LangChain sử dụng LangGraph để xây dựng một agent nghiên cứu chuyên sâu. Dự án đã đạt vị trí thứ 6 trên bảng xếp hạng Deep Research Bench với điểm số 0.4344 (cập nhật tích hợp GPT-5 vào tháng 8/2025).

---

## Nguồn (5)
- [[2026-08-25_radar_awsagentcore-cli|aws/agentcore-cli]] · [link](https://github.com/aws/agentcore-cli)
- [[2026-08-25_radar_ruvnetRuVector|ruvnet/RuVector]] · [link](https://github.com/ruvnet/RuVector)
- [[2026-08-25_radar_langchain-aiopen_deep_research|langchain-ai/open_deep_research]] · [link](https://github.com/langchain-ai/open_deep_research)
- [[2026-08-25_radar_Tracer-Cloudopensre|Tracer-Cloud/opensre]] · [link](https://github.com/Tracer-Cloud/opensre)
- [[2026-08-23_radar_modelcontextprotocolservers|modelcontextprotocol/servers]] · [link](https://github.com/modelcontextprotocol/servers)

## Liên quan
- [[Radar — Nền tảng và Công cụ Phát triển AI Agent]]