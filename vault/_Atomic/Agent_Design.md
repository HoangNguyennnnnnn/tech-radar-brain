---
created: 2026-05-21
tags: [type/concept, domain/ai-orchestration]
status: evergreen
confidence: high
related: ["[[AI_Orchestration]]", "[[LangGraph]]", "[[Prompt_Injection]]"]
last_reviewed: 2026-05-27
---
# Agent Design

## Định nghĩa
Cách thiết kế một LLM agent: vòng lặp perceive → reason → act, bộ tool được phép gọi, bộ nhớ (memory), và tiêu chí dừng.

## Vì sao quan trọng
Agent thiết kế kém sẽ lặp vô hạn, gọi tool sai, hoặc rò rỉ thông tin. Ranh giới tool và tiêu chí dừng rõ ràng là yếu tố quyết định độ tin cậy.

## Liên kết
- Là viên gạch của [[AI_Orchestration]]
- Chạy trên runtime: [[LangGraph]]
- Bề mặt tấn công cần phòng: [[Prompt_Injection]]
