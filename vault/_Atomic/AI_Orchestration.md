---
created: 2026-05-20
tags: [type/concept, domain/ai-orchestration]
status: evergreen
confidence: high
related: ["[[Agent_Design]]", "[[LangGraph]]", "[[Prompt_Injection]]"]
last_reviewed: 2026-05-27
---
# AI Orchestration

## Định nghĩa
Điều phối nhiều bước/nhiều agent LLM thành một luồng có kiểm soát: định tuyến, gọi tool, quản lý state và xử lý lỗi để hoàn thành tác vụ phức tạp.

## Vì sao quan trọng
Một lời gọi LLM đơn lẻ hiếm khi đủ cho tác vụ thực tế. Orchestration biến LLM thành hệ thống đáng tin: chia nhỏ việc, kiểm soát chi phí, và truy vết được từng bước.

## Liên kết
- Thiết kế từng agent: [[Agent_Design]]
- Framework graph-based để orchestrate: [[LangGraph]]
- Rủi ro bảo mật khi agent gọi tool: [[Prompt_Injection]]
