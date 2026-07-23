---
source_count: 2
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Cache-Augmented Generation (CAG)

[[Cache-Augmented Generation (CAG)]] là một khái niệm được Chan et al. [2025] hình thức hóa, mô tả một phương pháp trong đó toàn bộ tri thức liên quan được tải trước (preload) vào ngữ cảnh của [[Large Language Model]] và các trạng thái [[KV Cache]] kết quả được lưu trữ.

**Mục tiêu:**
Mục tiêu chính của CAG là loại bỏ hoàn toàn chi phí truy xuất (retrieval overhead) và rủi ro lỗi truy xuất (retrieval failure) bằng cách đảm bảo rằng tất cả tri thức cần thiết luôn có sẵn trong ngữ cảnh của mô hình tại thời điểm suy luận.

**Mối quan hệ với LLM Wiki:**
CAG thể hiện một trực giác tương tự như [[LLM Wiki Pattern by Andrej Karpathy]] của Karpathy, nơi tri thức được biên dịch một lần và duy trì, thay vì được suy ra lại trên mỗi truy vấn. [[Full-context KV cache inference]] là một triển khai thực tế của CAG.

**Thách thức:**
Mặc dù CAG giải quyết vấn đề lỗi truy xuất, nó vẫn kế thừa một số thách thức cố hữu của việc sử dụng ngữ cảnh dài:
*   **[[Lost in the Middle Problem]]**: Khi số lượng tài liệu trong ngữ cảnh trở nên quá lớn, LLM có thể gặp khó khăn trong việc truy xuất thông tin quan trọng nằm ở giữa.
*   **[[Attention Dilution]]**: Sự chú ý của mô hình có thể bị pha loãng trên một lượng lớn token, làm giảm khả năng tập trung vào các chi tiết quan trọng.
*   **[[Information Loss (Compilation)]]**: Nếu tri thức không được biên dịch hiệu quả từ các nguồn thô, thông tin quan trọng có thể bị mất trước khi được đưa vào ngữ cảnh.

**Liên quan:** [[LLM Wiki Pattern by Andrej Karpathy]], [[Full-context KV cache inference]], [[KV Cache]], [[Retrieval Augmented Generation]], [[Lost in the Middle Problem]], [[Attention Dilution]], [[Information Loss (Compilation)]], [[Large Language Model]].

## Liên quan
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

[[Cache-Augmented Generation (CAG)]] là một phương pháp được Chan et al. giới thiệu vào năm 2025, nhằm cải thiện hiệu suất của [[Large Language Model|LLM]] bằng cách điền trước [[KV Cache]] của mô hình với tri thức đã biên dịch. Nó được đề cập trong ngữ cảnh của [[Streaming Knowledge Compilation]] như một phương pháp liên quan đến các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]].

**Đặc điểm chính:**
*   **Điền trước [[KV Cache]]:** Giống như các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]], [[Cache-Augmented Generation (CAG)]] tập trung vào việc tải tri thức liên quan vào [[KV Cache]] của [[Large Language Model|LLM]] trước khi quá trình tạo sinh bắt đầu.
*   **Tăng tốc độ suy luận:** Mục tiêu chính là loại bỏ độ trễ truy xuất (retrieval latency) thường gặp trong các hệ thống [[Retrieval Augmented Generation|RAG]] bằng cách làm cho tri thức có sẵn ngay lập tức trong bộ nhớ của mô hình.
*   **Suy luận có căn cứ:** Bằng cách cung cấp ngữ cảnh tri thức phong phú trực tiếp vào [[KV Cache]], [[Cache-Augmented Generation (CAG)]] giúp [[Large Language Model|LLM]] tạo ra các câu trả lời chính xác và có căn cứ hơn.

**So sánh với [[Retrieval Augmented Generation|RAG]]:**
[[Cache-Augmented Generation (CAG)]] và các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] được xem là một giải pháp thay thế cho [[Retrieval Augmented Generation|RAG]].
*   **RAG:** Truy xuất tài liệu tại thời điểm truy vấn, gây ra độ trễ.
*   **CAG/LLM Wiki:** Biên dịch corpus thành tri thức và điền trước [[KV Cache]], đổi chi phí biên dịch lấy tốc độ suy luận nhanh hơn.

**Liên quan đến [[Streaming Knowledge Compilation]]:**
[[Cache-Augmented Generation (CAG)]] được liệt kê trong phần "Related Work" (Công việc liên quan) của nghiên cứu về [[Streaming Knowledge Compilation]] và [[Online WiCER]].
*   **Nền tảng cho [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]]:** [[Cache-Augmented Generation (CAG)]] là một trong những công trình đặt nền móng cho ý tưởng về các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] biên dịch tri thức.
*   **Giả định corpus tĩnh:** Tuy nhiên, giống như [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] truyền thống, [[Cache-Augmented Generation (CAG)]] cũng ngụ ý giả định một corpus tĩnh. [[Streaming Knowledge Compilation]] và [[Online WiCER]] mở rộng khái niệm này để giải quyết vấn đề các corpus thông tin thay đổi liên tục, nơi việc duy trì tính cập nhật của [[KV Cache]] là một thách thức lớn.

[[Cache-Augmented Generation (CAG)]] là một bước tiến quan trọng trong việc tối ưu hóa hiệu suất của [[Large Language Model|LLM]] bằng cách quản lý tri thức trong bộ nhớ, và [[Streaming Knowledge Compilation]] tiếp tục phát triển ý tưởng này để giải quyết các thách thức của dữ liệu động.