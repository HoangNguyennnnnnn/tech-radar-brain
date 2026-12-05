---
type: concept
summary: Engine suy luận hiệu suất cao cho Large Language Models, tối ưu hóa thông
  lượng và độ trễ thông qua kỹ thuật PagedAttention và quản lý KV Cache.
aliases: ["vLLM Engine", "vLLM High-Throughput Serving Engine", "Hệ thống phục vụ vLLM"]
tags:
- type/concept
sources:
- 2026-07-23_260609659_LCLM-ContextCompression
- 2026-09-20_arxiv_230906180_Efficient_Memory_Management_fo
updated: '2026-12-06'
status: draft
source_count: 2
---

# vLLM

vLLM là một engine suy luận hiệu suất cao dành cho [[Large Language Model]]s, được thiết kế để tối ưu hóa thông lượng và độ trễ. Nó sử dụng [[PagedAttention]] để quản lý [[KV Cache]] hiệu quả — cùng nhóm tác giả, công bố tại SOSP 2023 ([Efficient Memory Management for [[LLM Serving]] with PagedAttention](https://arxiv.org/abs/2309.06180)).

## Kiến trúc hệ thống

- **Frontend FastAPI** mở rộng giao diện API của OpenAI: mỗi request tự khai tham số sampling (độ dài tối đa, beam width $k$).
- **Engine**: 8,5K dòng Python (scheduler, block manager) + 2K dòng C++/CUDA (kernel PagedAttention và các phép trên KV cache) — phần điều khiển viết bằng Python để dễ sửa, phần nóng viết CUDA.
- **Block engine** trên mỗi GPU worker: cấp một vùng DRAM liên tục rồi chia thành các **khối KV vật lý**; cũng cấp vùng tương ứng trên **CPU RAM** để swap.
- **Phân tán (Megatron-LM tensor parallel)**: scheduler giữ **một** block table dùng chung cho mọi worker, nên các GPU cùng bước thực thi trên cùng ánh xạ khối — không cần đồng bộ bảng riêng từng worker.

Cấu hình đo trong bài báo (Table 1) cho thấy vì sao quản lý KV cache là sống còn:

| Mô hình | GPU | Tổng VRAM | Trọng số | Cho KV cache | Số slot KV tối đa |
|---|---|---|---|---|---|
| 13B | A100 | 40 GB | 26 GB | 12 GB | 15,7K |
| 66B | 4× A100 | 160 GB | 132 GB | 21 GB | 9,7K |
| 175B | 8× A100-80GB | 640 GB | 346 GB | 264 GB | 60,1K |

## Điều phối và trưng dụng (scheduling & preemption)

- **FCFS** (first-come-first-serve) cho mọi request → chống starvation, request đến trước được phục vụ trước, request đến sau bị trưng dụng trước.
- **Trưng dụng all-or-nothing**: vì mọi khối của một chuỗi luôn được truy cập cùng nhau, vLLM loại bỏ **toàn bộ** chuỗi chứ không loại từng khối.
- Hai cách khôi phục chuỗi bị trưng dụng:
  - **Swapping** — đẩy các khối KV sang CPU RAM rồi nạp lại khi có chỗ.
  - **Recomputation** — bỏ KV cache, tính lại bằng một lượt prompt (song song, nhanh hơn nhiều so với sinh từng token).
  - Đánh đổi đo được: recomputation lợi khi khối NHỎ, swapping lợi khi khối LỚN; **chi phí recomputation không bao giờ vượt 20% độ trễ của swapping**.

## Tương thích với nén ngữ cảnh

Nghiên cứu về [[LCLM (Latent Context Language Models)]] đã chỉ ra rằng các phương pháp [[Nén KV Cache]] truyền thống thường khó tích hợp với các engine suy luận hiện đại như vLLM và [[SGLang]]. Điều này là do các phương pháp [[Nén KV Cache]] thường không thể giảm chiều dài chuỗi của [[KV Cache]] mà thay vào đó chỉ che các vị trí bị loại bỏ, làm mất đi lợi ích về bộ nhớ và thông lượng của các engine PagedAttention.

Ngược lại, các phương pháp [[Nén soft-token]] như [[LCLM (Latent Context Language Models)]] hoàn toàn tương thích với vLLM, cho phép triển khai hiệu quả các mô hình ngôn ngữ lớn với ngữ cảnh dài.

## Liên quan
- [[Frontier LLMs]]
- [[PagedAttention]] — [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] nền (cơ chế khối, copy-on-write, số đo throughput)
- [[Embedding Cache]]
- [[Retrieval Augmented Generation]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Long-Context Language Model Inference]]
- [[KV Cache Sharing and Disaggregation]]
- [[KV Cache Optimization]]
- [[Nén mô hình ngôn ngữ lớn]]

## Cập nhật [2026-12-06]

vLLM là engine phục vụ [[Large Language Model|LLM]] phân tán có thông lượng cao, được xây dựng trên [[PagedAttention]], đạt gần 0% lãng phí bộ nhớ [[KV Cache]] và cho phép chia sẻ KV cache giữa các request.

---

vLLM là một hệ thống [[LLM Serving]] phân tán đạt thông lượng (throughput) cao, hỗ trợ các mô hình [[Large Language Model|LLM]] phổ biến như GPT, OPT và LLaMA, bao gồm cả những mô hình có kích thước vượt quá khả năng bộ nhớ của một GPU duy nhất.

Về mặt kiến trúc, vLLM giới thiệu:
- **[[PagedAttention]]**: Thuật toán attention mới giúp truy xuất và quản lý bộ nhớ KV cache dưới dạng phân trang.
- **KV Cache Manager**: Trình quản lý [[KV Cache]] theo dạng trang, đồng thiết kế với cơ chế quản lý bộ nhớ cấp block (block-level memory management).
- **Scheduler trung tâm**: Bộ lập lịch điều phối quyền ưu tiên trước (preemptive scheduling) trên các GPU worker phân tán.

Nhờ sự kết hợp này, vLLM đạt mức tăng thông lượng $2\times$–$4\times$ so with các hệ thống hiện trạng nghệ thuật (state-of-the-art) mà không làm giảm độ chính xác của mô hình và vẫn duy trì độ trễ tương đương. Cải thiện thông lượng này càng rõ rệt khi chuỗi xử lý dài hơn, mô hình lớn hơn và thuật toán giải mã phức tạp hơn.

---

Trình quản lý bộ nhớ của vLLM áp dụng nguyên lý bộ nhớ ảo (virtual memory) từ hệ điều hành để loại bỏ phần lớn sự lãng phí bộ nhớ trong các hệ thống hiện có:

1. **Phân chia khối (KV Blocks)**: [[KV Cache]] được tổ chức dưới dạng các KV block có kích thước cố định. vLLM thiết lập block size mặc định là 16 để vừa đủ tận dụng tính song song của GPU, vừa đủ nhỏ để tránh hiện tượng phân mảnh nội bộ (internal fragmentation) đáng kể.
2. **Ánh xạ Logic - Vật lý**: [[KV Cache]] của mỗi request được biểu diễn bằng một chuỗi logical KV block điền từ trái sang phải, các vị trí còn trống ở block cuối dành cho token sinh ra tiếp theo. Trên các GPU worker, block engine cấp phát một vùng GPU DRAM liên tục và chia thành các physical KV block (đồng thời thực hiện tương tự trên CPU RAM cho cơ chế luân chuyển bộ nhớ / swapping). KV block manager duy trì các block table để ánh xạ giữa logical KV block và physical KV block cùng số lượng vị trí đã điền.
3. **Lớp ánh xạ chung**: vLLM sử dụng lớp ánh xạ chung để chuyển khối logic thành khối vật lý, cho phép LLM và kernel chỉ nhìn thấy danh sách ID khối vật lý cho mỗi chuỗi. Nhờ đó, vLLM mở rộng cơ hội gom cụm xử lý (batching) cho các yêu cầu có tham số sampling khác nhau, từ đó nâng cao thông lượng tổng thể.
4. **Cấp phát động & Giới hạn lãng phí**: Việc tách biệt khối logic và khối vật lý cho phép vLLM mở rộng động bộ nhớ [[KV Cache]] mà không cần đặt trước cho toàn bộ độ dài tối đa. Do các block được điền từ trái sang phải và physical block mới chỉ được cấp phát khi toàn bộ các block trước đã đầy, vLLM giới hạn mọi lãng phí bộ nhớ của một request trong phạm vi tối đa một block (đạt gần 0% lãng phí bộ nhớ KV cache), cho phép đưa thêm nhiều request vào bộ nhớ để batching.
5. **Vòng lặp giải mã (Decoding Iteration)**: Trong mỗi vòng lặp giải mã, vLLM chọn tập hợp chuỗi ứng viên để batching, cấp phát physical block cho các logical block mới cần thiết, rồi nối toàn bộ token đầu vào (gồm token của request ở pha prompt và token mới nhất của request ở pha sinh) thành chuỗi duy nhất đưa vào LLM.
6. **Thực thi Kernel**: Trong quá trình tính toán, vLLM dùng kernel [[PagedAttention]] để truy cập [[KV Cache]] trước đó dưới dạng logical KV block và lưu KV cache mới sinh ra vào các physical KV block. Khi request hoàn tất quá trình sinh (generation), các KV block của nó lập tức được giải phóng để phục vụ cho các request khác.

---

## Chiến lược Lập lịch, Preemption và Khôi phục Trạng thái

vLLM tích hợp các chính sách lập lịch và khôi phục bộ nhớ linh hoạt:

- **Lập lịch FCFS**: Áp dụng chính sách đến trước phục vụ trước (first-come-first-serve - FCFS) cho mọi yêu cầu nhằm đảm bảo tính công bằng và tránh tình trạng đói tài nguyên (starvation).
- **Chính sách Preemption & Eviction**: Khi GPU hết khối vật lý và cần thu hồi tài nguyên (preempt), vLLM ưu tiên phục vụ các yêu cầu đến sớm nhất và preempt các yêu cầu mới nhất trước. Hệ thống áp dụng chính sách loại bỏ khối "toàn bộ hoặc không" (all-or-nothing eviction / swap-out), dựa trên việc một yêu cầu đòi hỏi toàn bộ trạng thái token phải nằm trong bộ nhớ GPU.
- **Gang Scheduling**: Các chuỗi trong cùng một beam được lập lịch theo nhóm (gang-scheduled), luôn được preempt hoặc reschedule cùng nhau.
- **Cơ chế Khôi phục (Swapping & Recomputation)**:
  - **Swapping**: vLLM chuyển các khối [[KV Cache]] đã evict sang bộ nhớ RAM CPU. Không gian swap trên CPU RAM không vượt quá tổng số khối vật lý trong GPU RAM, do đó bị giới hạn bởi bộ nhớ GPU dành cho KV cache.
  - **Recomputation**: vLLM sử dụng phương pháp tính toán lại (recomputation) để khôi phục các block đã bị loại bỏ — một kỹ thuật không khả thi trong các hệ điều hành thông thường. Khi chuỗi bị preempt, hệ thống recompute KV cache với độ trễ recomputation thường thấp hơn độ trễ khởi tạo ban đầu.
  - **So sánh Swapping và Recomputation**: Phương pháp swapping gây chi phí rất lớn khi block size nhỏ do phát sinh nhiều đợt truyền dữ liệu kích thước nhỏ giữa CPU và GPU, trong khi chi phí recomputation giữ nguyên không đổi do không sử dụng KV block. Đối với các block size trung bình từ 16 đến 64, hai cơ chế này đạt hiệu năng end-to-end tương đương nhau.

---

## Mở rộng Phân tán và Triển khai Mã nguồn

vLLM thiết kế cho các môi trường tính toán song song quy mô lớn:

- **Song song kiểu Megatron-LM**: vLLM chia các lớp tuyến tính thành phép nhân ma trận theo khối và đồng bộ kết quả trung gian bằng toán tử all-reduce.
- **Phân chia Attention**: Toán tử [[Attention Mechanism|attention]] được chia trên chiều đầu attention (attention head), trong đó mỗi tiến trình SPMD (Single Program, Multiple Data) xử lý một tập các đầu attention.
- **Quản lý phân tán**: Scheduler trung tâm duy trì một KV cache manager duy nhất; các worker GPU chia sẻ cùng một bảng ánh xạ logical-to-physical, nhưng mỗi worker GPU chỉ lưu một phần [[KV Cache]] tương ứng với các đầu attention của riêng mình. Ở mỗi vòng giải mã, scheduler chuẩn bị block table cho mỗi yêu cầu và truyền broadcast tới các worker GPU.
- **Cấu trúc Mã nguồn & Frontend**: Engine vLLM được viết bằng **8.5K dòng Python** và **2K dòng C++/CUDA**. Frontend sử dụng FastAPI mở rộng giao diện OpenAI API, cho phép tùy chỉnh tham số sampling như độ dài tối đa và beam width $k$.

---

## Kết quả Thực nghiệm và So sánh Hiệu năng

Đánh giá thực nghiệm cho thấy vLLM giảm phân mảnh bộ nhớ và cho phép chia sẻ KV cache giữa các request, đạt mức tăng thông lượng $2\times$–$4\times$ so với [[Orca (LLM Serving Engine)]] và FasterTransformer mà không làm giảm độ chính xác của mô hình.

Bảng dưới đây tổng hợp chi tiết kết quả so sánh hiệu năng của vLLM trên các khối lượng công việc và mô hình khác nhau:

| Mô hình & Cấu hình | Bộ dữ liệu / Workload | Hệ thống so sánh Baseline | Kết quả Hiệu năng & Tăng tốc của vLLM |
| :--- | :--- | :--- | :--- |
| Các mô hình LLM phổ biến | General Workload | FasterTransformer | Duy trì mức tăng tốc độ yêu cầu (request rate) lên tới $22\times$ nhờ lập lịch chi tiết và quản lý bộ nhớ hiệu quả. |
| Chatbot Workload | [[ShareGPT]] | Orca (Oracle) & Orca (Max) | Duy trì request rate cao hơn $1.7\times$–$2.7\times$ so với Orca (Oracle) và $2.7\times$–$8\times$ so với Orca (Max) với độ trễ tương đương. |
| OPT-13B | [[ShareGPT]] | Orca (Oracle) & Orca (Max) | Xử lý nhiều hơn $2.2\times$ yêu cầu đồng thời so với Orca (Oracle) và $4.3\times$ so với Orca (Max). |
| OPT-13B (Chatbot Workload) | [[ShareGPT]] | 3 hệ thống baseline của Orca | Duy trì request rate cao hơn $2\times$ so với cả 3 hệ thống baseline của Orca. |
| OPT-13B (Sampling vs Beam Search) | Alpaca | Orca (Oracle) | Mức cải thiện tăng từ $1.3\times$ trong basic sampling lên $2.3\times$ trong beam search với width $k=6$. |
| LLaMA-13B (Prefix 1-shot: 80 tokens) | WMT16 English-to-German | Orca (Oracle) | Đạt thông lượng cao hơn $1.67\times$ nhờ khả năng chia sẻ prefix. |
| LLaMA-13B (Prefix 5-shot: 341 tokens) | WMT16 English-to-German | Orca (Oracle) | Đạt thông lượng cao hơn $3.58\times$ nhờ khả năng chia sẻ prefix. |
| OPT-175B | Alpaca | Orca (Oracle) & Orca (Pow2) | Lợi thế giảm đi do bộ nhớ GPU lớn cho KV cache và chuỗi ngắn, khiến hệ thống chuyển sang compute-bound thay vì memory-bound. |