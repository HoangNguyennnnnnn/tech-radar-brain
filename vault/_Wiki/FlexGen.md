---
type: concept
tags:
- type/concept
sources:
- 2026-09-20_arxiv_230906180_Efficient_Memory_Management_fo
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["FlexGen Inference Engine"]
summary: "FlexGen nghiên cứu cơ chế swap trọng số và trạng thái token phục vụ suy luận LLM trên GPU hạn chế, không phục vụ trực tuyến."
---

# FlexGen

FlexGen là giải pháp nghiên cứu cơ chế swap trọng số và trạng thái token phục vụ suy luận [[Large Language Model]] trên bộ nhớ GPU hạn chế, không nhắm tới môi trường phục vụ trực tuyến.

## Tổng quan và Định hướng Thiết kế

FlexGen nghiên cứu giải pháp kỹ thuật thực hiện swap trọng số (weights) và trạng thái token (token states) nhằm hỗ trợ suy luận [[Large Language Model]] trong điều kiện môi trường phần cứng có bộ nhớ GPU hạn chế. 

Về mặt phạm vi ứng dụng, FlexGen không nhắm tới môi trường phục vụ trực tuyến (online [[LLM Serving]]), mà tập trung giải quyết rào cản tài nguyên bộ nhớ cho các tác vụ suy luận không yêu cầu phản hồi thời gian thực tức thì.