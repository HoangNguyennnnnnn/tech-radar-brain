---
aliases:
- Mem0
source_count: 2
sources:
- '[[2026-06-21_250419413_Mem0_Building_Production-Ready|Mem0 (arXiv 2504.19413)]]'
- '[[2026-06-21_250419413_Mem0_Building_Production-Ready|2026-06-21 250419413 Mem0
  Building Production-Ready]]'
status: review
summary: 'Kiến trúc bộ nhớ dài hạn cho AI agent: trích xuất → hợp nhất → truy hồi
  thông tin nổi bật qua nhiều phiên (arXiv 2504.19413).'
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Mem0

**Mem0** (arXiv 2504.19413) là kiến trúc **bộ nhớ dài hạn** cho [[AI Agent]], tập trung
**trích xuất → hợp nhất → truy hồi** thông tin nổi bật qua nhiều phiên hội thoại.

## Cơ chế
- Hai pha **extract → update**: [[Large Language Model|LLM]] rút fact quan trọng rồi quyết định **ADD / UPDATE /
  DELETE / NOOP** để giữ bộ nhớ nhất quán.
- Biến thể **graph memory**: node thực thể + cạnh quan hệ cho cấu trúc phức tạp.

## Kết quả (LOCOMO)
- +26% (LLM-as-Judge) so với OpenAI memory; graph variant +~2%.
- **p95 latency thấp hơn 91%**, **tiết kiệm >90% token** so với nhồi full-context.
- Mạnh ở câu hỏi single-hop, temporal, multi-hop, open-domain.

## Liên hệ Second Brain
Bộ quyết định **ADD/UPDATE/NOOP** của ta (`resolve_action`) lấy cảm hứng trực tiếp từ Mem0.
Khác [[A-MEM (Agentic Memory)]] (mạng [[Zettelkasten]] + tiến hoá liên kết), Mem0 nhấn
**hợp nhất fact + hiệu năng/chi phí**.

## Liên quan
- [[LangChain]]
- [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]]
- [[Long-Context Language Model Inference]]
- [[Agentic RAG]]
- [[Long-Term Memory (AI)]]
- [[Pattern Completion (Memory)]]
- [[Pattern Separation (Memory)]]
- [[Hippocampus (HippoRAG)]]
- [[Neocortex (HippoRAG)]]
- [[Hippocampal Memory Indexing Theory]]

## Cập nhật [2026-07-24]

Mem0 là một kiến trúc trí nhớ tập trung (memory-centric architecture) có khả năng mở rộng, được thiết kế để giải quyết bài toán giới hạn cửa sổ ngữ cảnh (context windows) của các [[Large Language Model]] và duy trì tính nhất quán trong các cuộc hội thoại đa phiên (multi-session dialogues) kéo dài, hướng tới xây dựng các [[AI Agent]] sẵn sàng cho môi trường sản xuất (production-ready).

== Kiến trúc & Cơ chế hoạt động ==
* **Trích xuất & Hợp nhất động:** Hệ thống tự động trích xuất, hợp nhất (consolidate) và truy hồi thông tin nổi bật từ các cuộc hội thoại đang diễn ra.
* **Biến thể Trí nhớ Đồ thị (Graph Memory):** Mem0 cung cấp một biến thể nâng cao tận dụng biểu diễn trí nhớ dựa trên đồ thị ([[Knowledge Graph]]) nhằm nắm bắt cấu trúc quan hệ phức tạp giữa các yếu tố trong hội thoại.

== Hiệu năng & Đánh giá ==
Thông qua đánh giá toàn diện trên benchmark **LOCOMO**, các phương pháp của Mem0 vượt trội hơn các hệ thống trí nhớ hiện có trên 4 nhóm câu hỏi: đơn chớp (single-hop), theo thời gian (temporal), đa chớp ([[Multi-hop Question Answering (QA)|multi-hop]]), và mở (open-domain):
* **Độ chính xác:** Đạt cải thiện tương đối 26% trong chỉ số [[LLM-as-Judge Evaluation|LLM-as-Judge]] so với hệ thống của OpenAI. Biến thể sử dụng [[Knowledge Graph]] đem lại điểm tổng thể cao hơn khoảng 2% so với cấu hình cơ sở (base configuration).
* **Hiệu suất tính toán:** So với phương pháp [[Full-context KV cache inference|full-context]], Mem0 giảm độ trễ p95 tới 91% và tiết kiệm hơn 90% chi phí token, đạt sự cân bằng tối ưu giữa năng lực lập luận nâng cao và ràng buộc triển khai thực tế.

Xem thêm các giải pháp quản lý trí nhớ khác tại [[Long-Term Memory (AI)]], [[GraphRAG]], và [[Agentic RAG]].