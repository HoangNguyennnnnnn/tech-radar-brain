---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_affaan-mECC_The_agent_harness_p]]'
status: draft
tags:
- type/note
type: note
updated: '2026-06-20'
---

# ECC (Agent Harness Performance System)

**ECC** (phát triển bởi *affaan-m*) là một "hệ điều hành" (Harness/Operator System) dành riêng cho các AI Agents (như Claude Code, Cursor, OpenCode, Codex). Nó không chỉ là một bộ cấu hình (config) đơn thuần, mà cung cấp một kiến trúc hoàn chỉnh bao gồm Kỹ năng (Skills), Bản năng (Instincts), Trí nhớ (Memory), và Bảo mật (Security) cho AI.

## Các tính năng cốt lõi
1. **Hệ thống Kỹ năng (Skills):** Hơn 260+ skills đóng gói sẵn (ví dụ: `tdd-workflow`, `security-review`, `frontend-patterns`) giúp AI biết chính xác quy trình làm việc chuẩn cho từng tác vụ thay vì đoán mò.
2. **Học tập liên tục (Continuous Learning / Instincts):** AI có khả năng tự động trích xuất các "Bản năng" (Instincts) từ những lần giải quyết lỗi thành công và lưu lại thành kiến thức vĩnh viễn (`/learn-eval`).
3. **Quản lý Trí nhớ (Memory Persistence):** Cơ chế Hooks tự động lưu (save) và tải (load) ngữ cảnh giữa các phiên làm việc (sessions) khác nhau, giúp AI không bị "mất trí nhớ" khi tắt app.
4. **AgentShield (Bảo mật):** Công cụ quét và ngăn chặn AI chạy các lệnh nguy hiểm hoặc bị dính lỗ hổng tiêm nhiễm mã độc (Prompt Injection).

## Ứng dụng vào [[SOTA Second Brain v3.0]]
ECC là minh chứng hoàn hảo cho triết lý **[[Wiki Compiler]]** và **[[Hermes Agent]]** của chúng ta:
- Trong khi [[Retrieval Augmented Generation|RAG]] chỉ giúp AI "đọc" lại tài liệu, ECC cung cấp hệ thống **Kỹ năng** để AI "hành động".
- Tính năng **Continuous Learning** của ECC cực kỳ giống với cơ chế [[Nightly Dreaming (LLM Wiki)]] mà chúng ta đang xây dựng: AI tự động phân tích các phiên làm việc ban ngày để tự tạo ra Flashcards và Insight vào ban đêm.
- Chúng ta có thể tham khảo cách ECC lưu trữ "Instincts" dưới dạng file Markdown để dạy cho [[Hermes Agent]] cách tự vận hành Vault của bạn một cách an toàn.

## Nguồn
- [[2026-06-20_GitHub_-_affaan-mECC_The_agent_harness_p|Bản thu thập gốc từ Github (ECC)]]