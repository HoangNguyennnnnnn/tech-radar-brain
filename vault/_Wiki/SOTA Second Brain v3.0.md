---
source_count: 0
sources: []
status: draft
tags:
- type/note
type: note
updated: '2026-06-21'
---

# SOTA Second Brain v3.0

**SOTA Second Brain v3.0** là bản thiết kế nâng cấp toàn diện dựa trên triết lý [[LLM Wiki Pattern by Andrej Karpathy]], kết hợp sức mạnh của **[[Cloud Automation (Zero-Cost)]]**, **[[Hermes Agent]]** (với tư duy Bản năng của [[ECC (Agent Harness System)]]) và trực quan hóa dữ liệu qua **[[Understand-Anything (Graph Tool)]]**. Tất cả hoạt động trên **[[Gemini API Free Tier]]** ($0/tháng, không cần GPU).

## 6 Lớp Cốt lõi
1. **Ingestion Layer:** MCP `wiki_ingest` + `capture_from_url` với cơ chế **Idempotent Sync** (chỉ xử lý file mới, cắt giảm 80-95% token).
2. **Compiler Engine:** Kế thừa [[Wiki Compiler]] — biên dịch 1 lần thay vì RAG mỗi lần truy vấn. Bao gồm Citation Engine (trích dẫn dòng).
3. **Knowledge Store:** [[Two-Vault Model (LLM Wiki)]] — Machine Vault (AI toàn quyền) + Human Vault (AI chỉ đọc).
4. **Cloud Automation Layer:** Đẩy Vault lên Private GitHub. Dùng GitHub Actions chạy nền tảng $0 lúc 2:00 sáng mỗi đêm qua [[Cloud Automation (Zero-Cost)]].
5. **Harness & Operator (Hermes + ECC):** [[Hermes Agent]] điều phối: `wiki_lint`, [[Nightly Dreaming (LLM Wiki)]], [[Learning Layers (LLM Wiki)]]. Hệ thống học hỏi qua vòng lặp GEPA và lưu "Bản năng" (Instincts) tương tự [[ECC (Agent Harness System)]].
6. **Khám phá & Trực quan hóa:** Embedding bằng Gemini text-embedding ($0). Định tuyến 3 tầng đều chạy trên [[Gemini API Free Tier]]. Thay vì GraphRAG nặng nề, sử dụng **[[Understand-Anything (Graph Tool)]]** để vẽ Knowledge Graph tương tác ngay lập tức từ file Markdown.

## Điểm đột phá so với v1 và v2
- **Tự động hóa Đám mây ($0):** Loại bỏ hoàn toàn sự phụ thuộc vào máy tính cục bộ (cron job). Hệ thống chạy trên GitHub Actions.
- **Trực quan hóa Đồ thị:** Cắm thẳng Plugin [[Understand-Anything (Graph Tool)]] để nhìn thấy sơ đồ Vault mà không cần cơ sở dữ liệu Neo4j.
- **Tư duy Nhân sự (Harness):** Thay vì chỉ gọi API đơn thuần, AI tự động rút kinh nghiệm (Instincts) khi phân tích tài liệu lỗi.

## Ứng dụng Thực tiễn
Kiến trúc SOTA v3.0 được sinh ra để làm động cơ lõi cho các chiến dịch **[[Automated AI Monetization]]** và thực thi tự động **[[20 Quy luật Tiền bạc trong Kỷ nguyên AI]]**.

So với AutoGPT (cồng kềnh, cần Docker, kéo thả UI), kiến trúc của chúng ta ưu tiên "Markdown-first" và "Local-first" với chi phí vận hành **$0/tháng**.

## Liên quan
- [[AI Hermes (Nous Research)]]