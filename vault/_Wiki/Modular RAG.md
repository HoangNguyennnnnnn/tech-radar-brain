---
source_count: 2
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-07-23_220513147_Matryoshka|2026-07-23 220513147 Matryoshka]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-23'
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

[[Matryoshka Representations]] là các biểu diễn linh hoạt, đa dung lượng (multi-fidelity) được tạo ra thông qua kỹ thuật [[Matryoshka Representation Learning (MRL)]]. Chúng được thiết kế để chứa đựng thông tin ở nhiều mức độ chi tiết khác nhau trong cùng một vector embedding duy nhất.

**Đặc điểm:**
*   **Cấu trúc lồng nhau (Nested Structure):** Tương tự như búp bê [[Thuật toán — Embeddings (EmbeddingGemma)|Matryoshka]], các m-chiều đầu tiên của một [[Matryoshka Representations]] là một vector chiều thấp giàu thông tin. Điều đáng chú ý là vector này có độ chính xác tương đương với một biểu diễn m-chiều được huấn luyện độc lập, nhưng không tốn thêm chi phí huấn luyện.
*   **[[Coarse-to-fine representations]]:** Lượng thông tin trong biểu diễn tăng lên theo số chiều được sử dụng, tạo ra một biểu diễn từ thô đến tinh. Điều này có nghĩa là các chiều đầu tiên cung cấp thông tin tổng quát, trong khi việc bổ sung thêm chiều sẽ cung cấp các chi tiết tinh tế hơn.
*   **Đa dung lượng (Multi-fidelity):** [[Matryoshka Representations]] cung cấp sự linh hoạt và đa dung lượng mong muốn, cho phép hệ thống lựa chọn số chiều phù hợp nhất dựa trên các ràng buộc về tài nguyên và yêu cầu độ chính xác của tác vụ.

**Triển khai (Deployment):**
Nhờ các đặc tính này, [[Matryoshka Representations]] cho phép [[Adaptive Deployment (MRL)]] mà không cần thêm chi phí huấn luyện hoặc triển khai đáng kể. Chúng đảm bảo sự cân bằng gần tối ưu giữa độ chính xác và chi phí tính toán (accuracy-vs-compute trade-off), làm cho chúng trở thành một thành phần lý tưởng cho các hệ thống [[Machine Learning]] trong thế giới thực.

## Liên quan
- [[Query Decomposition (RAG)]]
- [[Query Decomposition for RAG- Balancing Exploration-Exploitation]]
- [[Adaptive Retrieval (MRL)]]
- [[Cache-Augmented Generation (CAG)]]
- [[Structured Knowledge Compilation]]
- [[Corrective RAG]]