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
updated: '2026-12-06'
status: draft
source_count: 1
---

# PagedAttention

> **Loại:** Thuật toán Tối ưu hóa Bộ nhớ / Attention Kernel  
> **Tên gọi khác / Aliases:** PagedAttention Algorithm, Thuật toán PagedAttention, Paged Attention Mechanism.

**PagedAttention** là [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] [[Attention Mechanism|attention]] lấy cảm hứng từ cơ chế phân trang (paging) và bộ nhớ ảo trong hệ điều hành, cho phép lưu trữ [[KV Cache]] của một chuỗi trên **vùng nhớ KHÔNG liên tục** nhằm tối ưu hóa hiệu năng [[LLM Serving]] và quản lý tài nguyên linh hoạt. Thuật toán được giới thiệu trong bài báo [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180) (Kwon et al., UC Berkeley, SOSP 2023) và là nền tảng cốt lõi của engine [[vLLM]]. Đây là lời giải cho nút thắt bộ nhớ khi phục vụ [[Large Language Model]], giúp throughput tăng **2–4×** so với các hệ thống tiên tiến trước đó ở cùng mức latency.

---

## Vấn đề: KV Cache Liên tục làm Mất 60–80% Bộ nhớ

Trong môi trường [[LLM Serving]], các khối lượng công việc đòi hỏi phải cấp phát bộ nhớ động, đồng thời hiệu năng hệ thống thường bị giới hạn bởi dung lượng bộ nhớ GPU. Quyết trình sinh văn bản tự hồi quy (autoregressive decoding) bắt buộc phải lưu giữ Key và Value của mọi token đã đi qua trong [[KV Cache]]. Các hệ thống cũ cấp phát KV cache trong **một khối bộ nhớ liên tục** theo độ dài tối đa có thể sinh, gây ra ba loại lãng phí bộ nhớ nghiêm trọng:

1. **Phân mảnh trong (Internal Fragmentation):** Phần bộ nhớ đã cấp phát nhưng câu trả lời thực tế ngắn hơn nên không bao giờ dùng tới, cộng thêm phần bộ nhớ dự phòng (*reserved*) cho các token sẽ sinh trong tương lai.
2. **Phân mảnh ngoài (External Fragmentation):** Mỗi request cấp phát một kích thước khối bộ nhớ khác nhau nên các khoảng trống rải rác không thể ghép lại để sử dụng cho request mới.
3. **Không chia sẻ được bộ nhớ:** Hai chuỗi cùng sử dụng chung một prompt vẫn phải duy trì hai bản KV cache hoàn toàn riêng biệt.

Đo đạc thực nghiệm trên hệ thống phục vụ hiện hành (Fig. 2 của bài báo Kwon et al.) cho thấy: chỉ **20,4% – 38,2%** bộ nhớ KV cache cấp phát thực sự chứa trạng thái token; trong trường hợp xấu nhất, bộ nhớ hữu hiệu chỉ còn **20,4%**. Ví dụ với mô hình 13B trên GPU A100 40 GB: trọng số mô hình chiếm ~65% (26 GB), dung lượng cho KV cache chỉ còn ~12 GB.

---

## Nguyên lý Cơ bản và Quản lý Phân trang KV Block

PagedAttention giải quyết triệt để nút thắt bộ nhớ thông qua cơ chế quản lý bộ nhớ cấp block (block-level memory management). Thuật toán thiết lập sự tương đương trực tiếp với hệ điều hành:
- **Token** tương đương với **Byte**.
- **Yêu cầu (Request)** tương đương với **Process**.
- **Khối KV (KV Block)** tương đương với **Trang bộ nhớ (Page)**.

### Phân chia KV Block và Bảng Ánh xạ (Block Table)
PagedAttention cắt [[KV Cache]] của mỗi chuỗi thành các **KV block** có kích thước cố định chứa $B$ token (KV block size). 
- Các vector key và value ở các head và layer khác nhau được lưu trữ trong các block riêng biệt.
- Hệ thống quản lý các block này thông qua một bảng ánh xạ chỉ mục (**block table**) dịch khối logic → khối vật lý và cấp phát **theo nhu cầu** (on-demand allocation) từ trái sang phải. Thiết kế bảng chỉ mục riêng biệt này giúp đơn giản hóa quá trình cài đặt mà không làm giảm hiệu năng so với việc quản lý chung trong một KV block duy nhất.

