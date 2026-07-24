---
source_count: 3
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-07-23_220513147_Matryoshka|2026-07-23 220513147 Matryoshka]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Modular RAG

**Modular RAG** (arXiv 2407.21059, Yunfan Gao et al.) phá vỡ pipeline tuyến tính cứng nhắc của RAG truyền thống bằng cách phân rã hệ thống thành các module độc lập có thể tái cấu hình như LEGO.

## Kiến trúc 3 tầng
| Tầng | Tên | Mô tả |
|---|---|---|
| L1 | **Module** | Các giai đoạn cốt lõi: Indexing, Pre-retrieval, Retrieval, Post-retrieval, Generation, Orchestration |
| L2 | **Sub-module** | Các chức năng con trong mỗi module |
| L3 | **Operator** | Các hàm thực thi cụ thể (HyDE, [[Thuật toán — Reranker (Cross-Encoder)|reranker]], compressor...) |

## 6 Flow Patterns
- **Linear**: Tuần tự, đơn giản nhất. Phù hợp QA cơ bản.
- **Conditional**: Routing module quyết định pipeline nào dựa trên loại query (metadata routing / semantic routing).
- **Branching**: Nhiều nhánh retrieval/generation chạy song song, kết quả tổng hợp (fusion retrieval).
- **Looping**: Retrieval lặp nhiều vòng — nền tảng của [[FLARE]] và [[Self-RAG]].
- **Tuning**: Fine-tune retriever, generator, hoặc cả hai (dual fine-tuning như RA-DIT).

## Vị trí trong hệ sinh thái RAG
Modular RAG là bước trung gian quan trọng giữa Advanced RAG (chỉ thêm pre/post processing) và [[Agentic RAG]] (nhúng autonomous agents). Nó mở đường cho kiến trúc linh hoạt, tái cấu hình theo từng use case.

Đối lập với pattern **[[Large Language Model|LLM]]-Wiki** (dự án này dùng): Modular RAG vẫn tra-cứu-lại mỗi query; [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] biên dịch kiến thức MỘT LẦN.

## Nguồn
- [[Retrieval Augmented Generation]] — nền tảng
- arXiv 2407.21059

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2407.21059>

## Cập nhật [2026-07-23]

Matryoshka Representations là các biểu diễn linh hoạt, đa dung lượng (multi-fidelity) được tạo ra thông qua kỹ thuật [[Matryoshka Representation Learning (MRL)]]. Chúng được thiết kế để chứa đựng thông tin ở nhiều mức độ chi tiết khác nhau trong cùng một vector embedding duy nhất.

**Đặc điểm:**
*   **Cấu trúc lồng nhau (Nested Structure):** Tương tự như búp bê [[Thuật toán — Embeddings (EmbeddingGemma)|Matryoshka]], các m-chiều đầu tiên của một Matryoshka Representations là một vector chiều thấp giàu thông tin. Điều đáng chú ý là vector này có độ chính xác tương đương với một biểu diễn m-chiều được huấn luyện độc lập, nhưng không tốn thêm chi phí huấn luyện.
*   **[[Coarse-to-fine representations]]:** Lượng thông tin trong biểu diễn tăng lên theo số chiều được sử dụng, tạo ra một biểu diễn từ thô đến tinh. Điều này có nghĩa là các chiều đầu tiên cung cấp thông tin tổng quát, trong khi việc bổ sung thêm chiều sẽ cung cấp các chi tiết tinh tế hơn.
*   **Đa dung lượng (Multi-fidelity):** Matryoshka Representations cung cấp sự linh hoạt và đa dung lượng mong muốn, cho phép hệ thống lựa chọn số chiều phù hợp nhất dựa trên các ràng buộc về tài nguyên và yêu cầu độ chính xác của tác vụ.

**Triển khai (Deployment):**
Nhờ các đặc tính này, Matryoshka Representations cho phép [[Adaptive Deployment (MRL)]] mà không cần thêm chi phí huấn luyện hoặc triển khai đáng kể. Chúng đảm bảo sự cân bằng gần tối ưu giữa độ chính xác và chi phí tính toán (accuracy-vs-compute trade-off), làm cho chúng trở thành một thành phần lý tưởng cho các hệ thống [[Machine Learning]] trong thế giới thực.

