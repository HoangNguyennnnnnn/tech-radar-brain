---
source_count: 2
sources: ["2026-06-21_SOTA_RAG_Variants_Overview"]
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
summary: "FLARE là biến thể RAG sử dụng cơ chế truy xuất chủ động và có điều kiện trong quá trình tạo sinh để giảm thiểu hiện tượng ảo giác của LLM."
aliases: ["Forward-Looking Active Retrieval"]
---

# FLARE (Forward-Looking Active Retrieval)

**FLARE** sử dụng cơ chế **lặp có điều kiện**: [[Large Language Model|LLM]] sinh ra câu tiếp theo, nếu có token có xác suất thấp → trigger retrieval → regenerate câu đó.

Thuộc **Looping Pattern** trong [[Modular RAG]]. Liên quan: [[Self-RAG]], [[Corrective RAG]].

## Nguồn
- arXiv 2407.21059 ([[Modular RAG]] survey)

## Liên quan
- [[A-RAG]]
- [[Advanced RAG]]
- [[Retrieval Augmented Generation]]
- [[Agentic RAG]]
- [[Query Rewriting (RAG)]]
- [[Re-ranking (RAG)]]
- [[Reflection Tokens (Self-RAG)]]
- [[GraphRAG]]
- [[Retrieval Augmented Generation]]

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2407.21059>

FLARE (Forward-Looking Active Retrieval) là một biến thể tiên tiến của [[Retrieval Augmented Generation]] (RAG) tập trung vào việc thực hiện [[Information retrieval|truy xuất thông tin]] một cách chủ động và có điều kiện trong quá trình tạo sinh của [[Large Language Model]] (LLM).

**Mục tiêu:**
*   **Truy xuất chủ động:** Thay vì truy xuất tất cả thông tin trước khi tạo sinh, FLARE truy xuất thông tin khi LLM nhận thấy cần thiết trong quá trình tạo câu trả lời.
*   **Giảm Hallucination:** Khi LLM gặp phải các token có xác suất thấp (cho thấy sự không chắc chắn hoặc thiếu thông tin), nó sẽ kích hoạt truy xuất để tìm kiếm thông tin hỗ trợ, từ đó giảm [[Hallucination (LLM)]].
*   **Tạo sinh liên tục:** Cho phép LLM tạo sinh câu trả lời một cách liền mạch, chỉ tạm dừng để truy xuất khi thực sự cần.

**Cách thức hoạt động:**
FLARE hoạt động theo một quy trình lặp đi lặp lại có điều kiện:
1.  **Sinh câu:** LLM bắt đầu tạo sinh câu trả lời từng token một.
2.  **Kiểm tra xác suất:** Trong quá trình tạo sinh, hệ thống liên tục kiểm tra xác suất của các token được sinh ra.
3.  **Kích hoạt truy xuất:** Nếu một token có xác suất thấp (ví dụ: dưới một ngưỡng nhất định), điều này báo hiệu rằng LLM đang thiếu thông tin hoặc không chắc chắn về từ tiếp theo. Lúc này, FLARE sẽ "trigger retrieval" (kích hoạt truy xuất) để tìm kiếm các tài liệu liên quan.
4.  **Tái tạo sinh:** Thông tin mới được truy xuất sẽ được đưa vào ngữ cảnh của LLM, và LLM sẽ "regenerate" (tái tạo sinh) phần câu trả lời từ điểm không chắc chắn đó, sử dụng thông tin mới để tạo ra một câu trả lời chính xác và tự tin hơn.

**Ưu điểm:**
*   **Hiệu quả:** Chỉ truy xuất khi cần, tránh lãng phí tài nguyên.
*   **Giảm Hallucination:** Trực tiếp giải quyết vấn đề thiếu thông tin trong quá trình tạo sinh.
*   **Tạo sinh linh hoạt:** Cho phép LLM điều chỉnh hành vi tạo sinh của mình một cách động.

FLARE là một ví dụ về [[Modular RAG]] với mẫu luồng [[Modular RAG Flow Patterns#Looping (Lặp lại)]], nơi quá trình tạo sinh và truy xuất được lặp lại có điều kiện.

## Tổng quan
FLARE (Forward-Looking Active Retrieval) sử dụng các vòng lặp điều kiện để kích hoạt quá trình truy hồi dựa trên xác suất của token trong quá trình sinh văn bản.

Xem thêm các phương pháp liên quan: [[Self-RAG]], [[Corrective RAG]], [[Modular RAG]].

---