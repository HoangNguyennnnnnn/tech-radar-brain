---
type: note
source_count: 3
sources:
- 2026-06-21_SOTA_RAG_Variants_Overview
- 2026-07-23_220513147_Matryoshka
status: review
tags:
- type/note
updated: '2026-10-03'
summary: Modular RAG là kiến trúc RAG thế hệ thứ ba, phân rã pipeline tuyến tính thành
  các module độc lập, linh hoạt như khối LEGO để tối ưu hóa truy xuất.
aliases: []
---

# Modular RAG

**Modular RAG** (arXiv 2407.21059, Yunfan Gao et al.) là thế hệ thứ ba của [[Retrieval Augmented Generation]], đại diện cho một kiến trúc linh hoạt, có thể tái cấu hình giống như các khối LEGO. Nó phá vỡ pipeline tuyến tính cứng nhắc của [[RAG truyền thống]] bằng cách phân rã hệ thống thành các module độc lập có thể sắp xếp lại một cách linh hoạt để phù hợp với các tác vụ và yêu cầu cụ thể.

## Ba thế hệ RAG

Sự phát triển của RAG được chia thành ba thế hệ chính:

1. **[[Naive RAG]]**: Pipeline tuyến tính đơn giản: Index → Retrieve → Generate.
   - Công thức: $y = \text{LLM}([D_q, q])$ trong đó $D_q = \text{top-}k$ chunks dựa trên [[Cosine similarity]].
   - Hạn chế: Hiểu câu hỏi nông cạn (shallow query understanding), nhiễu truy xuất (retrieval noise), pipeline cứng nhắc (rigid pipeline).
2. **[[Advanced RAG]]**: Tối ưu hóa quá trình truy xuất bằng cách bổ sung tiền xử lý (Pre-retrieval) và hậu xử lý (Post-retrieval).
   - *Pre-retrieval*: Query Rewriting (RRR) viết lại truy vấn bằng LM nhỏ (như T5-large) kết hợp [[Học tăng cường]] (RL); HyDE tạo tài liệu giả định rồi dùng embedding của nó để truy xuất; Query Expansion [[Query Expansion (RAG)|mở rộng truy vấn]] thành nhiều sub-queries.
   - *Post-retrieval*: Re-ranking (sắp xếp lại kết quả); [[Chunk Compression (RAG)]] loại bỏ token dư thừa (như [[LLMLingua]]); [[Small-to-Big Retrieval]] (truy xuất các chunk nhỏ nhưng cung cấp các chunk lớn hơn cho quá trình sinh).
3. **Modular RAG**: Kiến trúc dạng LEGO cho phép cấu hình linh hoạt và tái cấu trúc pipeline dễ dàng.

---

## Kiến trúc 3 tầng
| Tầng | Tên | Mô tả | Ví dụ |
|---|---|---|---|
| L1 | **Module** (M) | Các khối chức năng lớn, các giai đoạn cốt lõi trong hệ thống. | Indexing, Pre-retrieval, Retrieval, Post-retrieval, Generation, Orchestration, Đánh giá |
| L2 | **Sub-module** | Các chức năng con chuyên biệt trong mỗi module. | Query Rewriting, HyDE, Re-ranking, Query Expansion, [[Chunk Compression (RAG)]], Query Decomposition |
| L3 | **Operator** | Các hàm thực thi, thuật toán hoặc thao tác cơ bản cụ thể. | [[Cosine similarity]] cho truy xuất, [[LLMLingua]] cho nén chunk, [[Thuật toán — Reranker (Cross-Encoder)|reranker]], compressor... |

---

## 6 Flow Patterns
Để quản lý sự tương tác giữa các module, các mẫu luồng (**[[Modular RAG Flow Patterns]]**) được định nghĩa bao gồm:
- **Linear**: Tuần tự, đơn giản nhất. Phù hợp QA cơ bản.
- **Conditional**: Routing module quyết định pipeline nào dựa trên loại query (metadata routing / semantic routing).
- **Branching**: Nhiều nhánh retrieval/generation chạy song song, kết quả tổng hợp (fusion retrieval).
- **Looping**: Retrieval lặp nhiều vòng (ví dụ: [[FLARE]], [[Self-RAG]]).
- **Tuning**: Fine-tune retriever, generator, hoặc cả hai (dual fine-tuning như RA-DIT).
- **Hierarchical**: Cấu trúc phân cấp để quản lý các luồng phức tạp.

