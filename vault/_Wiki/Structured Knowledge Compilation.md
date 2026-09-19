---
source_count: 2
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
summary: Phương pháp tổ chức tài liệu thành các biểu diễn trung gian như cây hoặc
  đồ thị để tăng hiệu quả truy xuất và tạo sinh cho LLM.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# Structured Knowledge Compilation

Structured Knowledge Compilation là một phương pháp tổ chức tài liệu thành các biểu diễn trung gian phong phú hơn (richer intermediate representations) trước khi truy xuất hoặc tạo sinh bởi [[Large Language Model]]. Mục tiêu là tạo ra một cấu trúc tri thức có tổ chức, dễ truy cập và hiệu quả hơn.

**Các phương pháp tiêu biểu:**
*   **RAPTOR (Sarthi et al. [2024]):** Đệ quy nhóm (recursively clusters) và tóm tắt các đoạn tài liệu thành một cấu trúc cây, cho phép [[Information retrieval|truy xuất thông tin]] ở nhiều cấp độ trừu tượng khác nhau.
*   **[[GraphRAG]] (Edge et al. [2024]):** Trích xuất các đồ thị thực thể-quan hệ (entity-relation graphs) từ tài liệu và tạo ra các bản tóm tắt cộng đồng (community summaries), hỗ trợ các truy vấn toàn cầu có thể trải rộng nhiều tài liệu.
*   **Tóm tắt phân cấp cổ điển (Classical hierarchical summarization) (Chang et al. [2023]):** Xây dựng các bản tóm tắt từ dưới lên (bottom-up) với độ chi tiết tăng dần.

**Điểm khác biệt của WiCER:**
Các phương pháp Structured Knowledge Compilation truyền thống thường tạo ra các biên dịch tĩnh (static compilations); một khi cấu trúc (cây, đồ thị, hệ thống phân cấp tóm tắt) được xây dựng, nó sẽ cố định. [[WiCER]] khác biệt ở hai khía cạnh chính:
1.  **Mục tiêu tạo phẩm:** [[WiCER]] nhắm mục tiêu đến một tạo phẩm wiki phẳng (flat wiki artifact) được tối ưu hóa đặc biệt cho việc phục vụ [[KV Cache]], thay vì một chỉ mục truy xuất.
2.  **Cơ chế phản hồi lặp lại:** [[WiCER]] đóng vòng lặp bằng cách đánh giá tạo phẩm đã biên dịch dựa trên các thăm dò chẩn đoán (diagnostic probes) và tinh chỉnh nó một cách lặp lại thông qua [[Fact Pinning]]. Đây là một cơ chế phản hồi vắng mặt trong hầu hết các quy trình biên dịch tĩnh.

**Liên quan:** [[WiCER]], [[GraphRAG]], [[Knowledge Graph]], [[KV Cache]], [[Large Language Model]], [[Retrieval Augmented Generation]].

## Liên quan
- [[Semantic Search]]
- [[Information retrieval]]
- [[Mem0]]
- [[Gemini vs. Genkit JSON Parsing]]
- [[Community structure]]
- [[Synthetic Data & Fine-tuning (Knowledge Bases)]]
- [[Context Reconstruction Task]]
- [[Latent Context Compilation]]
- [[Cache-Augmented Generation (CAG)]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Knowledge base]]
- [[Awesome LLM Knowledge Bases]]
- [[Knowledge Integration (AI)]]
- [[Modular RAG]]
- [[Sentence-BERT]]
- [[KV Cache Optimization]]
- [[Wiki Compiler]]
- [[Compilation Gap]]
- [[RepLiQA]]

## Cập nhật [2026-07-23]

[[Streaming Knowledge Compilation]] là một khuôn khổ được định nghĩa để giải quyết vấn đề các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] truyền thống giả định một corpus tĩnh, điều này không đúng trong các miền thông tin thay đổi liên tục. Mục tiêu là duy trì một wiki đã được biên dịch (compiled wiki) với ngân sách token cố định, đối mặt với các truy vấn trong tương lai không biết trước, nhằm giảm thiểu "cumulative regret" (tổn thất tích lũy) so với một oracle có khả năng nhìn trước hoàn hảo.

**Vấn đề:**
Các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] biên dịch tri thức vào các [[KV Cache]] được điền trước để suy luận hiệu quả, nhưng chúng giả định một corpus tĩnh. Giả định này thất bại khi thông tin cơ bản liên tục phát triển, dẫn đến wiki bị lỗi thời trước khi được truy vấn. Thách thức không chỉ là cập nhật mà còn là quyết định tài liệu nào trong số hàng trăm tài liệu hàng ngày cần được tích hợp trong một ngân sách token cố định.

**Giải pháp:**
Khái niệm cốt lõi là sử dụng một [[Materiality Signal (ϕt)]] để đánh giá tầm quan trọng thông tin của tài liệu, cho phép ghim (pinning) chủ động các sự kiện quan trọng trước khi có truy vấn. Điều này biến vòng lặp tinh chỉnh của [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] từ chẩn đoán phản ứng thành bảo trì tri thức chủ động, dựa trên dự đoán.

**Các thành phần chính:**
*   **Document Stream:** Dòng tài liệu liên tục.
*   **Fixed Token Budget:** Ngân sách token cố định để duy trì wiki.
*   **Unknown Future Queries:** Các truy vấn trong tương lai không biết trước tại thời điểm nạp dữ liệu.
*   **[[Materiality Signal (ϕt)]]:** Tín hiệu ϕt(k, n)∈[0,1] đánh giá tầm quan trọng thông tin của tài liệu n cho thực thể k tại thời điểm t, đóng vai trò là proxy cho sự liên quan của truy vấn, cho phép ghim chủ động trước khi truy vấn đến.
*   **Minimizing Cumulative Regret:** Mục tiêu tối ưu hóa so với một oracle có khả năng nhìn trước hoàn hảo.

**Thuật toán liên quan:**
[[Online WiCER]] là một thuật toán cụ thể triển khai khuôn khổ [[Streaming Knowledge Compilation]].

**Ứng dụng:**
Khuôn khổ này đã được minh họa trong hai lĩnh vực:
1.  **Tài chính:** [[Materiality Signal (ϕt)]] là [[Abnormal Stock Volatility]] được dự đoán bởi một classification head của [[Llama 3.1 8B]].
2.  **Wikipedia:** [[Materiality Signal (ϕt)]] là [[Abnormal Edit Ratio (AER)]].

**Đánh giá:**
[[Regret Analysis (Online WiCER)]] được xác định là thước đo đánh giá đáng tin cậy cho các hệ thống tri thức đã biên dịch, đặc biệt khi [[LLM-as-judge confound]] xuất hiện với các sự kiện sau huấn luyện.

[[Streaming Knowledge Compilation]] mở rộng [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] sang môi trường dữ liệu streaming, cung cấp một giải pháp mạnh mẽ cho việc quản lý tri thức trong các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] động.