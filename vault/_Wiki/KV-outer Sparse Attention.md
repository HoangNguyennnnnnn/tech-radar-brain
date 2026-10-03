---
type: concept
tags:
- type/concept
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-10-03'
status: draft
source_count: 1
aliases:
- KV-outer Iteration
summary: Kỹ thuật lật ngược vòng lặp GPU Kernel gom Query theo khối KV để tối đa hóa
  hiệu năng Tensor Core trong Sparse Attention.
---

# KV-outer Sparse Attention

**KV-outer Sparse [[Attention Mechanism|Attention]]** là một chiến lược tối ưu hóa cấp độ Kernel (GPU Kernel) để xử lý tính toán trong các mạng Sparse Attention (tiêu biểu như [[MiniMax Sparse Attention]]), nhằm tối đa hóa hiệu suất sử dụng Tensor Core dưới bối cảnh bộ nhớ bị phân mảnh (block-granular access).

Khi tính toán Attention, ta phải nhân ma trận Query ($Q$) với ma trận Key ($K$) và Value ($V$). Có 2 cách đặt vòng lặp (iteration) bên ngoài:

### 1. Q-outer Iteration (Vòng lặp ngoài theo Query)
Đây là cách làm truyền thống. Ta lặp qua từng Query, và kéo các khối KV tương ứng mà Query đó chọn vào để tính toán.
- **Vấn đề:** Do mỗi Query chọn một tập hợp các khối KV khác nhau, ta không thể nối (concatenate) các Query lại với nhau. Kết quả là ma trận tính toán sẽ có kích thước rất nhỏ (chỉ tương đương số lượng query heads $G$), làm Tensor Core bị "đói" dữ liệu và không thể phát huy sức mạnh. Tỉ lệ FLOPs/IO cực kỳ thấp ($\approx G$).

### 2. KV-outer Iteration (Vòng lặp ngoài theo KV)
Để giải quyết, người ta lật ngược vòng lặp: Đưa vòng lặp KV ra ngoài. 
- Nghĩa là: Ta lấy 1 khối KV cố định, sau đó thu thập (gather) **TẤT CẢ** các Query nào đã bầu chọn (select) cho khối KV này để gom lại tính toán chung một lần.
- Nhờ cách này, toàn bộ các Query dù ở các vị trí khác nhau trong văn bản nhưng cùng chung một nhu cầu KV sẽ được ghép lại thành một khối ma trận lớn ($128 \times 128$). Tỉ lệ FLOPs/IO được cải thiện đáng kể ($\approx \tfrac{2}{3}B_k$).

## Các kỹ thuật Kernel đồng thiết kế

Việc lật ngược vòng lặp sinh ra các thách thức kỹ thuật, được giải quyết bằng các cơ chế đồng thiết kế (co-designed) sau:

- **Exp-free Top-k Selection:** Vì hàm Softmax giữ nguyên thứ tự độ lớn, kernel sẽ bỏ qua hoàn toàn phép tính max/exp/sum cực nhọc của Softmax, và đưa trực tiếp điểm thô (raw scores) vào [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] chọn Top-$k$ trên thanh ghi cục bộ (per-thread register top-$k$).
- **Pre-scheduled Tile Chunking:** Nếu một khối KV quá phổ biến (sink rows) được hầu hết các Query trỏ tới, CTA phụ trách nó sẽ bị quá tải (hotspot). Thuật toán phải "băm" khối KV này thành các phần nhỏ (chia theo chiều Query) và phân tán ra nhiều CTA khác nhau để tránh thắt cổ chai.
- **Two-phase Forward:** Do một Query bị xé lẻ ra cho nhiều CTA xử lý, ta không thể chuẩn hóa Softmax ngay lập tức. Tính toán được chia làm 2 pha: 
  1. Tính các kết quả cục bộ chưa chuẩn hóa kèm biến LSE (LogSumExp).
  2. Gộp (combine) các kết quả từ các CTA lại, đối chiếu LSE và xuất ra kết quả cuối cùng hoàn chỉnh.

[2026-09-21 arxiv 260613392 MiniMax Sparse Attention](https://arxiv.org/abs/2606.13392)

## Liên quan
- [[Huấn luyện Indexer trong Sparse Attention]]
- [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]]