---
aliases:
- RAG
- Retrieval Augmented Generation
- Sinh tăng cường truy hồi
source_count: 2
sources:
- '[[Retrieval_augmented_generation|Wikipedia: RAG]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: review
summary: Cho LLM truy xuất + chèn thông tin từ nguồn ngoài trước khi trả lời, thay
  vì chỉ dựa tri thức đã huấn luyện.
tags:
- domain/ai
- type/concept
type: concept
updated: '2026-07-23'
---

# Retrieval Augmented Generation

**RAG** cho phép một [[Large_language_model|Large Language Model]] truy xuất và chèn thông tin mới từ nguồn ngoài
trước khi trả lời, thay vì chỉ dựa vào tri thức đã huấn luyện. [[Large Language Model|LLM]] tham chiếu một tập tài liệu
được chỉ định → trả lời theo đó, nên dùng được dữ liệu **cập nhật** hoặc **riêng tư** (dữ liệu
nội bộ công ty) mà model chưa từng thấy. Đề xuất 2020, nay là cách tiếp cận phổ biến.

Khâu "retrieval" thường dựa trên [[Vector Database]] + [[Semantic Search]] (tìm theo nghĩa,
không phải khớp từ khoá). Khi câu hỏi cần nối nhiều tài liệu (multi-hop), RAG vector thuần
yếu — đó là lý do [[GraphRAG]] thêm tầng [[Knowledge Graph]] để đi theo quan hệ thực thể.

> Đối lập với pattern **[[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]** (dự án này dùng): RAG tra-cứu-lại mỗi query; [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] biên
> dịch kiến thức MỘT LẦN vào wiki rồi giữ cập nhật.

## Nguồn
- [[Retrieval_augmented_generation|Wikipedia: Retrieval-augmented generation]]

## Liên quan
- [[LLM Serving]]
- [[Corrective RAG]]
- [[Self-RAG]]
- [[Regret Analysis (Online WiCER)]]
- [[Neocortex (HippoRAG)]]
- [[Retrieval Encoders]]
- [[Generation-time correction (LLM)]]
- [[Adaptive Retrieval (MRL)]]
- [[LLM-as-Judge Evaluation]]
- [[RepLiQA]]
- [[FLARE]]

## Cập nhật [2026-07-23]

[[Retrieval Augmented Generation]] (RAG) là một kiến trúc [[Large Language Model|LLM]] kết hợp khả năng tạo sinh của mô hình ngôn ngữ với khả năng truy xuất thông tin từ một kho tri thức bên ngoài. Mục tiêu là cung cấp cho [[Large Language Model|LLM]] thông tin cập nhật, chính xác và có căn cứ, giảm thiểu [[Hallucination (LLM)|hallucination]] và cải thiện chất lượng câu trả lời.

**Cách thức hoạt động:**
1.  **Truy vấn (Query):** Khi nhận được một truy vấn, hệ thống RAG sử dụng một mô hình truy xuất (retriever) để tìm kiếm các tài liệu hoặc đoạn văn bản liên quan từ một kho tri thức ([[Knowledge base]]) lớn.
2.  **Truy xuất (Retrieval):** Mô hình truy xuất thường sử dụng các kỹ thuật như [[Semantic Search]] hoặc [[Thuật toán — BM25]] để tìm các tài liệu có liên quan nhất.
3.  **Tạo sinh có điều kiện (Conditional Generation):** Các tài liệu được truy xuất sau đó được đưa vào [[Large Language Model|LLM]] cùng với truy vấn ban đầu. [[Large Language Model|LLM]] sử dụng ngữ cảnh này để tạo ra câu trả lời.

**Ưu điểm:**
*   **Cập nhật tri thức:** Cho phép [[Large Language Model|LLM]] truy cập thông tin mới nhất mà không cần huấn luyện lại toàn bộ mô hình.
*   **Giảm [[Hallucination (LLM)|hallucination]]:** Cung cấp căn cứ thực tế cho câu trả lời, giảm khả năng tạo ra thông tin sai lệch.
*   **Tính minh bạch:** Có thể chỉ ra nguồn thông tin được sử dụng để tạo ra câu trả lời.

**Hạn chế (trong bối cảnh [[Streaming Knowledge Compilation]]):**
*   **Độ trễ truy xuất (Retrieval Latency):** Việc truy xuất tài liệu tại thời điểm truy vấn có thể gây ra độ trễ, ảnh hưởng đến tốc độ suy luận.
*   **Nhiễu truy xuất (Retrieval Noise):** Mô hình truy xuất có thể không luôn tìm được tài liệu phù hợp nhất hoặc có thể truy xuất các tài liệu không liên quan, làm giảm chất lượng câu trả lời.

**So sánh với [[Streaming Knowledge Compilation]] và [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]]:**
[[Streaming Knowledge Compilation]] và các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] (như [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] và [[Online WiCER]]) được giới thiệu như một giải pháp thay thế hấp dẫn cho [[Retrieval Augmented Generation|RAG]]. Thay vì truy xuất tài liệu tại thời điểm truy vấn, chúng biên dịch một corpus thành một wiki có cấu trúc và điền trước [[KV Cache]] của [[Large Language Model|LLM]]. Điều này cho phép suy luận nhanh, có căn cứ mà không có độ trễ truy xuất, đổi lại là chi phí biên dịch.

Mặc dù [[Retrieval Augmented Generation|RAG]] là một kỹ thuật mạnh mẽ, các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] cung cấp một cách tiếp cận khác để giải quyết các vấn đề về tri thức và độ trễ, đặc biệt trong các môi trường thông tin thay đổi liên tục.