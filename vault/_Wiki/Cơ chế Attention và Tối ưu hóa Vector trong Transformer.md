---
source_count: 1
sources:
- '[[2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn|2026-06-23 Everything a Senior
  Engineer Needs to Kn]]'
status: draft
summary: Giải thích cách tính toán vector, ma trận Attention, Grouped-Query Attention
  và các tối ưu hóa phần cứng GPU.
tags:
- type/concept
type: concept
updated: '2026-07-26'
aliases: []
---

# Cơ chế Attention và Tối ưu hóa Vector trong Transformer

Chi tiết về cách tính toán vector, ma trận [[KV Cache|Attention]], [[Grouped-Query Attention]], và các tối ưu hóa phần cứng GPU liên quan.

Trong [[Transformer (deep learning)]], các từ ngữ được biểu diễn thông qua không gian vector. Ví dụ, từ "cat" được chuyển đổi thành một vector có độ dài 512 chiều biểu diễn ý nghĩa ngữ nghĩa của nó. Vector kích thước này có thể co giãn hoặc định hình tùy thuộc vào siêu tham số của mô hình; ví dụ, trong nhiều mô hình lớp 7B, kích thước ẩn (hidden size) bao gồm $4,096$ số cho mỗi token. 

### Tính Toán và Điểm Số Attention
Trong bài báo gốc của Vaswani et al., tổng kích thước vector của mô hình được thiết lập là $512$, được chia thành $8$ head, mỗi head có $64$ chiều. Khi thực hiện scaled dot-product attention, các kết nối không hợp lệ được loại bỏ bằng cách đặt giá trị của chúng về âm vô cực ($\infty$) ngay đầu vào của hàm softmax. Ví dụ định tính trong câu chỉ ra token "sat" tập trung vào từ "cat" với điểm số $0.42$, và tập trung vào từ "mat" với điểm số $0.30$. 

Chi phí tính toán của cơ chế attention tăng theo bậc toàn phương $\mathcal{O}(N^2)$ đối với độ dài chuỗi $N$. Để tăng tốc quá trình này, [[FlashAttention]] đã được phát minh bởi Tri Dao et al. vào năm 2022. Hơn nữa, việc lựa chọn kích thước head $64$, $128$ hoặc $256$ giúp các kỹ sư AI căn chỉnh hoàn hảo với các nhân Tensor Cores trên GPU — ví dụ như một nhóm $32$ luồng (warp) thực hiện đồng bộ (lockstep) cho phép một head $64$ chiều chia hết gọn gàng qua các warp.

### Các Biến Thể Attention Nâng Cao
* **[[Grouped-Query Attention]] (GQA)**: Giúp giảm dung lượng [[KV Cache]] bằng cách nhóm nhiều query head chia sẻ chung một số lượng nhỏ key/value head.
* **Rotary Positional Encoding (RoPE)**: Được đề xuất bởi Su et al. vào năm 2021 để khắc phục các giới hạn về vị trí. Kết hợp với các kỹ thuật [[RoPE Scaling]], mô hình vốn được huấn luyện trên chuỗi $4,000$ token có thể mở rộng khả năng đọc tới $128,000$ token.

| Mô hình | Tổng Query Heads | Shared K/V Heads | Kỹ thuật áp dụng |
| :--- | :--- | :--- | :--- |
| **Llama 2 70B** | 64 | 8 | [[Grouped-Query Attention]] |
| **Mistral 7B** | 32 | 8 | [[Grouped-Query Attention]] |

## Liên quan
- [[Attention Is All You Need]]
- [[Embedding Cache]]
- [[Context Bottleneck]]
- [[KV Cache Optimization]]
- [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]]