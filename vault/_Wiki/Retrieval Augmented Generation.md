---
aliases:
- RAG
- Retrieval Augmented Generation
- Sinh tăng cường truy hồi
source_count: 5
sources:
- '[[Retrieval_augmented_generation|Wikipedia: RAG]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
- 00_Inbox\Retrieval_augmented_generation.md
status: review
summary: Cho LLM truy xuất + chèn thông tin từ nguồn ngoài trước khi trả lời, thay
  vì chỉ dựa tri thức đã huấn luyện.
tags:
- domain/ai
- type/concept
type: concept
updated: '2026-07-24'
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
- Wikipedia: Retrieval-augmented generation

## Liên quan
- [[Information retrieval]]
- [[A-MEM (Agentic Memory)]]
- [[vLLM]]
- [[LLMLingua]]
- [[Named entity recognition]]
- [[Long-Context Language Model Inference]]
- [[Chunk Compression (RAG)]]
- [[Reflection Tokens (Self-RAG)]]
- [[Re-ranking (RAG)]]
- [[Agentic System with Latent Context]]
- [[Self-verification (LLM)]]
- [[Entity-Relation Extraction]]
- [[Hybrid Retrieval (GraphRAG)]]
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

Retrieval Augmented Generation (RAG) là một kiến trúc [[Large Language Model|LLM]] kết hợp khả năng tạo sinh của mô hình ngôn ngữ với khả năng truy xuất thông tin từ một kho tri thức bên ngoài. Mục tiêu là cung cấp cho [[Large Language Model|LLM]] thông tin cập nhật, chính xác và có căn cứ, giảm thiểu [[Hallucination (LLM)|hallucination]] và cải thiện chất lượng câu trả lời.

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
[[Streaming Knowledge Compilation]] và các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] (như [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] và [[Online WiCER]]) được giới thiệu như một giải pháp thay thế hấp dẫn cho RAG. Thay vì truy xuất tài liệu tại thời điểm truy vấn, chúng biên dịch một corpus thành một wiki có cấu trúc và điền trước [[KV Cache]] của [[Large Language Model|LLM]]. Điều này cho phép suy luận nhanh, có căn cứ mà không có độ trễ truy xuất, đổi lại là chi phí biên dịch.

Mặc dù RAG là một kỹ thuật mạnh mẽ, các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] cung cấp một cách tiếp cận khác để giải quyết các vấn đề về tri thức và độ trễ, đặc biệt trong các môi trường thông tin thay đổi liên tục.

## Cập nhật [2026-07-24]

Retrieval Augmented Generation (RAG) là một kỹ thuật trong [[Large Language Model]] (LLM) cho phép mô hình truy xuất thông tin từ một [[Knowledge base]] bên ngoài để bổ sung cho quá trình tạo sinh văn bản. Mục tiêu là giảm thiểu [[Hallucination (LLM)]] và cung cấp thông tin chính xác, cập nhật hơn.

**Cách hoạt động cơ bản:**
1.  **Truy xuất (Retrieval)**: Khi nhận được một truy vấn, hệ thống tìm kiếm các tài liệu hoặc đoạn văn bản liên quan từ một kho dữ liệu (thường là [[Vector Database]]) bằng cách sử dụng [[Semantic Search]] hoặc các thuật toán như [[Thuật toán — BM25]].
2.  **Tạo sinh (Generation)**: Các tài liệu được truy xuất sau đó được đưa vào ngữ cảnh của LLM cùng với truy vấn ban đầu. LLM sử dụng thông tin này để tạo ra câu trả lời.

**Ưu điểm:**
*   Giảm [[Hallucination (LLM)]].
*   Cung cấp thông tin cập nhật mà không cần huấn luyện lại mô hình.
*   Tăng cường khả năng giải thích (explainability) bằng cách chỉ ra nguồn thông tin.

**Hạn chế và các biến thể nâng cao:**
RAG truyền thống thường gặp khó khăn với các câu hỏi phức tạp, đặc biệt là [[Multi-hop Question Answering (QA)|câu hỏi đa bước]] hoặc [[Global Queries]] (câu hỏi vĩ mô) cần liên kết nhiều thực thể cách xa nhau. Để khắc phục những hạn chế này, nhiều biến thể RAG tiên tiến đã ra đời:
*   **[[GraphRAG]]**: Kết hợp [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs) để hiểu sâu hơn về mối quan hệ giữa các thực thể, giúp xử lý các câu hỏi phức tạp và tổng hợp thông tin ở cấp độ vĩ mô.
*   **[[Agentic RAG]]**: Sử dụng [[AI Agent]] để lập kế hoạch truy xuất và tạo sinh thông tin một cách thông minh hơn.
*   **[[Corrective RAG]]**: Tích hợp cơ chế tự sửa lỗi hoặc xác minh thông tin.
*   **[[Self-RAG]]**: Mô hình tự đánh giá và cải thiện quá trình truy xuất và tạo sinh.
*   **[[Modular RAG]]**: Chia nhỏ RAG thành các module có thể tùy chỉnh.

