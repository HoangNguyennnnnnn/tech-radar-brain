---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Dịch vụ Bedrock Managed Agents cho OpenAI trên AWS — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Dịch vụ Bedrock Managed Agents cho OpenAI trên AWS]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Amazon Web Services (AWS) đã chính thức phát hành bản xem trước cho dịch vụ Amazon Bedrock Managed Agents dành cho OpenAI (BMA). Giải pháp này cho phép chạy khung hỗ trợ Codex (Codex harness) trực tiếp trên nền tảng Amazon Bedrock, đảm nhiệm các tác vụ phức tạp như quản lý vòng lặp của agent, duy trì trạng thái phiên làm việc (session state) và lưu trữ lịch sử trò chuyện qua nhiều bước, trong khi vẫn giao quyền kiểm soát thực thi công cụ cho các nhà phát triển.

BMA hỗ trợ thực hiện các tác vụ đa bước kéo dài qua nhiều phiên làm việc, tích hợp chặt chẽ với hệ thống phân quyền AWS IAM và cơ chế giám sát AWS CloudTrail. Trong giai đoạn xem trước tại một số vùng AWS nhất định, dịch vụ không thu thêm phí quản lý agent riêng biệt; người dùng chỉ cần thanh toán chi phí suy luận mô hình OpenAI chuẩn và tài nguyên hạ tầng AWS sử dụng. Để triển khai BMA, hệ thống yêu cầu môi trường Python 3.12 trở lên, AWS CLI phiên bản 2 và các vai trò cấu hình IAM phù hợp.

---

## Nguồn (1)
- [[2026-12-29_radar_AWS_introduces_Amazon_Bedrock_|AWS introduces Amazon Bedrock Managed Agents for OpenAI in preview]] · [link](https://digestai.news/story/aws-introduces-amazon-bedrock-managed-agents-for-openai-in-preview?utm_source=rss) · 📅 Mon, 28 Dec 2026 17:08:11 GMT