## Liên quan
- [[Global Queries]]
- [[Reflection Tokens (Self-RAG)]]
- [[Small-to-Big Retrieval]]
- [[Hybrid Retrieval (GraphRAG)]]
- [[RAG-MCP]]
- [[Microsoft GraphRAG]]
- [[Knowledge Integration (AI)]]
- [[Query Expansion (RAG)]]
- [[Chunk Compression (RAG)]]
- [[Agentic RAG Taxonomy]]
- [[Multi-hop Question Answering (QA)]]
- [[Knowledge Graph]]
- [[Query Decomposition (RAG)]]
- [[Query Decomposition for RAG- Balancing Exploration-Exploitation]]
- [[Adaptive Retrieval (MRL)]]
- [[Cache-Augmented Generation (CAG)]]
- [[Structured Knowledge Compilation]]
- [[Corrective RAG]]

## Cập nhật [2026-07-24]

Multimodal RAG (MRAG) là một biến thể của [[Retrieval Augmented Generation]] mở rộng khả năng xử lý từ văn bản sang nhiều loại dữ liệu khác nhau, bao gồm hình ảnh và video, đồng thời.

**Mục tiêu:**
*   **Xử lý thông tin đa phương thức**: Cho phép hệ thống truy xuất và tạo sinh câu trả lời dựa trên sự kết hợp của văn bản, hình ảnh, video và các dạng dữ liệu khác.
*   **Hiểu ngữ cảnh toàn diện hơn**: Bằng cách tích hợp thông tin từ nhiều phương thức, MRAG có thể xây dựng một hiểu biết phong phú và toàn diện hơn về truy vấn và thế giới.
*   **Hỗ trợ các ứng dụng đa phương thức**: Mở rộng ứng dụng của RAG sang các lĩnh vực như mô tả hình ảnh, tóm tắt video, trả lời câu hỏi về nội dung đa phương tiện.

**Cách thức hoạt động:**
Trong Multimodal RAG, quá trình truy xuất không chỉ tìm kiếm các đoạn văn bản mà còn tìm kiếm các hình ảnh, video clip hoặc các đối tượng đa phương tiện khác có liên quan đến truy vấn. Điều này đòi hỏi:
*   **Chỉ mục đa phương thức**: [[Knowledge base|Cơ sở tri thức]] cần được lập chỉ mục không chỉ cho văn bản mà còn cho các embedding của hình ảnh và video.
*   **Truy xuất đa phương thức**: Các bộ truy xuất cần có khả năng xử lý truy vấn đa phương thức (ví dụ: truy vấn văn bản về một hình ảnh, hoặc truy vấn hình ảnh về một đoạn văn bản) và trả về các kết quả từ nhiều phương thức.
*   **Tạo sinh đa phương thức**: [[Large Language Model]] (LLM) hoặc các mô hình tạo sinh đa phương thức cần có khả năng tổng hợp thông tin từ các đầu vào đa phương thức để tạo ra câu trả lời phù hợp, có thể là văn bản, hình ảnh, hoặc sự kết hợp của cả hai.

Multimodal RAG là một lĩnh vực nghiên cứu đang phát triển nhanh chóng, tận dụng sự tiến bộ trong [[Multimodal AI]] để tạo ra các hệ thống [[Retrieval Augmented Generation]] mạnh mẽ hơn, có khả năng tương tác với thế giới thực một cách toàn diện hơn.

## Cập nhật [2026-07-24]

MASS-RAG (Multi-Agent Synthesis for Noisy Context RAG) là một hướng nghiên cứu tiên tiến trong [[Retrieval Augmented Generation]] (RAG), được đề xuất vào năm 2026, tập trung vào việc sử dụng tổng hợp đa tác nhân để xử lý ngữ cảnh nhiễu.

**Mục tiêu:**
*   **Xử lý ngữ cảnh nhiễu**: Cải thiện khả năng của hệ thống RAG trong việc tạo ra câu trả lời chính xác và đáng tin cậy ngay cả khi các tài liệu được truy xuất chứa thông tin không liên quan, mâu thuẫn hoặc chất lượng thấp.
*   **Tổng hợp thông tin hiệu quả**: Sử dụng nhiều [[AI Agent]] để phân tích, đánh giá và tổng hợp thông tin từ các nguồn nhiễu một cách có cấu trúc.
*   **Giảm Hallucination**: Giảm thiểu [[Hallucination (LLM)]] bằng cách đảm bảo rằng thông tin được sử dụng để tạo sinh đã được xác minh và làm sạch bởi các tác nhân.

