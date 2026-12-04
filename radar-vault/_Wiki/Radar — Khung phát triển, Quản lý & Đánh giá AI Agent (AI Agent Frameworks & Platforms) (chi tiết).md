---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-03
---

# Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)]] · 8 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **[[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|Agno]]**: Khung phát triển và runtime cho các nền tảng agent. Cho phép doanh nghiệp sở hữu toàn bộ stack công nghệ agent, kiểm soát dữ liệu, bộ nhớ và bảo mật (RBAC dựa trên JWT), hỗ trợ triển khai nhanh qua Docker, AWS, GCP, v.v.
- **iFixAi**: Công cụ kiểm thử độc lập dành cho [[AI Agent]]. Khác với các công cụ đánh giá kỹ thuật thông thường (đo lường độ trễ, hiệu quả token), iFixAi tập trung vào việc xác định xem agent có hoàn thành đúng công việc theo KPI kinh doanh hay không thông qua 32 bài kiểm tra thuộc 5 trụ cột cốt lõi, xếp hạng theo thang điểm từ A đến F.
- **Pydantic AI**: SDK AI dành cho Python với vòng lặp agent được định kiểu nghiêm ngặt (typed). Hỗ trợ thay đổi mô hình linh hoạt, tích hợp nền tảng quan sát Pydantic Logfire (sử dụng OpenTelemetry) và Monty (trình thông dịch Python được đóng gói an toàn để chạy mã do mô hình viết).
- **VoltAgent**: Nền tảng kỹ thuật [[AI Agent]] mã nguồn mở bằng TypeScript, bao gồm khung phát triển cốt lõi (`@voltagent/core`), công cụ workflow, hệ thống giám sát đa agent (Supervisors & Sub-Agents) và bảng điều khiển VoltOps Console để quan sát, tự động hóa và triển khai.
- **Cognee**: Nền tảng bộ nhớ AI mã nguồn mở và miễn phí cho các agent. Hoạt động cục bộ bằng cách chuyển đổi tài liệu, mã nguồn và hội thoại thành một đồ thị tri thức (knowledge graph) tự lưu trữ, sử dụng các [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]] chạy trên CPU mà không cần khóa API.
Các dự án này cung cấp bộ công cụ toàn diện cho việc xây dựng [[AI Agent]]. **[[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|nao]]** tập trung vào phân tích dữ liệu với khả năng tùy biến ngữ cảnh cao. **[[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|Cindy]]** và **Dyad** hướng tới trải nghiệm "out-of-the-box", cho phép chạy cục bộ trên máy tính cá nhân để thực hiện các tác vụ thực tế. **Agno** cung cấp một nền tảng quản lý toàn diện từ SDK đến runtime và giao diện điều khiển, cho phép người dùng làm chủ hoàn toàn hạ tầng AI của mình.

## Nguồn (8)
- [[2026-10-05_radar_agno-agiagno|agno-agi/agno]] · [link](https://github.com/agno-agi/agno)
- [[2026-10-02_radar_ifixai-aiiFixAi|ifixai-ai/iFixAi]] · [link](https://github.com/ifixai-ai/iFixAi)
- [[2026-10-02_radar_pydanticpydantic-ai|pydantic/pydantic-ai]] · [link](https://github.com/pydantic/pydantic-ai)
- [[2026-10-01_radar_VoltAgentvoltagent|VoltAgent/voltagent]] · [link](https://github.com/VoltAgent/voltagent)
- [[2026-09-30_radar_topoteretescognee|topoteretes/cognee]] · [link](https://github.com/topoteretes/cognee)
- [[2026-10-13_radar_getnaonao|getnao/nao]] · [link](https://github.com/getnao/nao)
- [[2026-10-11_radar_makecindycindy|makecindy/cindy]] · [link](https://github.com/makecindy/cindy)
- [[2026-10-10_radar_dyad-shdyad|dyad-sh/dyad]] · [link](https://github.com/dyad-sh/dyad)