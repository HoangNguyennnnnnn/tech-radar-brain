---
source_count: 1
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Kỹ thuật tinh chỉnh hiệu quả tham số cho LLM bằng cách thêm các ma trận hạng thấp vào trọng số, giúp tiết kiệm tài nguyên huấn luyện."
aliases: ["LoRA"]
---

# LoRA (Low-Rank Adaptation)

LoRA (Low-Rank Adaptation) là một kỹ thuật tinh chỉnh hiệu quả tham số (parameter-efficient fine-tuning) được sử dụng rộng rãi trong các [[Large Language Model|LLM]]. Nó hoạt động bằng cách thêm các ma trận hạng thấp (low-rank matrices) vào các trọng số của mô hình gốc, cho phép tinh chỉnh mô hình với một số lượng tham số có thể huấn luyện được nhỏ hơn đáng kể so với việc tinh chỉnh toàn bộ mô hình.

**Cơ chế hoạt động:**
Thay vì cập nhật trực tiếp các ma trận trọng số gốc của mô hình, LoRA đóng băng các trọng số này và tiêm vào các cặp ma trận hạng thấp (A và B) vào các lớp Transformer. Khi huấn luyện, chỉ các ma trận A và B này được cập nhật, trong khi các trọng số gốc của mô hình vẫn không thay đổi. Điều này giúp giảm đáng kể số lượng tham số cần huấn luyện, tiết kiệm bộ nhớ và thời gian tính toán.

**Vai trò trong [[Latent Context Compilation]]:**
Trong framework [[Latent Context Compilation]], LoRA được sử dụng một cách sáng tạo như một "compiler" dùng một lần (disposable compiler).
*   Một module LoRA tạm thời được huấn luyện trên ngữ cảnh dài cụ thể cần được nén.
*   Mục tiêu của việc huấn luyện LoRA này là chắt lọc thông tin từ ngữ cảnh dài thành các [[Buffer Tokens]] nhỏ gọn.
*   Sau khi quá trình biên dịch hoàn tất và các [[Buffer Tokens]] đã được tạo ra, module LoRA này sẽ bị loại bỏ.

**Lợi ích trong [[Latent Context Compilation]]:**
*   **Biên dịch cụ thể theo trường hợp (Instance-Specific Compilation)**: Cho phép biên dịch ngữ cảnh một cách linh hoạt cho từng trường hợp cụ thể mà không cần sửa đổi vĩnh viễn mô hình cơ sở.
*   **Không trạng thái (Stateless)**: Vì module LoRA bị loại bỏ sau khi biên dịch, mô hình cơ sở vẫn giữ nguyên trạng thái ban đầu, tránh được các vấn đề về "architectural friction" và phục vụ đồng thời gặp phải trong [[Test-Time Training (TTT)]].
*   **Hiệu quả**: Tận dụng tính hiệu quả của LoRA để thực hiện quá trình biên dịch mà không tốn quá nhiều tài nguyên.

## Liên quan
- [[Cấu hình Thực nghiệm và Tối ưu hóa LoRA trong Nén Ngữ cảnh]]
- [[Disposable LoRA module]]
- [[LLM Serving]]
- [[LLMLingua]]
- [[Training-time correction (LLM)]]