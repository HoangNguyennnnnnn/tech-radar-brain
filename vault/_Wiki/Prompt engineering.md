---
aliases:
- Kỹ thuật prompt
- Context engineering
source_count: 2
sources:
- '[[Prompt_engineering|Wikipedia: Prompt engineering]]'
- 00_Inbox\Prompt_engineering.md
status: review
summary: Cấu trúc đầu vào ngôn ngữ tự nhiên để model GenAI cho ra đầu ra mong muốn;
  họ hàng với context engineering.
tags:
- type/concept
- domain/ai
type: concept
updated: '2026-07-24'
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
- [[Frontier LLMs]]
- [[Agentic System with Latent Context]]
- [[Long-Context Language Model Inference]]
- [[Forge]]
- [[Large Language Model]]
- [[Retrieval Augmented Generation]] — một dạng context engineering (bơm tài liệu vào prompt).

## Nguồn
- Wikipedia: Prompt engineering

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: Prompt engineering là quá trình thiết kế và tối ưu hóa prompt để điều hướng LLM cho ra kết quả mong muốn. Các kỹ thuật chính: zero-shot, few-shot, [[Chain-of-Thought]] (CoT), tree-of-thought, self-consistency. Prompt engineering cũng bao gồm system prompts, role-playing, và structured output formatting.