---

## Các biến thể chuyên biệt SOTA & Hướng phát triển

Kiến trúc Modular RAG cho phép tích hợp và xây dựng các giải pháp RAG tiên tiến:

- **[[Self-RAG]]**: Huấn luyện LLM tạo các reflection tokens: `[Retrieve]`, `[IsREL]`, `[IsSUP]`, `[IsUSE]`. Ưu điểm là không thực hiện truy xuất khi không cần thiết, nhưng nhược điểm là yêu cầu fine-tuning.
- **[[FLARE]] (Forward-Looking Active Retrieval)**: Thực hiện lặp có điều kiện: sinh câu → nếu xuất hiện token có xác suất thấp → kích hoạt truy xuất (trigger retrieval) → sinh lại (regenerate).
- **[[Corrective RAG]] (CRAG)**: Đánh giá chất lượng sau khi truy xuất: nếu điểm số (score) cao → sử dụng; thấp → tìm kiếm trên web; mơ hồ → kết hợp cả hai nguồn.
- **[[GraphRAG|Graph RAG]]**: Tích hợp [[Knowledge Graph]] để khai thác kết nối thực thể (Node Connectivity), tri thức phân cấp (Hierarchical Knowledge), và suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]] ([[Thuật toán — Multi-hop & Bandit|Multi-hop]] Reasoning). [[GFM-RAG]] sử dụng Graph Foundation Model cho phép graph retrieval có khả năng generalize qua nhiều domain khác nhau.
- **[[Agentic RAG]]**: Nhúng các autonomous AI agents vào pipeline RAG. Phân loại theo [[Agentic RAG Taxonomy]] bao gồm: Single-Agent Router, Multi-Agent, Hierarchical, Corrective Agentic, và Graph-Based Agentic, hoạt động dựa trên 4 design patterns chính: Reflection, Planning, Tool Use, và Multi-Agent Collaboration.
- **[[A-RAG]] (2026)**: Sử dụng các giao diện truy xuất phân cấp (hierarchical retrieval interfaces), tận dụng khả năng reasoning của các [[Frontier LLMs]].
- **[[Multimodal RAG]] (MRAG)**: Xử lý đồng thời văn bản, hình ảnh và video.
- **[[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)|HM-RAG]]**: Hierarchical Multi-Agent [[Multimodal RAG]] — sự hội tụ của nhiều xu hướng SOTA.

### Hướng nghiên cứu nổi bật:
- **[[RAG-RL]]**: Áp dụng Curriculum learning để huấn luyện đồng thời cả retriever lẫn generator.
- **[[Stable-RAG]]**: Giải quyết hiện tượng ảo tưởng (hallucination) gây ra bởi thứ tự sắp xếp của các tài liệu.
- **[[RAG-MCP]]**: Giải quyết vấn đề phình to prompt ([[Prompt Bloat]]) khi phải lựa chọn từ hàng ngàn công cụ (tools).
- **[[MASS-RAG]]**: Sử dụng tổng hợp đa tác nhân (Multi-agent synthesis) để xử lý ngữ cảnh bị nhiễu.

---

## Vị trí trong hệ sinh thái RAG
Modular RAG là bước trung gian quan trọng giữa [[Advanced RAG]] (chỉ thêm pre/post processing) và [[Agentic RAG]] (nhúng autonomous agents). Nó mở đường cho kiến trúc linh hoạt, tái cấu hình theo từng use case.

