---
type: concept
aliases:
- Efficient Memory Management for Large Language Model Serving with PagedAttention
summary: Kỹ thuật quản lý KV Cache theo cơ chế phân trang (như OS) giúp giải quyết
  lãng phí bộ nhớ, thuật toán lõi của vLLM.
tags:
- type/concept
sources:
- 2026-09-20_arxiv_230906180_Efficient_Memory_Management_fo
updated: '2026-11-30'
status: draft
source_count: 1
---

# PagedAttention

**PagedAttention** là [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] [[Attention Mechanism|attention]] cho phép lưu KV cache của một chuỗi trên **vùng nhớ KHÔNG liên tục**, lấy ý tưởng phân trang (paging) của hệ điều hành. Giới thiệu trong [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180) (Kwon et al., UC Berkeley, SOSP 2023) — nền của engine [[vLLM]]. Đây là lời giải cho nút thắt bộ nhớ khi phục vụ [[Large Language Model]]: throughput tăng **2–4×** so với hệ tốt nhất trước đó ở cùng mức latency.

## Vấn đề: KV cache liên tục làm mất 60–80% bộ nhớ

Sinh văn bản autoregressive phải giữ Key/Value của mọi token đã đi qua ([[KV Cache]]). Hệ thống cũ cấp phát KV cache trong **một khối liên tục** theo độ dài tối đa có thể sinh, gây ba loại lãng phí:

1. **Phân mảnh trong (internal)** — phần đã cấp phát nhưng câu trả lời ngắn hơn nên không bao giờ dùng, cộng thêm phần *reserved* cho token sẽ sinh trong tương lai.
2. **Phân mảnh ngoài (external)** — mỗi request cấp phát cỡ khác nhau nên các khoảng trống rải rác không ghép lại được.
3. **Không chia sẻ được** — hai chuỗi cùng prompt vẫn phải giữ 2 bản KV cache riêng.

Đo trên hệ thống hiện hành (Fig. 2 của bài báo): chỉ **20,4% – 38,2%** bộ nhớ KV cache cấp phát thực sự chứa trạng thái token; trường hợp xấu nhất bộ nhớ hữu hiệu chỉ còn **20,4%**. Ví dụ với mô hình 13B trên A100 40 GB: trọng số chiếm ~65% (26 GB), KV cache chỉ còn ~12 GB.

## Cơ chế: attention theo KHỐI

PagedAttention cắt KV cache mỗi chuỗi thành các **KV block** cố định $B$ token. Với key block $K_j=(k_{(j-1)B+1},\ldots,k_{jB})$ và value block $V_j=(v_{(j-1)B+1},\ldots,v_{jB})$, attention được viết lại thành dạng theo khối:

$$A_{ij}=\frac{\exp(q_{i}^{\top}K_{j}/\sqrt{d})}{\sum_{t=1}^{\lceil i/B\rceil}\exp(q_{i}^{\top}K_{t}\mathbf{1}/\sqrt{d})},\quad o_{i}=\sum_{j=1}^{\lceil i/B\rceil}V_{j}A_{ij}^{\top}$$

Nhân attention giờ đọc KV **theo từng khối** nên các khối không cần nằm liền kề trong VRAM. Tương ứng OS: khối ↔ *page*, token ↔ *byte*, request ↔ *process*. Bảng ánh xạ (**block table**) dịch khối logic → khối vật lý, cấp phát **theo nhu cầu** từ trái sang phải nên phân mảnh chỉ còn ở khối cuối (≤ $B$ token).

**Kích thước khối $B$**: mặc định **16**. Đo ablation: ShareGPT tốt nhất ở 16–128; Alpaca chỉ 16–32 (khối lớn hơn làm hiệu năng tụt mạnh vì chuỗi ngắn hơn khối). Khối lớn tăng song song hoá nhưng tăng phân mảnh trong.

## Chia sẻ bộ nhớ: copy-on-write

Vì logic tách khỏi vật lý, nhiều chuỗi có thể trỏ CHUNG một khối vật lý (prompt dùng chung, nhánh beam search). vLLM giữ **reference count** cho mỗi khối; khi một chuỗi cần ghi vào khối đang chia sẻ thì mới **copy-on-write** khối đó — đúng như OS fork process. Lượng bộ nhớ tiết kiệm được đo trên Alpaca: **6,1% – 9,8%** với parallel sampling và **37,6% – 55,2%** với beam search; trên ShareGPT (chuỗi dài hơn): **16,2% – 30,5%** và **44,3% – 66,3%**.

## Kết quả đo

| So với | Mức cải thiện |
|---|---|
| Orca (Oracle) — biết trước độ dài output | chịu tải **1,7× – 2,7×** cao hơn ở cùng latency (ShareGPT) |
| Orca (Max) | **2,7× – 8×** |
| FasterTransformer | tới **22×** request rate |
| Số request xử lý đồng thời (OPT-13B) | **2,2×** so với Orca (Oracle), **4,3×** so với Orca (Max) |
| Beam search width 6 (OPT-13B, Alpaca) | lợi thế tăng từ **1,3×** (sampling cơ bản) lên **2,3×** |
| Prefix dùng chung (LLaMA-13B, WMT16) | **1,67×** với prefix 1 ví dụ (80 token), **3,58×** với 5 ví dụ (341 token) |

## Liên quan
- [[Mem0]]
- [[vLLM]] — hệ thống serving hiện thực thuật toán này (scheduler, preemption, phân tán)
- [[KV Cache Optimization]] · [[KV Cache Sharing and Disaggregation]] · [[Context Bottleneck]]
- [[Long-Context Language Model Inference]]