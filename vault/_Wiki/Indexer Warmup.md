---
type: concept
tags:
- type/concept
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Indexer Warm-up Schedule", "Giai đoạn làm nóng Indexer"]
summary: "Phương pháp huấn luyện hai giai đoạn tối ưu hóa phép chiếu chỉ số bằng KL loss trước khi dùng cơ chế chú ý thưa."
---

# Indexer Warmup

Phương pháp lịch trình huấn luyện hai giai đoạn giúp tối ưu hóa các phép chiếu chỉ số mới bằng tổn thất KL trước khi chuyển sang cơ chế chú ý thưa.

---

## Tổng quan và Cơ chế Hoạt động

**Indexer Warmup** là phương pháp sử dụng lịch trình huấn luyện hai giai đoạn (two-stage training schedule) nhằm khởi tạo và tối ưu các phép chiếu chỉ số mới (index projections) trước khi chuyển hoàn toàn sang cơ chế chú ý thưa (sparse attention) trong [[MiniMax Sparse Attention]]. 

Trong giai đoạn warmup này:
- [[MSA Main Branch|Nhánh Main]] vận hành bằng cơ chế chú ý đầy đủ (full attention).
- [[MSA Index Branch|Nhánh Index]] được huấn luyện thông qua hàm mất mát KL loss ($\mathcal{L}_{\rm KL}$ hay [[Sparse KL Alignment Loss]]) so với phân phối attention đầy đủ thu được từ nhánh Main. 

Ở các vòng lặp đầu tiên của giai đoạn làm nóng, hệ thống cho chạy full attention ở cả hai nhánh nhằm giúp các phép chiếu chỉ số học được phân phối attention chính xác trước khi áp dụng các kỹ thuật cắt tỉa thưa.

## Lịch trình Huấn luyện Hai Giai đoạn

Lịch trình huấn luyện của Indexer Warmup diễn ra theo hai bước cụ thể:

1. **Giai đoạn Warmup ($T_{\rm warm}$ bước đầu tiên):** Cả hai nhánh đều thực thi full attention. Nhánh Index liên tục cập nhật trọng số thông qua tổn thất $\mathcal{L}_{\rm KL}$ đối chiếu với phân phối attention đầy đủ của nhánh Main.
2. **Giai đoạn Chú ý Thưa (Sau $T_{\rm warm}$ bước):** Hệ thống chính thức bật tính năng lựa chọn thưa top-$k$ (sparse top-$k$ selection). Tiếp đó, quá trình huấn luyện được duy trì với hàm mất mát KL loss nhưng giới hạn phạm vi tính toán chỉ ở các token được chọn (selected tokens).

$$\mathcal{L}_{\rm KL} \text{ (giới hạn trên tập token chọn bởi top-}k\text{)}$$

## Hiệu năng và Kết quả Thực nghiệm

Việc áp dụng Indexer Warmup mang lại sự cải thiện rõ rệt về mặt hiệu năng so với mô hình không qua giai đoạn làm nóng:

| Biến thể Huấn luyện | Hiệu suất Ngắn ngữ cảnh (Short-context) | Khả năng Truy xuất Ngữ cảnh dài (Long-context Retrieval) |
| :--- | :--- | :--- |
| **Không qua Warmup** | Thấp hơn | Yếu hơn |
| **Có áp dụng Indexer Warmup** | **Tốt hơn** | **Mạnh hơn** |

Kết quả thực nghiệm cho thấy tiến trình huấn luyện có Indexer Warmup không chỉ đạt hiệu suất tốt hơn ở các tác vụ ngữ cảnh ngắn mà còn thể hiện khả năng truy xuất ngữ cảnh dài mạnh hơn đáng kể.

## Liên quan
- [[Huấn luyện Indexer trong Sparse Attention]]