---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_Egonex-AIUnderstand-Anything_Gr]]'
status: draft
tags:
- type/note
type: note
updated: '2026-06-20'
---

# Understand-Anything (Graph Tool)

**Understand-Anything** (bởi Egonex-AI) là một công cụ phân tích tự động, giúp chuyển đổi bất kỳ mã nguồn (codebase) hoặc kho tri thức (knowledge base) nào thành một **[[Knowledge Graph]] (Biểu đồ tri thức) tương tác**.

Nó được cài đặt dưới dạng plugin cho các AI Agents (như Claude Code, Cursor, Codex, OpenCode, và Antigravity). Thay vì bắt người dùng phải đọc mù mờ qua hàng ngàn dòng code hay hàng trăm file Markdown, nó tạo ra một Dashboard trực quan để có thể phóng to, thu nhỏ, tìm kiếm và đặt câu hỏi.

## Cơ chế hoạt động (Tree-sitter + LLM)
Công cụ này kết hợp 2 sức mạnh:
1. **Tree-sitter (Deterministic):** Trích xuất cấu trúc cứng xác định như thư mục, file, hàm, class, hoặc wikilinks (trong file Markdown). Quá trình này cực nhanh và không tốn token LLM.
2. **LLM Pipeline (Semantic):** Một đội ngũ Multi-Agent (bao gồm *project-scanner, file-analyzer, tour-builder*,...) chạy song song để đọc cấu trúc đó, tóm tắt ý nghĩa (semantic), phân loại layer (kiến trúc), và tìm ra những mối liên hệ ẩn.

## Tích hợp hoàn hảo với LLM-Wiki
Điểm đặc biệt nhất của dự án này đối với chúng ta là lệnh `/understand-knowledge`:
- Nó được thiết kế đặc biệt để quét các kho tri thức chuẩn **[[LLM Wiki Pattern by Andrej Karpathy]]** (như Vault hiện tại của chúng ta).
- Nó đọc file `index.md`, bóc tách các thẻ `[[]]` (wikilinks), và để LLM Agent tự động khám phá ra các mối liên hệ ngầm giữa các khái niệm.
- Nghĩa là: Bạn không cần phải tự thiết lập một cơ sở dữ liệu đồ thị (như Neo4j) nặng nề như trong **[[GraphRAG]]**. Chỉ cần gõ lệnh, công cụ này sẽ tự biến Vault Markdown tĩnh của bạn thành một Graph tương tác.

## Giá trị đối với SOTA Second Brain v3.0
Trong hệ thống **[[SOTA Second Brain v3.0]]**, AI [[Hermes Agent]] của chúng ta đảm nhận phần "Viết và Dọn dẹp" (Write & Lint). Còn **Understand-Anything** sẽ đóng vai trò cực tốt ở phần "Khám phá và Đọc hiểu" (Explore & Understand), giúp bạn nhìn thấy toàn cảnh mạng lưới kiến thức (ví dụ: các chiến lược kiếm tiền AI kết nối với nhau như thế nào).

## Nguồn
- [[2026-06-20_GitHub_-_Egonex-AIUnderstand-Anything_Gr|Bản thu thập gốc từ Github (Understand-Anything)]]