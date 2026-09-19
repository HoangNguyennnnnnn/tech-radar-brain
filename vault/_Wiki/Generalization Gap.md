---
source_count: 1
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Sự khác biệt về hiệu suất của mô hình giữa dữ liệu huấn luyện và dữ liệu mới hoặc dữ liệu ngoài phân phối (OOD)."
aliases: ["Khoảng cách tổng quát hóa"]
---

# Generalization Gap

Generalization Gap (Khoảng cách tổng quát hóa) là một vấn đề phổ biến trong [[Machine Learning]], đặc biệt là trong các mô hình học từ dữ liệu. Nó đề cập đến sự khác biệt về hiệu suất của một mô hình giữa dữ liệu huấn luyện (training data) và dữ liệu mới, chưa từng thấy (unseen data) hoặc dữ liệu ngoài phân phối (Out-of-Distribution - OOD).

**Trong ngữ cảnh của [[Latent Context Compilation]]:**
*   **Vấn đề với [[Amortized Compression]]**: Các phương pháp [[Amortized Compression]] (như [[LLMLingua]]) học một hàm nén cố định từ một phân phối huấn luyện đã định trước. Do đó, chúng thường gặp phải Generalization Gap khi phải xử lý các ngữ cảnh OOD tại thời điểm kiểm tra. Điều này có nghĩa là một bộ nén được huấn luyện trên một tập dữ liệu cụ thể sẽ khó có thể nắm bắt được các sắc thái tinh tế của các ngữ cảnh mới, khác biệt.
*   **Hậu quả**: Các phương pháp này thường hy sinh chi tiết để đổi lấy sự ngắn gọn, khiến chúng không phù hợp cho các tác vụ yêu cầu độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]].

**Giải pháp của [[Latent Context Compilation]]:**
[[Latent Context Compilation]] được thiết kế để khắc phục Generalization Gap này. Bằng cách sử dụng một phương pháp biên dịch cụ thể cho từng trường hợp (instance-specific compilation) thông qua [[LoRA (Low-Rank Adaptation)|LoRA]] và một [[Self-aligned optimization strategy]] không phụ thuộc vào dữ liệu tổng hợp, nó có thể chắt lọc ngữ cảnh một cách hiệu quả và chính xác cho từng đầu vào cụ thể, đảm bảo khả năng tổng quát hóa tốt hơn cho các ngữ cảnh đa dạng.

## Liên quan
- [[Benign Overfitting]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Compilation Gap]]