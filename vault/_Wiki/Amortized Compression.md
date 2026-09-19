---
source_count: 2
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
- '[[2026-06-20_GitHub_-_Significant-GravitasAutoGPT_Aut|2026-06-20 GitHub - Significant-GravitasAutoGPT
  Aut]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Phương pháp giải quyết Context Bottleneck trong LLM bằng cách học chính sách nén cố định hoặc nén mềm để giảm độ dài đầu vào."
aliases: []
---

# Amortized Compression

Amortized Compression, còn được gọi là General Context Compression, là một trong hai mô hình chính để giải quyết vấn đề [[Context Bottleneck]] trong [[Large Language Model|LLM]]. Phương pháp này học một chính sách nén cố định (fixed policy) trên các tập dữ liệu quy mô lớn để giảm độ dài đầu vào.

**Các loại phương pháp:**
1.  **Extractive Pruning (Cắt tỉa trích xuất)**:
    *   Xác định và loại bỏ các token được coi là dư thừa dựa trên các số liệu lý thuyết thông tin.
    *   Ví dụ: [[LLMLingua]], [[LLMLingua]]-2, nén [[KV Cache]], Selective Context.
    *   Hạn chế: Có nguy cơ làm gián đoạn các phụ thuộc tầm xa (long-range dependencies) và làm giảm tính toàn vẹn của ngữ cảnh, đặc biệt trong các tác vụ yêu cầu suy luận chi tiết.
2.  **Amortized Soft Compression (Nén mềm trả góp)**:
    *   Tập trung vào việc cô đọng văn bản thành các biểu diễn tiềm ẩn (latent representations) hoặc các "memory slots" nhỏ gọn để bảo toàn thông tin ngữ nghĩa.
    *   Ví dụ: Các mô hình dựa trên autoencoder như ICAE, AutoCompressors; học soft prompt như Gist Tokens; các module nén chuyên biệt như Activation Beacon, RECOMP.

**Hạn chế chính:**
*   **[[Generalization Gap]]**: Các phương pháp này dựa vào một hàm nén cố định được học từ một phân phối huấn luyện đã định trước. Do đó, chúng thường hoạt động kém hiệu quả trên các văn bản ngoài phân phối (Out-of-Distribution - OOD) và yêu cầu huấn luyện trước tốn kém để bao phủ các miền đa dạng.
*   **Hy sinh chi tiết**: Thường hy sinh chi tiết để đổi lấy sự ngắn gọn, khiến chúng không phù hợp cho các tác vụ yêu cầu độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]].

**So sánh với [[Latent Context Compilation]]:**
[[Latent Context Compilation]] khắc phục [[Generalization Gap]] của Amortized Compression bằng cách sử dụng một phương pháp biên dịch ngữ cảnh cụ thể cho từng trường hợp (instance-specific compilation) và một [[Self-aligned optimization strategy]] không yêu cầu dữ liệu tổng hợp.

## Liên quan
- [[So sánh Các Phương pháp Nén Ngữ cảnh và Đánh giá SOTA]]
- [[So sánh Các Phương pháp Nén Ngữ cảnh và Đánh giá SOTA]]
- [[Attention Dilution]]
- [[Long-Context Language Model Inference]]
- [[Chunk Compression (RAG)]]
- [[KVzip]]
- [[Cartridges (KV Cache Compression)]]
- [[Nén KV Cache]]
- [[Nén ngữ cảnh end-to-end]]
- [[Latent Context Language Models (LCLMs)]]
- [[Latent token]]
- [[Encoder-decoder compressor]]
- [[Nén soft-token]]
- [[LCLM (Latent Context Language Models)]]
- [[Context Reconstruction Task]]
- [[KV Cache Optimization]]
- [[Training-time correction (LLM)]]
- [[Nén mô hình ngôn ngữ lớn]]

## Cập nhật [2026-07-24]

[[AutoGPT]] Classic đại diện cho phiên bản gốc, dạng stand-alone của dự án [[AutoGPT]], tập trung vào việc cung cấp một [[AI Agent]] tự trị có khả năng thực hiện các chuỗi nhiệm vụ phức tạp dựa trên các mô hình ngôn ngữ lớn như [[Large Language Model]].

### Các Thành phần Cốt lõi
- **Giao diện dòng lệnh (CLI)**: Cung cấp các lệnh quản lý trực tiếp tại thư mục gốc (`./run`), bao gồm các nhóm lệnh `agent` (tạo, khởi động, dừng agent), `benchmark` (chạy các bài kiểm tra từ agbenchmark), và `setup` (cài đặt tự động các phụ thuộc hệ thống).
- **Tính tương thích**: Sử dụng chuẩn giao tiếp *Agent Protocol* do AI Engineer Foundation phát triển, giúp duy trì tính tương thích liền mạch giữa agent và các giao diện điều khiển, giao thức bên ngoài.

Phiên bản này đóng vai trò là nền tảng tiền thân dẫn đến việc phát triển hệ sinh thái [[AutoGPT]] toàn diện hơn hiện nay, bao gồm cả nền tảng low-code mới trong thư mục `autogui_platform`.

Xem thêm: [[AutoGPT]], [[Forge]], [[LLM Agents & Frameworks]].