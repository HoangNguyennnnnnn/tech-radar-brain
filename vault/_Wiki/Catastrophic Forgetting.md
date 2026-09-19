---
source_count: 1
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
status: draft
summary: Hiện tượng mạng nơ-ron quên đột ngột thông tin cũ khi học thông tin mới,
  một thách thức trong Test-Time Training.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# Catastrophic Forgetting

Catastrophic Forgetting (Quên thảm khốc), còn được gọi là "catastrophic interference", là một hiện tượng trong các mạng nơ-ron nhân tạo, nơi một mô hình có xu hướng quên hoàn toàn và đột ngột thông tin đã học trước đó khi học thông tin mới.

**Trong ngữ cảnh của [[Latent Context Compilation]]:**
*   **Vấn đề với [[Test-Time Training (TTT)]]**: Đây là một hạn chế đáng kể của các phương pháp [[Test-Time Training (TTT)]]. Khi các phương pháp này cố gắng "ghi nhớ" một ngữ cảnh cụ thể bằng cách mã hóa nó vào trọng số mô hình (ví dụ: thông qua [[LoRA (Low-Rank Adaptation)|LoRA]] tạm thời), chúng có nguy cơ làm sai lệch mô hình. Điều này có thể dẫn đến việc mô hình quên đi các khả năng tuân thủ hướng dẫn chung (general instruction-following capabilities) đã học được từ trước.
*   **Hậu quả**: Mô hình có thể trở nên quá chuyên biệt hóa vào ngữ cảnh mới, làm suy giảm khả năng suy luận tổng quát và hiệu suất trên các tác vụ khác.

**Giải pháp của [[Latent Context Compilation]]:**
[[Latent Context Compilation]] được thiết kế để ngăn ngừa Catastrophic Forgetting.
*   Nó không sửa đổi vĩnh viễn trọng số của mô hình cơ sở. Thay vào đó, nó sử dụng một module [[LoRA (Low-Rank Adaptation)|LoRA]] dùng một lần làm "compiler" để tạo ra các [[Buffer Tokens]] không trạng thái. Module LoRA này bị loại bỏ sau khi biên dịch.
*   [[Self-aligned optimization strategy]] của [[Latent Context Compilation|LCC]] bao gồm việc điều chỉnh bằng các truy vấn ngẫu nhiên không liên quan đến ngữ cảnh, buộc các token đã nén phải nằm trong "instruction-following manifold" hiện có của mô hình. Điều này giúp bảo toàn các khả năng cơ bản của mô hình trong khi nén bộ nhớ.

Kết quả thực nghiệm với [[Llama 3.1 8B]] đã chứng minh rằng [[Latent Context Compilation]] duy trì hiệu suất tương đương với mô hình cơ sở gốc trên các benchmark suy luận chung, chứng tỏ nó đã thành công trong việc ngăn ngừa Catastrophic Forgetting.

## Liên quan
- [[Context Bottleneck]]
- [[LLM-as-judge confound]]
- [[Forgetting curve]]