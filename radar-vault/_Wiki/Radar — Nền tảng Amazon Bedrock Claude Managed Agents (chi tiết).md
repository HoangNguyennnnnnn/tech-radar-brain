---
type: note
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-29'
---

# Nền tảng Amazon Bedrock Claude Managed Agents — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng Amazon Bedrock Claude Managed Agents]] · 2 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

[[Radar — Nền tảng Amazon Bedrock Claude Managed Agents|AWS]] giới thiệu dịch vụ thử nghiệm [[Radar — Nền tảng Amazon Bedrock Claude Managed Agents|Claude Managed Agents]] trên [[Radar — Nền tảng Amazon Bedrock Claude Managed Agents|Amazon Bedrock]], cho phép doanh nghiệp xây dựng các agent tự chủ chạy đường dài. Dịch vụ tự động xử lý vòng lặp quyết định - gọi công cụ - trả kết quả, lưu lịch sử phiên làm việc và tính phí mô hình trực tiếp qua tài khoản AWS của khách hàng. Hạ tầng bảo mật tuân thủ hoàn toàn các tiêu chuẩn AWS như IAM, CloudTrail, CloudWatch và mã hóa KMS tùy chọn.

Thực tế triển khai được chứng minh qua Jamf – công ty quản lý thiết bị Apple. Trợ lý AI của Jamf vận hành trên Amazon Bedrock AgentCore và hạ tầng serverless của AWS, cho phép quản trị viên IT truy vấn trạng thái tuân thủ thiết bị bằng ngôn ngữ tự nhiên. Hệ thống kết nối 16 công cụ, sử dụng sub-agent để dịch/tóm tắt truy vấn và đường ống RAG xây dựng trên [[Radar — Nền tảng Amazon Bedrock Claude Managed Agents|pgvector]] (Amazon RDS for PostgreSQL), giúp cắt giảm hàng giờ điều tra thủ công xuống một lần tương tác duy nhất.

---

## Nguồn (2)
- [[2026-12-12_radar_Amazon_Bedrock_launches_Claude|Amazon Bedrock launches Claude Managed Agents preview]] · [link](https://digestai.news/story/amazon-bedrock-launches-claude-managed-agents-preview?utm_source=rss) · 📅 Fri, 11 Dec 2026 16:12:47 GMT
- [[2026-12-12_radar_Jamf_builds_AI_assistant_on_Am|Jamf builds AI assistant on Amazon Bedrock AgentCore]] · [link](https://digestai.news/story/jamf-builds-ai-assistant-on-amazon-bedrock-agentcore?utm_source=rss) · 📅 Thu, 10 Dec 2026 22:29:27 GMT

## Liên quan
- [[Radar — Dịch vụ Bedrock Managed Agents cho OpenAI trên AWS]]
- [[Radar — Phát triển và Quản trị AI Agent]]