### Tối ưu Phân mảnh Bộ nhớ (Fragmentation)
Cơ chế bộ nhớ phân trang của PagedAttention xử lý triệt để hai loại phân mảnh:
1. **Loại bỏ hoàn toàn Phân mảnh ngoài (External Fragmentation):** Tất cả các KV block đều có cùng kích thước $B$ cố định.
2. **Giảm thiểu Phân mảnh trong (Internal Fragmentation):** Nhờ cấp phát theo nhu cầu và kích thước block nhỏ, phân mảnh nội chỉ xuất hiện duy nhất ở khối cuối cùng của chuỗi ($\le B$ token).

**Đánh đổi (Trade-off) về kích thước block $B$:**
- Kích thước block mặc định là **$B = 16$**.
- **Khối $B$ lớn hơn:** Cho phép lưu nhiều token hơn trong cùng một block, giúp GPU xử lý [[KV Cache]] song song trên nhiều vị trí tốt hơn, từ đó tăng mức độ sử dụng phần cứng (hardware utilization) và giảm độ trễ (latency). Tuy nhiên, khối lớn hơn làm tăng phân mảnh trong đối với các chuỗi ngắn.
- **Thử nghiệm Ablation:** Tập dữ liệu [[ShareGPT]] đạt hiệu năng tốt nhất ở kích thước $B \in [16, 128]$; trong khi tập dữ liệu Alpaca chỉ đạt tối ưu ở $B \in [16, 32]$ (khối lớn làm hiệu năng tụt mạnh do chuỗi đầu ra ngắn).

---

## Công thức Toán học và Thực thi Kernel

PagedAttention biến đổi phép tính attention chuẩn thành phép tính dạng theo từng khối (block-wise attention). Giả sử key block thứ $j$ là $K_j=(k_{(j-1)B+1},\ldots,k_{jB})$ và value block thứ $j$ là $V_j=(v_{(j-1)B+1},\ldots,v_{jB})$.

Vector hàng điểm attention $A_{ij}=(a_{i,(j-1)B+1},\ldots,a_{i,jB})$ ứng với token thứ $i$ trên KV block thứ $j$ được tính toán theo công thức:

$$A_{ij}=\frac{\exp(q_{i}^{\top}K_{j}/\sqrt{d})}{\sum_{t=1}^{\lceil i/B\rceil}\exp(q_{i}^{\top}K_{t}\mathbf{1}/\sqrt{d})}$$

Đầu ra vector attention $o_i$ của vị trí $i$ được tổng hợp bằng cách nhân điểm attention với từng value block:

$$o_{i}=\sum_{j=1}^{\lceil i/B\rceil}V_{j}A_{ij}^{\top}$$

Trong quá trình thực thi, kernel PagedAttention xác định và nạp riêng rẽ từng KV block từ bộ nhớ vật lý không liên tục. Thao tác này cho phép tính toán trực tiếp điểm attention $A_{ij}$ từ query $q_i$ và key block $K_j$, sau đó nhân trực tiếp với $V_j$ để thu được đầu ra $o_i$. Bộ quản lý [[KV Cache]] (KV cache manager) có thể truy cập và cập nhật các trang bộ nhớ linh hoạt, hỗ trợ việc giải phóng cũng như chia sẻ bộ nhớ ngay trong quá trình sinh tự hồi quy (decoding).

---

## Tối ưu hóa Cấp Kernel GPU trong vLLM

Để giảm chi phí chỉ mục bộ nhớ do cơ chế paging gây ra, [[vLLM]] áp dụng các kỹ thuật hợp nhất kernel ([[Kernel Fusion|kernel fusion]]), kết hợp thao tác truy cập bộ nhớ với phép tính toán attention qua 3 GPU kernel chuyên biệt:

1. **Fused Reshape and Block Write (Hợp nhất Reshape và Ghi Block):** Trong mỗi lớp Transformer, [[KV Cache]] mới sinh được chia thành các khối, reshape thành bố cục bộ nhớ tối ưu cho việc đọc khối, sau đó ghi vào đúng vị trí được chỉ định bởi block table chỉ trong một lần gọi kernel duy nhất.
2. **Fused Block Read and Attention (Hợp nhất Đọc Block và Attention):** Được điều chỉnh từ hệ thống FasterTransformer, kernel này đọc [[KV Cache]] thông qua block table và thực hiện phép tính attention ngay lập tức. Hệ thống phân bổ **một GPU warp cho mỗi block** nhằm bảo đảm khả năng truy xuất bộ nhớ gộp (coalesced memory access) và hỗ trợ các chuỗi có độ dài biến đổi trong cùng một batch.
3. **Fused Block Copy (Hợp nhất Copy Block):** Hợp nhất các thao tác sao chép khi ghi (copy-on-write) trên các block rời rạc thành một lần gọi kernel đơn lẻ, tránh việc phát sinh nhiều lệnh `cudaMemcpyAsync` kích thước nhỏ gây tắc nghẽn GPU.

