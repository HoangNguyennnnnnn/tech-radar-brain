---
source_count: 1
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Buffer Tokens

[[Buffer Tokens]] là các "memory artifacts" nhỏ gọn, không trạng thái (stateless) và có thể di động (portable) được tạo ra bởi framework [[Latent Context Compilation]]. Chúng đóng vai trò là đại diện đã được chắt lọc của các ngữ cảnh dài.

**Đặc điểm:**
*   **Không trạng thái (Stateless)**: Không làm thay đổi trạng thái của mô hình cơ sở, cho phép triển khai linh hoạt.
*   **Di động (Portable)**: Có thể dễ dàng "plug-and-play" với các mô hình nền tảng đã đóng băng (frozen base models) mà không yêu cầu sửa đổi trọng số mô hình. Điều này mang lại [[Data Portability]].
*   **Nén hiệu quả**: Mã hóa cả các chi tiết tinh tế (fine-grained details) và ngữ nghĩa toàn cầu (global semantics) của ngữ cảnh gốc, ngay cả ở tỷ lệ nén cao (ví dụ: 16x - 32x).
*   **Lưu trữ**: Được lưu trữ trong [[KV Cache]] của mô hình.

**Vai trò trong [[Latent Context Compilation]]:**
Trong [[Latent Context Compilation]], một module [[LoRA (Low-Rank Adaptation)|LoRA]] tạm thời được sử dụng làm "compiler" để chắt lọc ngữ cảnh dài thành các [[Buffer Tokens]]. Sau khi quá trình biên dịch hoàn tất, module LoRA này sẽ bị loại bỏ, chỉ để lại các [[Buffer Tokens]] làm "bộ nhớ" có thể sử dụng.

## Liên quan
- [[Latent token]]