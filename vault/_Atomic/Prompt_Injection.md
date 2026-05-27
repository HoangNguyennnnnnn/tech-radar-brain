---
created: 2026-05-24
tags: [type/concept, domain/ai-orchestration, domain/security]
status: evergreen
confidence: high
related: ["[[AI_Orchestration]]", "[[Agent_Design]]"]
last_reviewed: 2026-05-27
---
# Prompt Injection

## Định nghĩa
Tấn công nhúng chỉ thị độc vào dữ liệu mà LLM đọc (web, file, tool output) để chiếm quyền điều khiển hành vi agent — vượt qua system prompt.

## Vì sao quan trọng
Khi agent được phép gọi tool (gửi mail, chạy lệnh), prompt injection có thể gây hành động có hại. Đây là rủi ro bảo mật số 1 của [[AI_Orchestration]].

## Liên kết
- Bề mặt tấn công của [[Agent_Design]] (ranh giới tool)
- Liên quan: câu hỏi mẫu GraphRAG "AI Orchestration liên quan đến security"