### Chi phí Đánh đổi về Độ trễ (Overhead Latency)
Do chi phí truy cập block table, xử lý nhánh bổ sung (extra branching) và quản lý độ dài chuỗi biến đổi, các GPU kernel của PagedAttention có độ trễ kernel attention cao hơn **20–26%** so với bản triển khai tối ưu hóa liên tục của FasterTransformer. Tuy nhiên, đánh đổi này được đền bù hoàn toàn bằng khả năng tiết kiệm bộ nhớ vượt trội và tăng kích thước batch size tổng thể của hệ thống.

---

## Chia sẻ Bộ nhớ: Copy-on-Write

Vì cấu trúc bộ nhớ logic được tách rời khỏi bộ nhớ vật lý, PagedAttention cho phép nhiều chuỗi khác nhau trỏ CHUNG vào một khối vật lý ở cấp độ block (dùng cho các trường hợp prompt chung hoặc các nhánh trong beam search). 

[[vLLM]] duy trì một chỉ số đếm tham chiếu (**reference count**) cho mỗi khối vật lý. Khi một chuỗi cần ghi dữ liệu mới vào khối đang được chia sẻ, hệ thống mới tiến hành sao chép khối đó — cơ chế **copy-on-write (COW)** tương tự lệnh `fork()` process trong OS.

- **Parallel Sampling:** Tất cả các chuỗi sinh song song trong cùng một request có thể chia sẻ bộ nhớ [[KV Cache]] của phần prompt ban đầu. Trong các kịch bản lấy mẫu ngẫu nhiên đa mẫu, [[KV Cache]] của phần prompt chiếm khoảng **12%** tổng [[KV Cache]].
- **Beam Search:** Các beam của cùng một request có thể chia sẻ lên tới **55%** dung lượng [[KV Cache]], mang lại mức tiết kiệm tài nguyên lớn.

---

## Đánh giá Thực nghiệm và Kết quả Đo lường

### Hiệu quả Tiết kiệm Bộ nhớ qua Kịch bản Thực nghiệm

| Bộ dữ liệu / Kịch bản thực nghiệm | Mô hình đánh giá | Mức tiết kiệm Parallel Sampling | Mức tiết kiệm Beam Search | Ghi chú đặc trưng |
| :--- | :--- | :--- | :--- | :--- |
| **Alpaca Dataset** | OPT-13B | **6,1% – 9,8%** | **37,6% – 55,2%** | Tiết kiệm bộ nhớ nhờ chia sẻ KV block |
| **[[ShareGPT]] Dataset** | Đa dạng mô hình | **16,2% – 30,5%** | **44,3% – 66,3%** | Đánh giá trên tập dữ liệu hội thoại thực tế (chuỗi dài hơn) |
| **Phân tích Prompt Sharing** | Mẫu ngẫu nhiên | Prompt chiếm 12% tổng [[KV Cache]] | Chia sẻ lên tới 55% [[KV Cache]] | Giảm tải bộ nhớ cho các ứng dụng đa nhánh |

### Hiệu năng Phục vụ (Serving Performance)

| So sánh với hệ thống khác | Mức cải thiện |
|---|---|
| **Orca (Oracle)** — hệ thống biết trước độ dài output | Chịu tải **1,7× – 2,7×** cao hơn ở cùng mức latency (trên ShareGPT) |
| **Orca (Max)** | Tăng throughput **2,7× – 8×** |
| **FasterTransformer** | Đạt tới **22×** request rate |
| **Số request xử lý đồng thời (OPT-13B)** | **2,2×** so với Orca (Oracle), **4,3×** so với Orca (Max) |
| **Beam search width 6 (OPT-13B, Alpaca)** | Lợi thế throughput tăng từ **1,3×** (sampling cơ bản) lên **2,3×** |
| **Prefix dùng chung (LLaMA-13B, WMT16)** | **1,67×** với prefix 1 ví dụ (80 token), **3,58×** với 5 ví dụ (341 token) |

---

## Liên quan
- [[Cache-Augmented Generation (CAG)]]
- [[Grouped-Query Attention]]
- [[MemGPT]]
- [[Mem0]]
- [[vLLM]] — hệ thống serving hiện thực thuật toán này (scheduler, preemption, phân tán)
- [[LLM Serving]]
- [[ShareGPT]]
- [[KV Cache Optimization]] · [[KV Cache Sharing and Disaggregation]] · [[Context Bottleneck]]
- [[Long-Context Language Model Inference]]