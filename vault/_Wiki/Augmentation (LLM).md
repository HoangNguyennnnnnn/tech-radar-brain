---
source_count: 2
sources:
- '[[2026-07-23_230911495_ChainOfVerification|2026-07-23 230911495 ChainOfVerification]]'
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
summary: Nhóm các phương pháp như RAG sử dụng tài nguyên bên ngoài để hỗ trợ LLM,
  giúp giảm thiểu ảo giác và tăng độ chính xác thông tin.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# Augmentation (LLM)

Augmentation (tăng cường) trong ngữ cảnh của [[Large Language Model]] (LLM) là một nhóm các phương pháp sử dụng các công cụ hoặc tài nguyên bên ngoài để hỗ trợ mô hình, đặc biệt là nhằm giảm thiểu [[Hallucination (LLM)|hallucination]] và cải thiện độ chính xác của thông tin. Thay vì chỉ dựa vào kiến thức nội tại của mô hình, các phương pháp này cung cấp cho LLM khả năng truy cập và sử dụng thông tin từ các nguồn đáng tin cậy.

**Các kỹ thuật phổ biến:**
1.  **[[Retrieval Augmented Generation]] (RAG):** Đây là một trong những phương pháp tăng cường phổ biến nhất. RAG cho phép [[Large Language Model]] truy xuất các tài liệu hoặc đoạn văn liên quan từ một kho dữ liệu bên ngoài (ví dụ: [[Vector Database]], [[Knowledge base]]) trước khi tạo ra phản hồi. Thông tin được truy xuất sau đó được sử dụng làm ngữ cảnh để "neo" (grounding) quá trình tạo sinh, giúp giảm [[Hallucination (LLM)|hallucination]] và đảm bảo tính chính xác của thông tin. Ví dụ: Shuster et al. (2021), Jiang et al. (2023b), Yu et al. (2023).
    *   **[[Chain-of-Thought]] Verification với RAG:** Kết hợp [[Chain-of-Thought]] với RAG để không chỉ [[Information retrieval|truy xuất thông tin]] mà còn sử dụng nó để xác minh các bước suy luận. Ví dụ: Zhao et al. (2023).
2.  **Sử dụng công cụ kiểm tra thực tế (Fact-checking Tools):** Tích hợp các công cụ bên ngoài chuyên dụng để kiểm tra tính đúng đắn của các tuyên bố thực tế do LLM tạo ra. Các công cụ này có thể là các API truy cập cơ sở dữ liệu, công cụ tìm kiếm, hoặc các hệ thống kiểm tra thực tế tự động. Ví dụ: Chern et al. (2023a), Galitsky (2023), Peng et al. (2023).
3.  **Liên kết với tài liệu bên ngoài và Attribution:** Khuyến khích mô hình không chỉ tạo ra thông tin mà còn cung cấp các liên kết hoặc tham chiếu đến các nguồn tài liệu gốc mà nó đã sử dụng để tạo ra thông tin đó. Điều này giúp người dùng xác minh tính chính xác và tăng cường độ tin cậy. Ví dụ: Menick et al. (2022), Rashkin et al. (2023), Gao et al. (2023).

**So với các phương pháp khác:**
Augmentation khác với [[Training-time correction (LLM)|sửa lỗi trong quá trình huấn luyện]] và [[Generation-time correction (LLM)|sửa lỗi trong quá trình tạo sinh]] ở chỗ nó không cố gắng thay đổi cách mô hình học hoặc suy luận nội tại, mà thay vào đó cung cấp cho mô hình các "công cụ" bên ngoài để thực hiện nhiệm vụ tốt hơn. Mặc dù [[Chain-of-Verification (CoVe)]] là một phương pháp [[Generation-time correction (LLM)|sửa lỗi trong quá trình tạo sinh]] dựa trên khả năng tự suy luận của LLM, nó có thể được coi là một dạng "tăng cường nội tại" hoặc có thể được kết hợp với các công cụ tăng cường bên ngoài để đạt hiệu quả cao hơn.

## Liên quan
- [[Bối cảnh và Nền tảng Kỹ thuật giảm Ảo giác LLM]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[LLMLingua]]
- [[Cache-Augmented Generation (CAG)]]
- [[LLM Serving]]
- [[LM vs LM]]
- [[Self-verification (LLM)]]

## Cập nhật [2026-07-24]

Adapter (LCLM) là một thành phần kiến trúc trong [[LCLM (Latent Context Language Models)]]. Nó đóng vai trò cầu nối giữa encoder và decoder.

**Chức năng:**
Sau khi [[Pooling method (LCLM)]] tổng hợp các hidden state thành [[Latent token]], Adapter (LCLM) có nhiệm vụ chiếu (project) các embedding của các [[Latent token]] này sang không gian chiều embedding của decoder. Điều này đảm bảo rằng các [[Latent token]] có định dạng tương thích để được decoder tiêu thụ một cách hiệu quả.

**Tầm quan trọng:**
Adapter (LCLM) là cần thiết để tích hợp liền mạch đầu ra của encoder với đầu vào của decoder, cho phép hai thành phần này hoạt động cùng nhau trong kiến trúc [[Encoder-decoder compressor]] của LCLM.

**Liên kết:**
*   [[LCLM (Latent Context Language Models)]]
*   [[Latent token]]
*   [[Pooling method (LCLM)]]
*   [[Encoder-decoder compressor]]