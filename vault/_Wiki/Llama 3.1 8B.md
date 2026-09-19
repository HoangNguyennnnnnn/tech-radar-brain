---
source_count: 2
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Mô hình LLM 8 tỷ tham số được sử dụng làm backbone trong các hệ thống như Online WiCER để dự đoán tín hiệu quan trọng trong tài chính."
aliases: ["Llama-3.1-8B"]
---

# Llama 3.1 8B

Llama 3.1 8B là một phiên bản cụ thể của dòng [[Large Language Model|LLM]] Llama, với 8 tỷ tham số. Trong ngữ cảnh của [[Streaming Knowledge Compilation]] và thuật toán [[Online WiCER]], nó được sử dụng làm backbone cho việc dự đoán [[Materiality Signal (ϕt)]] trong miền tài chính.

**Vai trò trong [[Online WiCER]] (miền tài chính):**
*   **Frozen Backbone:** Llama 3.1 8B được sử dụng làm backbone đã đóng băng (frozen backbone). Điều này có nghĩa là các trọng số của mô hình cơ sở không được huấn luyện lại trong quá trình huấn luyện scorer.
*   **Classification Head:** Một classification head nhẹ được huấn luyện trên đỉnh của Llama 3.1 8B này. Head này chịu trách nhiệm dự đoán [[Abnormal Stock Volatility]], đóng vai trò là [[Materiality Signal (ϕt)]].
*   **Hiệu suất:** Classification head này đạt AUROC = 0.728 trên 76K bài báo tài chính, với phân tách thời gian nghiêm ngặt. Các bài báo được dự đoán là "material" (quan trọng) có biến động thực tế trong tương lai cao hơn 1.49 lần.
*   **Kiến trúc thống nhất:** Việc sử dụng cùng một [[Large Language Model|LLM]] cho cả việc biên dịch wiki và chấm điểm tầm quan trọng của tài liệu tạo ra một kiến trúc mô hình thống nhất, đơn giản hóa quá trình triển khai.

**Bối cảnh rộng hơn:**
*   **[[Large Language Model|LLM]] trong tài chính:** Các mô hình như Llama 3.1 8B đang được khám phá cho nhiều ứng dụng tài chính, bao gồm dự đoán cổ phiếu và tinh chỉnh hướng dẫn tài chính.
*   **Ưu điểm của Decoder LLM:** Các [[Large Language Model|LLM]] decoder với các classification head nhẹ đã được chứng minh là vượt trội hơn các mô hình encoder cho các vũ trụ cổ phiếu lớn.
*   **Tính hợp lệ về thời gian:** Việc sử dụng phân tách huấn luyện/kiểm tra nghiêm ngặt về thời gian là rất quan trọng để tránh việc các [[Large Language Model|LLM]] được huấn luyện tiêu chuẩn vô tình mã hóa thông tin tương lai.

Llama 3.1 8B là một ví dụ về cách các [[Large Language Model|LLM]] hiện đại có thể được tận dụng không chỉ để tạo sinh văn bản mà còn để trích xuất các tín hiệu quan trọng, hỗ trợ các tác vụ quản lý tri thức phức tạp như [[Streaming Knowledge Compilation]].

## Liên quan
- [[LlamaIndex]]
- [[Đánh giá Điểm chuẩn và Trường hợp Sử dụng của Nén Ngữ cảnh]]
- [[Cấu hình Thực nghiệm và Tối ưu hóa LoRA trong Nén Ngữ cảnh]]
- [[Qwen3-4B-Instruct-2507]]
- [[LLMLingua]]
- [[Generation-time correction (LLM)]]
- [[LLM-as-Judge Evaluation]]
- [[LLM Serving]]
- [[AI Hermes (Nous Research)]]
- [[Hermes 3 (LLM)]]

Llama 3.1 8B là một phiên bản của dòng [[Large Language Model|LLM]] Llama do Meta phát triển, cụ thể là phiên bản 8 tỷ tham số. Trong ngữ cảnh của bài báo "[[Latent Context Compilation]]", phiên bản Llama-3.1-8B-Instruct đã được sử dụng làm mô hình cơ sở để thực hiện các thử nghiệm và đánh giá framework [[Latent Context Compilation]].

**Vai trò trong nghiên cứu:**
*   **Mô hình thử nghiệm**: Llama 3.1 8B được chọn để kiểm tra hiệu quả của [[Latent Context Compilation]] trên một loạt các benchmark đa dạng.
*   **Kết quả thực nghiệm**: Các thử nghiệm cho thấy [[Latent Context Compilation]] đã vượt trội đáng kể so với các baseline trên các tác vụ QA và tóm tắt cụ thể theo ngữ cảnh khi sử dụng Llama 3.1 8B. Quan trọng hơn, nó đã chứng minh rằng mô hình vẫn duy trì hiệu suất tương đương với mô hình cơ sở gốc trên các benchmark suy luận chung, cho thấy khả năng ngăn ngừa [[Catastrophic Forgetting]] và bảo toàn các khả năng cơ bản của mô hình.

Việc sử dụng một mô hình phổ biến và mạnh mẽ như Llama 3.1 8B giúp xác nhận tính hiệu quả và khả năng ứng dụng của [[Latent Context Compilation]] trong môi trường thực tế.