**Các công nghệ liên quan:**
*   [[Prompt engineering]]
*   [[Vector Database]]
*   [[Thuật toán — Reranker (Cross-Encoder)|Reranker]] ([[Thuật toán — Reranker (Cross-Encoder)|Cross-Encoder]])
*   [[Query Decomposition (RAG)]]
*   [[Context Bottleneck]] (RAG giúp giảm bớt nhưng vẫn có thể gặp phải)

RAG là một trong những kỹ thuật cốt lõi để xây dựng các ứng dụng [[Large Language Model]] đáng tin cậy và hiệu quả.

## Cập nhật [2026-07-24]

Retrieval Augmented Generation (RAG) là một kỹ thuật trong [[Large Language Model]] (LLM) nhằm cải thiện độ chính xác và giảm [[Hallucination (LLM)]] bằng cách cho phép mô hình truy xuất thông tin từ một [[Knowledge base|cơ sở tri thức]] bên ngoài trước khi tạo ra câu trả lời. Thay vì chỉ dựa vào tri thức đã được mã hóa trong quá trình huấn luyện, LLM có thể "tra cứu" thông tin theo thời gian thực.

**Nguyên lý hoạt động cơ bản:**
1.  **Truy vấn (Query):** Người dùng đưa ra một truy vấn.
2.  **Truy xuất (Retrieval):** Một bộ truy xuất (retriever) tìm kiếm các tài liệu hoặc đoạn văn (chunks) liên quan nhất từ một [[Knowledge base|cơ sở tri thức]] ([[Knowledge base]]) bên ngoài (ví dụ: [[Vector Database]], [[Knowledge Graph]], hoặc các tài liệu văn bản thông thường). Quá trình này thường sử dụng [[Semantic Search]] hoặc các thuật toán như [[Thuật toán — BM25]].
3.  **Tạo sinh (Generation):** Các tài liệu được truy xuất, cùng với truy vấn ban đầu, được đưa vào LLM. LLM sau đó sử dụng thông tin này để tạo ra câu trả lời.

**Lợi ích chính:**
*   **Giảm Hallucination:** LLM có cơ sở thông tin thực tế để dựa vào, giảm khả năng tạo ra thông tin sai lệch.
*   **Cập nhật thông tin:** Có thể truy cập thông tin mới nhất mà không cần phải huấn luyện lại toàn bộ LLM.
*   **Minh bạch và có thể kiểm chứng:** Câu trả lời có thể được truy ngược về các nguồn tài liệu đã được sử xuất.
*   **Xử lý thông tin chuyên biệt:** Cho phép LLM trả lời các câu hỏi về các lĩnh vực chuyên môn hoặc dữ liệu nội bộ của tổ chức.

**Sự phát triển:**
RAG đã phát triển qua nhiều thế hệ, từ [[Naive RAG]] đơn giản đến [[Advanced RAG]] với các kỹ thuật tối ưu hóa truy xuất, và đỉnh cao là [[Modular RAG]] với kiến trúc linh hoạt. Các biến thể chuyên biệt như [[Self-RAG]], [[FLARE]], [[Corrective RAG]], [[GraphRAG]], [[Agentic RAG]], và [[Multimodal RAG]] tiếp tục mở rộng khả năng và ứng dụng của RAG.

RAG là một trong những kỹ thuật quan trọng nhất để đưa [[Large Language Model]] vào các ứng dụng thực tế, đặc biệt là trong [[Enterprise AI]] và các hệ thống [[Personal Knowledge Management]].

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: RAG (Lewis et al., 2020, Facebook AI Research) kết hợp parametric memory (pre-trained LLM) với non-parametric memory (external knowledge retrieval). Pipeline chuẩn: query → retriever (dense/sparse) → retrieved documents → generator (LLM) → answer. Giải quyết vấn đề hallucination và knowledge cutoff.