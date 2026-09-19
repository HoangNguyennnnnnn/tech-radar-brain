---
source_count: 1
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Phương pháp điều chỉnh mô hình tại thời điểm kiểm tra để giảm thiểu sự dịch chuyển phân phối và cải thiện độ bền dự đoán."
aliases: ["TTA"]
---

# Test-Time Adaptation (TTA)

Test-Time Adaptation (TTA) là một phương pháp điều chỉnh mô hình tại thời điểm kiểm tra để giảm thiểu sự dịch chuyển phân phối (distribution shifts), chủ yếu nhằm cải thiện độ chính xác dự đoán thay vì giảm chiều dữ liệu (dimensionality reduction).

**Mục tiêu:**
*   Cải thiện độ bền dự đoán (prediction robustness).
*   Giảm thiểu tác động của sự dịch chuyển miền (domain shifts).

**Các phương pháp điển hình:**
*   **Cập nhật dựa trên gradient**: TENT, TLM sử dụng các cập nhật dựa trên gradient để giảm thiểu entropy dự đoán hoặc perplexity trên đầu vào kiểm tra không được gắn nhãn.
*   **Thích ứng không gradient**: Forward-Optimization Adaptation thích ứng các prompt và dịch chuyển các kích hoạt chỉ bằng các forward passes, cho phép thích ứng trên các thiết bị biên hoặc mô hình lượng tử hóa mà không sửa đổi trọng số.
*   **Truy xuất ví dụ**: TTT-NN, SIFT truy xuất các ví dụ liên quan từ một "training bank" để tinh chỉnh trạng thái suy luận của mô hình.

**Hạn chế chính:**
*   **Không giảm chiều dữ liệu**: TTA chủ yếu tập trung vào việc tối ưu hóa mô hình để phù hợp với phân phối miền kiểm tra, chứ không phải "nội hóa" nội dung thông tin. Do đó, ngữ cảnh thô (raw context) vẫn là một đầu vào cần thiết trong quá trình suy luận.
*   **Không giảm gánh nặng tính toán**: Các phương pháp này không làm giảm gánh nặng tính toán khi xử lý các ngữ cảnh dài, không giải quyết được vấn đề [[Context Bottleneck]].

**So sánh với [[Latent Context Compilation]]:**
Trong khi TTA duy trì ngữ cảnh thô, [[Latent Context Compilation]] tập trung vào việc biên dịch ngữ cảnh thành các [[Buffer Tokens]] nhỏ gọn, giúp giảm đáng kể độ dài đầu vào và gánh nặng tính toán.

## Liên quan
- [[Generation-time correction (LLM)]]
- [[Training-time correction (LLM)]]
- [[Test-Time Training (TTT)]]