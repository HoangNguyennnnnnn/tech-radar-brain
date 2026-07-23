---
aliases:
- LLM Wiki
- LLM-Wiki
- Karpathy LLM Wiki
source_count: 0
status: draft
summary: 'Pattern (Karpathy): LLM biên dịch kiến thức MỘT LẦN vào wiki markdown liên
  kết chéo rồi giữ cập nhật, thay vì RAG tra-cứu-lại mỗi query.'
tags:
- type/concept
- domain/ai
type: concept
updated: '2026-07-24'
---

# LLM Wiki Pattern by Andrej Karpathy

**Nguồn:** [[2026-06-20_llm-wiki_GitHub]], 00_Inbox/2026-06-20_gist_LLM_Wiki_2.md

"[[Large Language Model|LLM]] Wiki" là một mô hình xây dựng hệ thống [[Personal Knowledge Management]] (Second Brain) bằng cách sử dụng AI (LLM) làm "thủ thư" thay vì chỉ dùng công nghệ [[Retrieval Augmented Generation|RAG]] truyền thống. 

Mô hình này chia làm 3 thành phần chính:
1. [[Wiki Compiler]]: Cơ chế biên dịch lõi và so sánh với RAG.
2. [[Nightly Dreaming (LLM Wiki)]]: AI tự suy nghĩ ban đêm, tạo tri thức mới.
3. [[Learning Layers (LLM Wiki)]]: Tự tạo Flashcards để rèn luyện trí não.

## Triết lý
Công việc nhàm chán nhất của việc giữ một kho kiến thức không phải là đọc hay suy nghĩ, mà là **bảo trì** (bookkeeping): cập nhật link, sửa mâu thuẫn, tóm tắt lại. Con người thường bỏ cuộc vì việc bảo trì quá mệt, nhưng AI thì không bao giờ chán. 
- Con người: Tìm nguồn, đặt câu hỏi, định hướng.
- AI: Làm tất cả phần còn lại.

## Các Bản Triển Khai Thực Tế và Công Cụ (Implementations)
Dựa trên triết lý này, cộng đồng đã phát triển các ứng dụng và kho công cụ để tự động hóa hoàn toàn quy trình:
- [[LLM Wiki App (nashsu)]]: Ứng dụng Desktop đa nền tảng với giao diện đồ họa 3 cột, Graph View, Vector Search và Chrome Clipper. Nhấn mạnh vào 2-step Ingest và Insights.
- [[LLM Wiki App (lucasastorian)]]: Phiên bản open-source tập trung mạnh vào **sự duy trì tự động (autonomous maintenance)** qua "Claude Routine" định kỳ và MCP.
- [[Awesome LLM Knowledge Bases]]: Danh sách tổng hợp tất cả các hệ sinh thái công cụ hỗ trợ xây dựng [[Personal Knowledge Management|PKM]] với LLM (từ trình Parser, Compiler đến RAG và Viewer).
- **[[Wiki Compiler]]**: Các trình biên dịch biến tài liệu thô thành Wiki được liên kết chặt chẽ (VD: [[Wiki Compiler App (ussumant)]], [[Wiki Compiler App (atomicstrata)]], [[Wiki Compiler App (zhangpelf)]]). Đặc biệt có cơ chế [[Nightly Dreaming (LLM Wiki)]] tự động sinh tri thức.

## Liên quan
- [[Augmentation (LLM)]]
- [[LLM-as-Judge Evaluation]]
- [[Self-RAG]]
- [[AI Hermes (Nous Research)]]