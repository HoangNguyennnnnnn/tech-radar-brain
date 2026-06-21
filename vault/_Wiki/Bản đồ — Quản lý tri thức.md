---
type: moc
tags: [domain/pkm, type/moc]
updated: 2026-06-20
status: evergreen
---
# Bản đồ — Quản lý tri thức

> **MOC**: bản đồ về cách *tổ chức & truy hồi tri thức cá nhân*, và vì sao dự án chọn LLM-Wiki.

## Nền tảng
- [[Personal Knowledge Management]] — phương pháp thu thập, tổ chức, truy hồi tri thức cá nhân.

## Hai trường phái truy hồi
- **RAG** — tra-cứu-lại tài liệu **mỗi query**. Cụm kỹ thuật: xem [[Bản đồ — RAG và Truy hồi]].
- **LLM-Wiki** — LLM biên dịch kiến thức **một lần** vào wiki liên kết chéo rồi giữ cập nhật;
  cross-reference có sẵn, mâu thuẫn đã gắn cờ. Đây là triết lý của chính dự án này.

## Đi sâu LLM-Wiki
- [[LLM Wiki Pattern by Andrej Karpathy]] · [[LLM Wiki Pattern by Andrej Karpathy|LLM Wiki Pattern]] — pattern gốc.
- [[SOTA Second Brain v3.0]] — kiến trúc SOTA tổng hợp (5 lớp, LLM Router, [[Hermes Agent]]).
- [[Wiki Compiler]] — cơ chế biên dịch lõi (ingest/query/lint).
- [[Tong-quan-ve-MCP-Second-Brain]] — cách MCP nối AI agent với "bộ não".

## Kỹ thuật bổ trợ (dùng cục bộ trong vault, 0 hạ tầng)
- [[Semantic Search]] · [[Vector Database]] — nền cho search + auto-link giữa các trang.
