---
aliases:
- MRL
source_count: 3
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-07-23_220513147_Matryoshka|2026-07-23 220513147 Matryoshka]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
summary: Phương pháp huấn luyện biểu diễn linh hoạt cho phép một embedding tự thích
  ứng với các ràng buộc tài nguyên khác nhau mà không cần huấn luyện lại.
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Matryoshka Representation Learning

**Matryoshka Representation Learning** (MRL) (arXiv 2205.13147, Aditya Kusupati et al.) là phương pháp huấn luyện biểu diễn linh hoạt, cho phép một embedding duy nhất tự thích ứng với các ràng buộc tài nguyên tính toán khác nhau của các tác vụ downstream mà không cần phải huấn luyện lại hoặc phát sinh thêm chi phí khi triển khai (inference/deployment).

---

## Cơ chế cốt lõi

MRL học các biểu diễn từ thô đến tinh ([[Coarse-to-fine representations]]) bằng cách lồng ghép thông tin có độ chi tiết khác nhau vào trong cùng một vector biểu diễn cao chiều duy nhất:

- **Học đa quy mô (Multi-scale)**: MRL tối ưu hóa các vector biểu diễn bằng cách thực hiện học đa quy mô thông qua việc tối ưu hóa các vector có kích thước thấp hơn (nested dimensions) theo cấu trúc lồng nhau (nested fashion) với số lượng $O(\log(d))$.
- **Hàm mất mát lồng nhau**: MRL sử dụng tập hợp các kích thước biểu diễn $M$ (với $|M| \le \lfloor \log(d) \rfloor$, ví dụ: $M = \{8, 16, \dots, 2048\}$) và tối ưu hóa hàm mất mát (loss function) tổng hợp cho từng kích thước $m \in M$ bằng cách sử dụng các bộ phân loại tuyến tính riêng biệt.
- **Triển khai thích ứng ([[Adaptive Deployment (MRL)]])**: Cho phép sử dụng các phần đầu của vector biểu diễn (ví dụ: $m$ chiều đầu tiên) để thực hiện các tác vụ như phân loại hoặc truy xuất với chi phí tính toán linh hoạt mà không cần huấn luyện lại.
- **Chia sẻ trọng số (Weight-tying)**: MRL có thể áp dụng kỹ thuật chia sẻ trọng số giữa các bộ phân loại tuyến tính (biến thể MRL-E) để giảm chi phí bộ nhớ trong quá trình huấn luyện.

---

## Ứng dụng & Hiệu quả Benchmark

MRL mang lại hiệu quả vượt trội cho hai tác vụ nền tảng của các hệ thống học máy quy mô lớn:

### 1. [[Adaptive Classification (MRL)]]
Sử dụng các cascade thích ứng với các biểu diễn kích thước thay đổi, giúp giảm đáng kể chiều dài trung bình của embedding cần thiết để đạt được một mức độ chính xác mục tiêu.
- **[[ImageNet Benchmark and Datasets|ImageNet-1K]]**: Đạt kích thước biểu diễn nhỏ hơn tới $14\times$ ở cùng mức độ chính xác so với các baseline được huấn luyện độc lập.

### 2. [[Adaptive Retrieval (MRL)]]
- **Quy trình**: Khi nhận được truy vấn, hệ thống thực hiện lọc ứng viên (shortlisting) bằng cách sử dụng $m$ chiều đầu tiên của embedding truy vấn, sau đó sử dụng nhiều chiều hơn để sắp xếp lại (re-ranking) tập hợp kết quả thu gọn.
- **Hiệu quả**: 
  - Đạt tốc độ nhanh hơn tới $14\times$ trong thực tế (wall-clock time) trên ImageNet-1K và ImageNet-4K.
  - Đạt mức tăng tốc lý thuyết lên tới $128\times$ (tính theo FLOPS) so với hệ thống truy xuất một lần (single-shot) truyền thống mà không làm giảm độ chính xác.

### 3. Phân loại Long-tail Few-shot
- Cải thiện độ chính xác lên tới $2\%$ trong các thiết lập học liên tục (continual learning) long-tail nhờ khả năng chia sẻ thông tin ngữ nghĩa tốt hơn giữa các chiều biểu diễn, đồng thời giữ nguyên độ bền vững (robustness) của embedding gốc.

---

## Khả năng mở rộng đa phương thức

MRL có khả năng thích ứng mượt mà trên nhiều quy mô dữ liệu, kiến trúc và phương thức khác nhau:
- **Dữ liệu quy mô Web**: Thử nghiệm thành công trên ImageNet, JFT-300M và dữ liệu ALIGN.
- **Đa phương thức**:
  - **Vision**: ViT, ResNet.
  - **Vision + Language**: ALIGN.
  - **Language**: BERT.

---

## Nguồn
- Paper gốc: [arXiv:2205.13147](https://arxiv.org/abs/2205.13147) - Matryoshka Representation Learning (NeurIPS 2022).
- Mã nguồn: [GitHub RAIVNLab/MRL](https://github.com/RAIVNLab/MRL)

---

## Liên quan
- [[Matryoshka Representations]]
- [[Machine Learning]]
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[Adaptive Retrieval and Classification]]
- [[Matryoshka Representation Learning (MRL)]]
- [[Transformer (deep learning)]]
- [[Coarse-to-fine representations]]
- [[Adaptive Deployment (MRL)]]
- [[Adaptive Classification (MRL)]]
- [[Adaptive Retrieval (MRL)]]
- [[Embedding Cache]]

Phương pháp học biểu diễn [[Thuật toán — Embeddings (EmbeddingGemma)|Matryoshka]] (Matryoshka Representation Learning - MRL) tối ưu hóa các không gian embedding ở nhiều kích thước lồng nhau (nested dimensions), cho phép giảm kích thước vector đến 14 lần mà vẫn giữ nguyên độ chính xác, tối ưu hóa tốc độ tìm kiếm láng giềng gần nhất và phân loại thích ứng.