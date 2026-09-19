---
source_count: 1
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Phương pháp nén ngữ cảnh dài cho LLM thông qua kỹ thuật extractive pruning để loại bỏ các token dư thừa dựa trên lý thuyết thông tin."
aliases: []
---

# LLMLingua

LLMLingua là một phương pháp thuộc nhóm [[Amortized Compression]] (cụ thể là extractive pruning) được thiết kế để nén ngữ cảnh dài cho các [[Large Language Model|LLM]].

**Cơ chế hoạt động:**
LLMLingua hoạt động bằng cách sử dụng các bộ điều khiển ngân sách (budget controllers) hoặc các bộ phân loại token đã được chắt lọc (distilled token classifiers) để xác định rõ ràng và loại bỏ các token được coi là dư thừa dựa trên các số liệu lý thuyết thông tin. Mục tiêu là giảm độ dài đầu vào mà không làm mất đi thông tin quan trọng.

**Hạn chế:**
*   **[[Generalization Gap]]**: Giống như các phương pháp [[Amortized Compression]] khác, LLMLingua học một chính sách nén cố định từ một phân phối huấn luyện đã định trước. Điều này khiến nó gặp khó khăn trong việc nắm bắt các sắc thái tinh tế của các ngữ cảnh ngoài phân phối (OOD) tại thời điểm kiểm tra.
*   **Rủi ro mất tính toàn vẹn ngữ cảnh**: Việc loại bỏ vật lý các token khỏi chuỗi có nguy cơ làm gián đoạn các phụ thuộc tầm xa (long-range dependencies) và làm giảm tính toàn vẹn của ngữ cảnh, đặc biệt trong các tác vụ yêu cầu suy luận chi tiết.

**So sánh với [[Latent Context Compilation]]:**
Trong khi LLMLingua là một phương pháp nén chung, [[Latent Context Compilation]] cung cấp một giải pháp biên dịch ngữ cảnh cụ thể cho từng trường hợp (instance-specific compilation) thông qua [[Buffer Tokens]] và [[Self-aligned optimization strategy]], giúp khắc phục [[Generalization Gap]] và bảo toàn tốt hơn các chi tiết tinh tế của ngữ cảnh.

## Liên quan
- [[Sakana Fugu]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Named entity recognition]]
- [[Retrieval Augmented Generation]]
- [[KVzip]]
- [[Augmentation (LLM)]]
- [[Pooling method (LCLM)]]
- [[Encoder-decoder compressor]]
- [[Nén soft-token]]
- [[Nén ngữ cảnh end-to-end]]
- [[LCLM (Latent Context Language Models)]]
- [[Llama 3.1 8B]]
- [[Training-time correction (LLM)]]
- [[LLM Serving]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[LoRA (Low-Rank Adaptation)]]