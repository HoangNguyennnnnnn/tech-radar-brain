---
type: concept
source_count: 5
sources:
- 2026-07-23_260507068_WiCER
- 2026-07-23_260609877_OnlineWiCER-Streaming
- Retrieval_augmented_generation
status: draft
summary: Phương pháp tải trước tri thức vào ngữ cảnh và lưu trữ KV Cache để loại bỏ
  chi phí và lỗi truy xuất khi suy luận.
tags:
- type/concept
updated: '2026-12-06'
aliases:
- Cache-Augmented Generation
---

# Cache-Augmented Generation (CAG)

Cache-Augmented Generation (CAG) là một khái niệm được Chan et al. [2025] hình thức hóa, mô tả một phương pháp trong đó toàn bộ tri thức liên quan được tải trước (preload) vào ngữ cảnh của [[Large Language Model]] và các trạng thái [[KV Cache]] kết quả được lưu trữ.

**Mục tiêu:**
Mục tiêu chính của CAG là loại bỏ hoàn toàn chi phí truy xuất (retrieval overhead) và rủi ro lỗi truy xuất (retrieval failure) bằng cách đảm bảo rằng tất cả tri thức cần thiết luôn có sẵn trong ngữ cảnh của mô hình tại thời điểm suy luận.

**Mối quan hệ với LLM Wiki:**
CAG thể hiện một trực giác tương tự như [[LLM Wiki Pattern by Andrej Karpathy]] của Karpathy, nơi tri thức được biên dịch một lần và duy trì, thay vì được suy ra lại trên mỗi truy vấn. [[Full-context KV cache inference]] là một triển khai thực tế của CAG.

**Thách thức:**
Mặc dù CAG giải quyết vấn đề lỗi truy xuất, nó vẫn kế thừa một số thách thức cố hữu của việc sử dụng ngữ cảnh dài:
*   **[[Lost in the Middle Problem]]**: Khi số lượng tài liệu trong ngữ cảnh trở nên quá lớn, LLM có thể gặp khó khăn trong việc [[Information retrieval|truy xuất thông tin]] quan trọng nằm ở giữa.
*   **[[Attention Dilution]]**: Sự chú ý của mô hình có thể bị pha loãng trên một lượng lớn token, làm giảm khả năng tập trung vào các chi tiết quan trọng.
*   **[[Compilation Gap]]**: Nếu tri thức không được biên dịch hiệu quả từ các [[Raw sources|nguồn thô]], thông tin quan trọng có thể bị mất trước khi được đưa vào ngữ cảnh.

**Liên quan:** [[LLM Wiki Pattern by Andrej Karpathy]], [[Full-context KV cache inference]], [[KV Cache]], [[Retrieval Augmented Generation]], [[Lost in the Middle Problem]], [[Attention Dilution]], [[Compilation Gap]], [[Large Language Model]].

## Liên quan
- [[PagedAttention]]
- [[Embedding Cache]]
- [[Nén KV Cache]]
- [[Generation-time correction (LLM)]]
- [[Augmentation (LLM)]]
- [[Structured Knowledge Compilation]]
- [[GraphRAG]]
- [[Multi-hop Question Answering (QA)]]
- [[Chain-of-Verification (CoVe)]]
- [[Modular RAG]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[KV Cache Sharing and Disaggregation]]
- [[KV Cache Optimization]]

## Cập nhật [2026-07-23]

Cache-Augmented Generation (CAG) là một phương pháp được Chan et al. giới thiệu vào năm 2025, nhằm cải thiện hiệu suất của [[Large Language Model|LLM]] bằng cách điền trước [[KV Cache]] của mô hình với tri thức đã biên dịch. Nó được đề cập trong ngữ cảnh của [[Streaming Knowledge Compilation]] như một phương pháp liên quan đến các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]].