Đối lập với pattern **[[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]**: Modular RAG vẫn thực hiện tra-cứu-lại cho mỗi query; trong khi [[Cache-Augmented Generation (CAG)]] hoặc các phương pháp biên dịch kiến thức khác cố gắng giảm thiểu việc này bằng cách biên dịch kiến thức một lần.

---

## Nguồn
- [[Retrieval Augmented Generation]] — nền tảng
- Paper gốc: [arXiv 2407.21059](https://alphaxiv.org/abs/2407.21059) (Modular RAG)
- [arXiv 2501.09136](https://alphaxiv.org/abs/2501.09136) ([[Agentic RAG]])
- [arXiv 2506.05690](https://alphaxiv.org/abs/2506.05690) ([[GraphRAG|Graph RAG]])
- [arXiv 2502.01113](https://alphaxiv.org/abs/2502.01113) ([[GFM-RAG]])
- [arXiv 2602.03442](https://alphaxiv.org/abs/2602.03442) ([[A-RAG]])
- [arXiv 2504.08748](https://alphaxiv.org/abs/2504.08748) (MRAG)
- [arXiv 2504.12330](https://alphaxiv.org/abs/2504.12330) (HM-RAG)
- [arXiv 2503.12759](https://alphaxiv.org/abs/2503.12759) ([[RAG-RL]])
- [arXiv 2601.02993](https://alphaxiv.org/abs/2601.02993) ([[Stable-RAG]])
- [arXiv 2505.03275](https://alphaxiv.org/abs/2505.03275) ([[RAG-MCP]])
- [arXiv 2604.18509](https://alphaxiv.org/abs/2604.18509) ([[MASS-RAG]])

---

## Liên quan
- [[Query Rewriting (RAG)]]
- [[Re-ranking (RAG)]]
- [[RAG truyền thống]]
- [[A-RAG]]
- [[Agentic RAG Taxonomy]]
- [[Cache-Augmented Generation (CAG)]]
- [[Matryoshka Representation Learning (MRL)]]

[[Matryoshka Representation Learning (MRL)]]
Aditya Kusupati∗ †⋄, Gantavya Bhatt∗†, Aniket Rege∗†,
Matthew Wallingford†, Aditya Sinha⋄, Vivek Ramanujan†, William Howard-Snyder†,
Kaifeng Chen⋄, Sham Kakade‡, Prateek Jain⋄ and Ali Farhadi†
†University of Washington, ⋄Google Research, ‡Harvard University
{kusupati,ali}@cs.washington.edu, prajain@google.com
Abstract
Learned representations are a central component in modern ML systems, serv-
ing a multitude of downstream tasks. When training such representations, it
is often the case that computational and statistical constraints for each down-
stream task are unknown. In this context, rigid fixed-capacity representations
can be either over or under-accommodating to the task at hand. This leads us
to ask: can we design a flexible representation that can adapt to multiple down-
stream tasks with varying computational resources? Our main contribution is
[[Matryoshka Representation Learning (MRL)]]([[Matryoshka Representation Learning (MRL)|MRL]]) which encodes information at
different granularities and allows a single embedding to adapt to the computational
constraints of downstream tasks. MRL minimally modifies existing representation
learning pipelines and imposes no additional cost during inference and deployment.
MRL learns [[Coarse-to-fine representations]] that are at least as accurate and rich as
independently trained low-dimensional representations. The flexibility within the
learned [[Thuật toán — Embeddings (EmbeddingGemma)|Matryoshka]] Representationsoffer: (a) up to 14× smaller embedding
size for [[ImageNet Benchmark and Datasets|ImageNet-1K]] classification at the same level of accuracy; (b) up to 14×
real-world speed-ups for large-scale retrieval on ImageNet-1K and 4K; and (c) up
to 2% accuracy improvements for long-tail few-shot classification, all while being
as robust as the original representations. Finally, we show that MRL extends seam-
lessly to web-scale datasets (ImageNet, JFT) across various modalities – vision
(ViT, ResNet), vision + language (ALIGN) and language (BERT).MRL code and
pretrained models are open-sourced at https://github.com/RAIVNLab/MRL.
1 Introduction
Learned representations [57] are fundamental building blocks of real-world ML systems [ 66, 91].
Trained once and frozen, d-dimensional representations encode rich information and can be used
to perform multiple downstream tasks [4]. The deployment of deep representations has two steps:
(1) an expensive yet constant-cost forward pass to compute the representation [29] and (2) utilization
of the representation for downstream applications [50, 89]. Compute costs for the latter part of the
pipeline scale with the embedding dimensionality as well as the data size (N) and label space (L).
At web-scale [15, 85] this utilization cost overshadows the feature computation cost. The rigidity in
these representations forces the use of high-dimensional embedding vectors across multiple tasks
despite the varying resource and accuracy constraints that require flexibility.
Human perception of the natural world has a naturally coarse-to-fine granularity [28, 32]. However,
perhaps due to the inductive bias of gradient-based training [84], deep learning models tend to diffuse
“information” across the entire representation vector. The desired elasticity is usually enabled in the
existing flat and fixed representations either through training multiple low-dimensional models [29],
jointly optimizing sub-networks of varying capacity [9, 100] or post-hoc compression [38, 60]. Each
of these techniques struggle to meet the requirements for adaptive large-scale deployment either
∗Equal contribution – AK led the project with extensive support from GB and AR for experimentation.
36th Conference on Neural Information Processing Systems (NeurIPS 2022).
arXiv:2205.13147v4  [cs.LG]  8 Feb 2024

due to training/maintenance overhead, numerous expensive forward passes through all of the data,
storage and memory cost for multiple copies of encoded data, expensive on-the-fly feature selection
or a significant drop in accuracy. By encoding coarse-to-fine-grained representations, which are as
accurate as the independently trained counterparts, we learn with minimal overhead a representation
that can be deployed adaptively at no additional cost during inference.
We introduce
 [[Matryoshka Representation Learning (MRL)]](MRL) to induce flexibility in the learned
representation. MRL learns representations of varying capacities within the same high-dimensional
vector through explicit optimization of O(log(d)) lower-dimensional vectors in a nested fashion,
hence the name [[Thuật toán — Embeddings (EmbeddingGemma)|Matryoshka]]. MRL can be adapted to any existing representation pipeline and
is easily extended to many standard tasks in [[Thị giác Máy tính|computer vision]] and natural language processing.
Figure 1 illustrates the core idea of Matryoshka Representation Learning(MRL) and the adaptive
deployment settings of the learned [[Matryoshka Representation Learning (MRL)]].
Adaptive Retrieval
ShortlistingRe-ranking
Adaptive Classification
TrainingInference
<latexit sha1_base64="eh9hk+peBkdsPY6v+r4rONmxYLY=">AAAB7nicbVBNSwMxEJ2tX7V+VT16CRbBU9kVoR6LXjxWsB/QLiWbZtvQbBKSrFCW/ggvHhTx6u/x5r8x2+5BWx8MPN6bYWZepDgz1ve/vdLG5tb2Tnm3srd/cHhUPT7pGJlqQttEcql7ETaUM0HblllOe0pTnEScdqPpXe53n6g2TIpHO1M0TPBYsJgRbJ3UHUjFU1MZVmt+3V8ArZOgIDUo0BpWvwYjSdKECks4NqYf+MqGGdaWEU7nlUFqqMJkise076jACTVhtjh3ji6cMkKx1K6ERQv190SGE2NmSeQ6E2wnZtXLxf+8fmrjmzBjQqWWCrJcFKccWYny39GIaUosnzmCiWbuVkQmWGNiXUJ5CMHqy+ukc1UP/HrwcF1r3hZxlOEMzuESAmhAE+6hBW0gMIVneIU3T3kv3rv3sWwtecXMKfyB9/kDBrKPWQ==</latexit>
<latexit sha1_base64="szvlzTDYQEH5M/GSBtp0D9XaTiU=">AAAB/HicbVDLSsNAFL2pr1pf0S7dDBahbkoiguKq6MaFiwr2AW0Ik8m0HTp5MDMRYqi/4saFIm79EHf+jZM2C209MHA4517umePFnEllWd9GaWV1bX2jvFnZ2t7Z3TP3DzoySgShbRLxSPQ8LClnIW0rpjjtxYLiwOO0602uc7/7QIVkUXiv0pg6AR6FbMgIVlpyzeogwGpMMEe39Uc3sy/96Ylr1qyGNQNaJnZBalCg5ZpfAz8iSUBDRTiWsm9bsXIyLBQjnE4rg0TSGJMJHtG+piEOqHSyWfgpOtaKj4aR0C9UaKb+3shwIGUaeHoyjyoXvVz8z+snanjhZCyME0VDMj80TDhSEcqbQD4TlCieaoKJYDorImMsMFG6r4ouwV788jLpnDZsq2HfndWaV0UdZTiEI6iDDefQhBtoQRsIpPAMr/BmPBkvxrvxMR8tGcVOFf7A+PwBd6WT/A==</latexit> <latexit sha1_base64="EDzxxYGdFHE0OT/8r1yzvduiKkY=">AAAB/nicbVDLSsNAFL2pr1pfUXHlZrAIdVOTIiiuim5cuKhgH9CGMJlM26GTBzMToYaCv+LGhSJu/Q53/o2TNgttPTBwOOde7pnjxZxJZVnfRmFpeWV1rbhe2tjc2t4xd/daMkoEoU0S8Uh0PCwpZyFtKqY47cSC4sDjtO2NrjO//UCFZFF4r8YxdQI8CFmfEay05JoHvQCrIcEc3VYe3dS+9E9rkxPXLFtVawq0SOyclCFHwzW/en5EkoCGinAsZde2YuWkWChGOJ2UeomkMSYjPKBdTUMcUOmk0/gTdKwVH/UjoV+o0FT9vZHiQMpx4OnJLKyc9zLxP6+bqP6Fk7IwThQNyexQP+FIRSjrAvlMUKL4WBNMBNNZERligYnSjZV0Cfb8lxdJq1a1rap9d1auX+V1FOEQjqACNpxDHW6gAU0gkMIzvMKb8WS8GO/Gx2y0YOQ7+/AHxucPYdOUcQ==</latexit> <latexit sha1_base64="GlggPMD8z4lB+hiIvM4R0NcwGwo=">AAAB/nicbVDLSsNAFL2pr1pfUXHlZrAIdVMTKSiuim5cuKhgH9CGMJlM26GTBzMToYaCv+LGhSJu/Q53/o2TNgttPTBwOOde7pnjxZxJZVnfRmFpeWV1rbhe2tjc2t4xd/daMkoEoU0S8Uh0PCwpZyFtKqY47cSC4sDjtO2NrjO//UCFZFF4r8YxdQI8CFmfEay05JoHvQCrIcEc3VYe3dS+9E9rkxPXLFtVawq0SOyclCFHwzW/en5EkoCGinAsZde2YuWkWChGOJ2UeomkMSYjPKBdTUMcUOmk0/gTdKwVH/UjoV+o0FT9vZHiQMpx4OnJLKyc9zLxP6+bqP6Fk7IwThQNyexQP+FIRSjrAvlMUKL4WBNMBNNZERligYnSjZV0Cfb8lxdJ66xqW1X7rlauX+V1FOEQjqACNpxDHW6gAU0gkMIzvMKb8WS8GO/Gx2y0YOQ7+/AHxucPZN+Ucw==</latexit> <latexit sha1_base64="tEtInXKd9mqmi/oFctu/VjSe+v0=">AAAB/nicbVDLSsNAFL2pr1pfUXHlZrAIdVMTESyuim5cuKhgH9CGMJlM26GTBzMToYaCv+LGhSJu/Q53/o2TNgttPTBwOOde7pnjxZxJZVnfRmFpeWV1rbhe2tjc2t4xd/daMkoEoU0S8Uh0PCwpZyFtKqY47cSC4sDjtO2NrjO//UCFZFF4r8YxdQI8CFmfEay05JoHvQCrIcEc3VYe3dS+9E9rkxPXLFtVawq0SOyclCFHwzW/en5EkoCGinAsZde2YuWkWChGOJ2UeomkMSYjPKBdTUMcUOmk0/gTdKwVH/UjoV+o0FT9vZHiQMpx4OnJLKyc9zLxP6+bqH7NSVkYJ4qGZHaon3CkIpR1gXwmKFF8rAkmgumsiAyxwETpxkq6BHv+y4ukdVa1rap9d16uX+V1FOEQjqACNlxAHW6gAU0gkMIzvMKb8WS8GO/Gx2y0YOQ7+/AHxucPaveUdw==</latexit> <latexit sha1_base64="dyCsZ/ny7rQzKcXztjElUtg2QPg=">AAAB/3icbVDLSgMxFM3UV62vUcGNm2AR6qZORFRcFd24cFHBPqAdhkwmbUMzmSHJCHXswl9x40IRt/6GO//GTDsLrR4IHM65l3ty/JgzpR3nyyrMzS8sLhWXSyura+sb9uZWU0WJJLRBIh7Jto8V5UzQhmaa03YsKQ59Tlv+8DLzW3dUKhaJWz2KqRvivmA9RrA2kmfvdEOsBwRzeF2591J0Hhyik/GBZ5edqjMB/EtQTsogR92zP7tBRJKQCk04VqqDnFi7KZaaEU7HpW6iaIzJEPdpx1CBQ6rcdJJ/DPeNEsBeJM0TGk7UnxspDpUahb6ZzNKqWS8T//M6ie6duSkTcaKpINNDvYRDHcGsDBgwSYnmI0MwkcxkhWSAJSbaVFYyJaDZL/8lzaMqcqro5r