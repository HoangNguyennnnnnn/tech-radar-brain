---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-23
---

# Công cụ chuyển đổi bộ đánh giá sang Amazon Bedrock AgentCore — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ chuyển đổi bộ đánh giá sang Amazon Bedrock AgentCore]] · 1 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

AWS đã chính thức ra mắt kỹ năng `migrating-evaluators-to-agentcore` thuộc bộ [[Radar — Công cụ chuyển đổi bộ đánh giá sang Amazon Bedrock AgentCore|Agent Toolkit]] cho [[Radar — Công cụ chuyển đổi bộ đánh giá sang Amazon Bedrock AgentCore|Amazon Bedrock]]. Công cụ này được thiết kế để hỗ trợ các đội ngũ phát triển dễ dàng chuyển đổi các bộ [[Radar — Khóa Học Đánh Giá Hệ Thống AI Do Google và Kaggle Tổ Chức|đánh giá AI]] tùy chỉnh (custom AI evaluators) sang hệ thống Amazon Bedrock [[Radar — Công cụ chuyển đổi bộ đánh giá sang Amazon Bedrock AgentCore|AgentCore Evaluations]].

Kỹ năng mới tự động ánh xạ các bộ đánh giá hiện có sang các đường dẫn triển khai tích hợp sẵn: dạng LLM-as-a-Judge hoặc dạng thuật toán trên AWS Lambda, đồng thời tự động chuyển đổi các test case thành các OpenTelemetry spans để theo dõi. Theo dữ liệu công bố từ AWS, công cụ giúp cắt giảm 3 lần chi phí di chuyển hệ thống, đồng thời tăng mạnh hiệu suất hoạt động của các đại lý lập trình trong quá trình di chuyển mã nguồn.

---

## Nguồn (1)
- [[2026-12-23_radar_AWS_releases_migrating-evaluat|AWS releases migrating-evaluators-to-agentcore skill for Amazon Bedrock]] · [link](https://digestai.news/story/aws-launches-dataset-generation-in-amazon-bedrock-agentcore-evaluation?utm_source=rss) · 📅 Mon, 21 Dec 2026 21:20:55 GMT