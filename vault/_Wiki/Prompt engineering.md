---
type: concept
tags: [type/concept, domain/ai]
aliases: [Kỹ thuật prompt, Context engineering]
sources: ["[[Prompt_engineering|Wikipedia: Prompt engineering]]"]
updated: 2026-06-22
status: review
source_count: 1
---

# Prompt engineering

**Prompt engineering** là việc cấu trúc đầu vào ngôn ngữ tự nhiên để model GenAI cho ra đầu ra mong
muốn. Khái niệm họ hàng: **context engineering** — quản lý ngữ cảnh ngoài prompt (system
instruction, metadata, tool/API, token).

## Vai trò trong dự án
Mọi lời gọi LLM ở đây đi qua **prompt cố định** (ingest, [[Tool — Truy hồi (Search, Query, Ask)|ask]]).
Coverage gate, WiCER probe, persona... đều là context/prompt engineering để LLM **bám nguồn, không
bịa** (xem [[Tool — Lint & Hygiene]]).

## Liên quan
- [[Large Language Model]]
- [[Retrieval Augmented Generation]] — một dạng context engineering (bơm tài liệu vào prompt).

## Nguồn
- [[Prompt_engineering|Wikipedia: Prompt engineering]]
