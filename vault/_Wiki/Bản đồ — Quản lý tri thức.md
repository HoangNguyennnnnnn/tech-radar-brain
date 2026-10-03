---
type: moc
status: evergreen
tags:
- domain/pkm
- type/moc
updated: '2026-10-03'
---

# Bản đồ — Quản lý tri thức

> **MOC**: bản đồ về cách *tổ chức & truy hồi tri thức cá nhân*, và vì sao dự án chọn [[Large Language Model|LLM]]-Wiki.

## Nền tảng
- [[Personal Knowledge Management]] — phương pháp thu thập, tổ chức, truy hồi tri thức cá nhân.

## Hai trường phái truy hồi
- **RAG** — tra-cứu-lại tài liệu **mỗi query**. Cụm kỹ thuật: xem [[Bản đồ — RAG và Truy hồi]].
- **[[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]** — LLM biên dịch kiến thức **một lần** vào wiki liên kết chéo rồi giữ cập nhật;
  cross-reference có sẵn, mâu thuẫn đã gắn cờ. Đây là triết lý của chính dự án này.

## Đi sâu LLM-Wiki
- [[LLM Wiki Pattern by Andrej Karpathy]] — pattern gốc.
- [[Wiki Compiler]] — cơ chế biên dịch lõi ([[Tool — Ingest & WiCER|ingest]]/query/lint).
- [[Bản đồ — Kiến trúc kỹ thuật]] — kiến trúc thực tế của dự án (toàn bộ tool, mức hàm/file).
- [[Tong-quan-ve-MCP-Second-Brain]] — cách MCP nối [[AI Agent]] với "bộ não".

## Kỹ thuật bổ trợ (dùng cục bộ trong vault, 0 hạ tầng)
- [[Semantic Search]] · [[Vector Database]] · [[Cosine similarity]] — nền search + auto-link.
- [[Obsidian (software)]] — giao diện Markdown của vault (Graph View, wikilink, callout).

## Học để nhớ (không chỉ lưu)
- [[Spaced repetition]] · [[Forgetting curve]] — vì sao cần ôn; nền của [[Learning Layers (LLM Wiki)]].