**Cách thức hoạt động (khái quát):**
MASS-RAG tận dụng kiến trúc đa tác nhân (tương tự như [[Agentic RAG]]) để xử lý ngữ cảnh nhiễu. Mỗi tác nhân có thể có một vai trò chuyên biệt:
*   **Tác nhân truy xuất**: Tìm kiếm các tài liệu liên quan.
*   **Tác nhân đánh giá**: Đánh giá chất lượng, độ tin cậy và mức độ liên quan của từng tài liệu hoặc đoạn văn.
*   **Tác nhân xác minh**: Kiểm tra tính nhất quán của thông tin giữa các nguồn khác nhau, phát hiện mâu thuẫn.
*   **Tác nhân tổng hợp**: Tổng hợp thông tin đã được làm sạch và xác minh thành một ngữ cảnh mạch lạc cho [[Large Language Model]] (LLM) tạo sinh.

Bằng cách phân chia nhiệm vụ xử lý ngữ cảnh nhiễu cho nhiều tác nhân chuyên biệt, MASS-RAG có thể đạt được khả năng phục hồi và độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]] hơn so với các hệ thống RAG truyền thống. Nó là một hướng nghiên cứu quan trọng để xây dựng các hệ thống RAG mạnh mẽ hơn trong các môi trường dữ liệu thực tế, thường xuyên có nhiễu.

## Cập nhật [2026-07-24]

Modular RAG là thế hệ thứ ba của [[Retrieval Augmented Generation]], đại diện cho một kiến trúc linh hoạt, có thể tái cấu hình, giống như các khối LEGO. Thay vì một quy trình tuyến tính cố định, Modular RAG cho phép các thành phần khác nhau (module) được kết hợp và sắp xếp lại một cách linh hoạt để phù hợp với các tác vụ và yêu cầu cụ thể.

**Kiến trúc 3 tầng:**
Modular RAG được tổ chức theo ba tầng chính:
1.  **Module (M):** Các khối chức năng lớn, ví dụ: Module Truy xuất, Module Tạo sinh, Module Đánh giá.
2.  **Sub-module:** Các thành phần nhỏ hơn bên trong một Module, ví dụ: trong Module Truy xuất có thể có Sub-module [[Query Rewriting (RAG)]], Sub-module [[HyDE (RAG)]], Sub-module [[Re-ranking (RAG)]].
3.  **Operator:** Các thao tác cơ bản hoặc thuật toán cụ thể được sử dụng trong Sub-module, ví dụ: [[Cosine similarity]] cho truy xuất, [[LLMLingua]] cho nén chunk.

**Sáu Flow Pattern (Mẫu luồng):**
Để quản lý sự tương tác giữa các module, [[Modular RAG Flow Patterns]] đã được định nghĩa, bao gồm: Linear, Conditional, Branching, Looping, Tuning, và Hierarchical. Các mẫu này cho phép xây dựng các quy trình RAG phức tạp và động.

**Ưu điểm:**
*   **Linh hoạt**: Dễ dàng tùy chỉnh và thích nghi với các yêu cầu khác nhau của ứng dụng.
*   **Khả năng tái sử dụng**: Các module có thể được tái sử dụng trong nhiều cấu hình RAG khác nhau.
*   **Khả năng mở rộng**: Dễ dàng thêm các module mới hoặc cải tiến các module hiện có.
*   **Giải quyết vấn đề cụ thể**: Cho phép xây dựng các giải pháp RAG chuyên biệt như [[Self-RAG]], [[FLARE]], [[Corrective RAG]], [[GraphRAG]], [[Agentic RAG]], Multimodal RAG và [[HM-RAG]].

Modular RAG là nền tảng cho sự phát triển của các biến thể RAG tiên tiến, cho phép các nhà nghiên cứu và phát triển xây dựng các hệ thống [[Retrieval Augmented Generation]] mạnh mẽ và hiệu quả hơn.