**Đặc điểm chính:**
*   **Điền trước [[KV Cache]]:** Giống như các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]], Cache-Augmented Generation (CAG) tập trung vào việc tải tri thức liên quan vào [[KV Cache]] của [[Large Language Model|LLM]] trước khi quá trình tạo sinh bắt đầu.
*   **Tăng tốc độ suy luận:** Mục tiêu chính là loại bỏ độ trễ truy xuất (retrieval latency) thường gặp trong các hệ thống [[Retrieval Augmented Generation|RAG]] bằng cách làm cho tri thức có sẵn ngay lập tức trong bộ nhớ của mô hình.
*   **Suy luận có căn cứ:** Bằng cách cung cấp ngữ cảnh tri thức phong phú trực tiếp vào [[KV Cache]], Cache-Augmented Generation (CAG) giúp [[Large Language Model|LLM]] tạo ra các câu trả lời chính xác và có căn cứ hơn.

**So sánh với [[Retrieval Augmented Generation|RAG]]:**
Cache-Augmented Generation (CAG) và các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] được xem là một giải pháp thay thế cho [[Retrieval Augmented Generation|RAG]].
*   **RAG:** Truy xuất tài liệu tại thời điểm truy vấn, gây ra độ trễ.
*   **CAG/LLM Wiki:** Biên dịch corpus thành tri thức và điền trước [[KV Cache]], đổi chi phí biên dịch lấy tốc độ suy luận nhanh hơn.

**Liên quan đến [[Streaming Knowledge Compilation]]:**
Cache-Augmented Generation (CAG) được liệt kê trong phần "Related Work" (Công việc liên quan) của nghiên cứu về [[Streaming Knowledge Compilation]] và [[Online WiCER]].
*   **Nền tảng cho [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]]:** Cache-Augmented Generation (CAG) là một trong những công trình đặt nền móng cho ý tưởng về các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] biên dịch tri thức.
*   **Giả định corpus tĩnh:** Tuy nhiên, giống như [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] truyền thống, Cache-Augmented Generation (CAG) cũng ngụ ý giả định một corpus tĩnh. [[Streaming Knowledge Compilation]] và [[Online WiCER]] mở rộng khái niệm này để giải quyết vấn đề các corpus thông tin thay đổi liên tục, nơi việc duy trì tính cập nhật của [[KV Cache]] là một thách thức lớn.

Cache-Augmented Generation (CAG) là một bước tiến quan trọng trong việc tối ưu hóa hiệu suất của [[Large Language Model|LLM]] bằng cách quản lý tri thức trong bộ nhớ, và [[Streaming Knowledge Compilation]] tiếp tục phát triển ý tưởng này để giải quyết các thách thức của dữ liệu động.

## Cập nhật [2026-07-26]

## Cập nhật từ truy vấn (Reactive CEGAR)

> Câu hỏi: cụ thể hơn

**Fact đã pin:**
- WiCER là một [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] lặp lại lấy cảm hứng từ [[CEGAR (Counterexample-Guided Abstraction Refinement)]] để đóng "[[Compilation Gap]]" bằng cách đánh giá wiki qua các diagnostic probes và ép buộc bảo toàn các facts bị mất.
- Trong các thử nghiệm trên 17 chủ đề [[RepLiQA]], WiCER giúp phục hồi 80% chất lượng bị mất do biên dịch mù quáng và giảm 55% tỷ lệ lỗi thảm khốc (catastrophic failures).
- Một nghiên cứu ablation xác nhận rằng sự cải thiện của WiCER đến từ việc chẩn đoán có mục tiêu (targeted diagnosis, +0.95 điểm) thay vì chỉ ghim thông tin một cách ngẫu nhiên (generic pinning, +0.16 điểm).

WiCER: Wiki-memory Compile, Evaluate, Refine
Iterative Knowledge Compilation for LLM Wiki
Systems
Juan M. Huerta
Zinnia Tech Solutions
600 Steamboat Road
Greenwich, CT 06830, USA
juan.huerta@zinnia.com
Abstract
out catastrophically discarding critical facts. We characterize this gap across 17
fails entirely (2.14–2.32 vs. 3.46, 53–60% catastrophic failure rate). To address the
(CEGAR) that closes this gap. WiCER evaluates compiled wikis against diagnostic
are released for reproducible research.
1 Introduction
generation (RAG) Lewis et al. [2020], Gao et al. [2024] addresses grounding by retrieving relevant
the retriever fails.
asCache-Augmented Generation(CAG) Chan et al. [2025]: preload all knowledge into the context
and cache the resulting KV states.
Preprint.

loss.
information when retrieval fails.
(Section 4).