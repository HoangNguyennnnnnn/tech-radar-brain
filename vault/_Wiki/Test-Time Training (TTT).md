---
source_count: 1
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Phương pháp huấn luyện tại thời điểm kiểm tra nhằm \"nội hóa\" ngữ cảnh vào tham số mô hình để có thể loại bỏ văn bản gốc."
aliases: ["TTT"]
---

# Test-Time Training (TTT)

Test-Time Training (TTT) là một phương pháp sử dụng huấn luyện tại thời điểm kiểm tra (test-time training) đặc biệt để lưu trữ ngữ cảnh, với mục tiêu "ghi nhớ" ngữ cảnh vào các tham số mô hình để có thể loại bỏ văn bản gốc.

**Mục tiêu:**
*   "Nội hóa" thông tin ngữ cảnh vào các tham số mô hình.
*   Loại bỏ văn bản gốc sau khi thông tin đã được mã hóa.

**Các phương pháp điển hình:**
*   **Huấn luyện module [[LoRA (Low-Rank Adaptation)|LoRA]] tạm thời**: Temp-LoRA, StreamAdapter huấn luyện một module LoRA tạm thời trên ngữ cảnh (thường được tăng cường với các cặp QA tổng hợp) để nội hóa thông tin.
*   **Cập nhật tham số vĩnh viễn**: InfiniteICL đề xuất chuyển đổi kiến thức ngữ cảnh tạm thời thành các cập nhật tham số vĩnh viễn để hỗ trợ tích hợp ngữ cảnh vô hạn về mặt lý thuyết.

**Hạn chế chính:**
*   **"Architectural Friction" (Ma sát kiến trúc)**: Bằng cách mã hóa bộ nhớ vào trọng số, các phương pháp này biến [[Large Language Model|LLM]] từ một "stateless engine" (công cụ không trạng thái) thành một "stateful entity" (thực thể có trạng thái).
*   **Phức tạp hóa phục vụ đồng thời**: Việc quản lý các yêu cầu đồng thời với các trạng thái tham số khác nhau ngăn cản các tối ưu hóa [[KV Cache Optimization|KV-caching]] tiêu chuẩn và làm phức tạp việc phục vụ thông lượng cao (high-throughput serving).
*   **Nguy cơ [[Catastrophic Forgetting]]**: Việc chắt lọc một ngữ cảnh cụ thể vào trọng số mô hình vốn dĩ làm sai lệch mô hình, thường gây ra [[Catastrophic Forgetting]] các khả năng tuân thủ hướng dẫn chung.
*   **Thiếu [[Data Portability]]**: Trạng thái nén tồn tại dưới dạng các tham số mô hình không thể chuyển giao được chứ không phải dữ liệu, cản trở khả năng di động của ngữ cảnh.
*   **Phụ thuộc vào dữ liệu tổng hợp**: Thường yêu cầu các cặp QA tổng hợp để huấn luyện, điều này có thể tốn kém và gây sai lệch.

**So sánh với [[Latent Context Compilation]]:**
[[Latent Context Compilation]] khắc phục các hạn chế của Test-Time Training (TTT) bằng cách tạo ra các [[Buffer Tokens]] không trạng thái và di động, tránh việc sửa đổi trọng số mô hình vĩnh viễn và ngăn ngừa [[Catastrophic Forgetting]] thông qua [[Self-aligned optimization strategy]].

## Liên quan
- [[Generation-time correction (LLM)]]
- [[Training-time correction (LLM)]]
- [[Test-Time Adaptation (TTA)]]