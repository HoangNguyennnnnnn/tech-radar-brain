---
aliases:
- Kỹ thuật prompt
- Context engineering
source_count: 1
sources:
- '[[Prompt_engineering|Wikipedia: Prompt engineering]]'
status: review
summary: Cấu trúc đầu vào ngôn ngữ tự nhiên để model GenAI cho ra đầu ra mong muốn;
  họ hàng với context engineering.
tags:
- type/concept
- domain/ai
type: concept
updated: '2026-07-21'
---

# Prompt engineering

**Prompt engineering** là việc cấu trúc đầu vào ngôn ngữ tự nhiên để model GenAI cho ra đầu ra mong
muốn. Khái niệm họ hàng: **context engineering** — quản lý ngữ cảnh ngoài prompt (system
instruction, metadata, tool/API, token).

## Vai trò trong dự án
Mọi lời gọi [[Large Language Model|LLM]] ở đây đi qua **prompt cố định** (ingest, [[Tool — Truy hồi (Search, Query, Ask)|ask]]).
Coverage gate, WiCER probe, [[Hồ sơ chủ nhân (persona)|persona]]... đều là context/prompt engineering để LLM **bám nguồn, không
bịa** (xem [[Tool — Lint & Hygiene]]).

## Liên quan
- [[Large Language Model]]
- [[Retrieval Augmented Generation]] — một dạng context engineering (bơm tài liệu vào prompt).

## Nguồn
- [[Prompt_engineering|Wikipedia: Prompt engineering]]