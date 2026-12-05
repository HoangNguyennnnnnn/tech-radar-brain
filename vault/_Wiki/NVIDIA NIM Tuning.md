---
type: concept
tags:
- type/concept
sources:
- 2026-12-06_How_NVIDIA_NIM_Tuning_Delivers_2x_Throug
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- NIM Tuning
- NIM tuning
- Performance-optimized NIM profiles
- NIM profile tối ưu hiệu năng
summary: Quy trình agent tự tinh chỉnh cấu hình phục vụ mô hình mở trong NVIDIA NIM
  (KV cache, batching, CUDA graph, speculative decoding), tới 2x throughput/GPU
---

# NVIDIA NIM Tuning

**[[NVIDIA]] NIM Tuning** là cách NVIDIA tạo ra các *profile* cấu hình phục vụ đã tinh chỉnh sẵn cho mô hình mở trong microservice **NVIDIA NIM**. Một vòng lặp agent tự động thử và đo các cài đặt runtime, chỉ giữ cấu hình thắng cấu hình mặc định của engine mã nguồn mở. Theo NVIDIA, trên lưu lượng kiểu production, NIM đã tinh chỉnh đạt **tới 2x output-token throughput mỗi GPU** so với cùng mô hình chạy engine mặc định ([NVIDIA Technical Blog, 04/12/2026](https://developer.nvidia.com/blog/how-nvidia-nim-tuning-delivers-2x-throughput-for-open-models/)).

Tác giả bài: Rajath Narasimha, Arun Venkatesan, Sandeep Agrawal, Donghan Ryu, Anahita Bhiwandiwalla (NVIDIA).

## Vấn đề

Khi có mô hình mở mới, đội suy luận phải chọn checkpoint, độ chính xác số và engine tương thích, rồi chỉnh [[KV Cache]], batch size, CUDA graphs, kernel và [[Speculative Decoding]] cho từng loại GPU để đạt mục tiêu độ trễ và thông lượng. Việc này có thể mất **vài tuần cho mỗi mô hình**, và mỗi lần nâng cấp framework lại phải kiểm tra hiệu năng lại từ đầu. Cấu hình mặc định của engine ([[vLLM]], [[SGLang]]) thường còn dư địa để tăng thông lượng ở cùng giới hạn độ trễ.

**Phạm vi:** chỉ tinh chỉnh *runtime*. Trọng số, checkpoint, độ chính xác, loại và số GPU, độ dài ngữ cảnh đều giữ nguyên.

## Phương pháp

Quy trình tìm cấu hình là một vòng agent "có cổng đo": agent đặt giả thuyết, sinh bản vá cấu hình, benchmark trên GPU thật, và chỉ giữ thay đổi qua được cổng độ trễ + độ chính xác. Chi tiết từng bước: [[Tinh chỉnh suy luận bằng agent có cổng đo]].

### Tiêu chí benchmark

| Yếu tố | Giá trị |
|---|---|
| Mục tiêu | Tối đa hóa output-token throughput trung bình mỗi GPU |
| Ràng buộc độ trễ | Mean inter-token latency (ITL) ≤ 20 ms và mean time to first token (TTFT) ≤ 10 s |
| Cố định | Checkpoint, precision, tensor parallelism (TP), context length |
| Lưu lượng (NVIDIA Dynamo AIPerf, streaming) | Agentic: ~64K token vào / 400 token ra; multiturn chat: ~8K vào / 1K ra; quét nhiều mức concurrency |
| Cổng tin cậy | Loại điểm vận hành có > 1% request lỗi |
| So sánh cùng tải | Chọn concurrency cho throughput cao nhất mà vẫn đạt cả hai giới hạn độ trễ ở **mọi** lần chạy lặp; baseline đo ở cùng concurrency |
| Kiểm chứng | Chạy lại qua entry point NIM; chỉ phát hành nếu thắng cả baseline lẫn profile NIM hiện có |

### Kỹ thuật có trong các profile đã phát hành

- **Độ chính xác & dung lượng KV cache:** FP8 KV cache; offload KV cache sang bộ nhớ host cho mô hình ngữ cảnh dài. FP8 KV cache giảm khoảng một nửa dung lượng lưu KV so với BF16, chừa chỗ cho batch lớn hơn.
- **Độ chính xác activation MoE:** MXFP8 cho lớp MoE của các mô hình gpt-oss.
- **Batching & lập lịch:** token budget mỗi batch, kích thước batch prefill, giới hạn số request đang chạy, lập lịch bất đồng bộ.
- **CUDA graphs & biên dịch:** capture CUDA graph kích thước lớn hơn và compiler fusion để giảm chi phí khởi chạy kernel mỗi bước.
- **Chọn kernel:** kernel attention và MoE khớp với từng GPU và checkpoint.
- **Speculative decoding:** MTP, EAGLE3 và draft head có sẵn, chỉ bật khi profile đạt yêu cầu chính sách và độ chính xác.

## Kết quả

### Bốn mô hình tiêu biểu (NIM LLM bản 2.1.6, đều đạt ITL ≤ 20 ms)

| Mô hình | GPU / cấu hình | Mức tăng | Concurrency | ITL | TTFT | Baseline vLLM |
|---|---|:--:|:--:|:--:|:--:|:--:|
| Gemma 4 26B A4B IT | 1× H200, TP1, BF16 | 2x | 8 | 14.5 ms | 1.2 s | 258 tok/s/GPU |
| Llama-3.1-8B-Instruct | GB300 NVL72, TP1, NVFP4 | 1.96x | 32 | 15.4 ms | 334 ms | 1027 tok/s/GPU |
| NVIDIA Nemotron 3.5 Lightning 30B | 1× B200, TP1, BF16 | 1.88x | 64 | 11.8 ms | 1.5 s | 3035 tok/s/GPU |
| GPT-OSS-120B | 1× B200, TP1, MXFP4 KV, EAGLE3 | 1.82x | 16 | 7.1 ms | 278 ms | 1291 tok/s/GPU |

### Toàn bộ danh mục

Trên **37 mô hình**, **58 cặp mô hình–GPU** (B200, H200, GB300 NVL72), ở concurrency cao nhất còn đạt ITL ≤ 20 ms và TTFT ≤ 10 s: **trung bình nhân (geometric mean) 1.39x** so với engine mã nguồn mở mặc định.

- **Tăng nhiều nhất:** Gemma 4 26B (2.01x trên H200), [[Llama 3.1 8B]] Instruct (1.96x trên GB300).
- **Tăng ít nhất:** Nemotron 3 Nano trên B200, Nemotron 3.5 Content Safety trên H200, Mistral Small 4 trên H200 chỉ lệch khoảng 3% so với mặc định, vì cấu hình mặc định đã gần biên hiệu quả.
- **Phụ thuộc phần cứng:** Mistral Small 4 tăng 1.63x trên B200 nhưng không tăng trên H200; Nemotron 3 Super tăng nhiều hơn trên H200 (1.71x) so với B200 (1.47x).
- **Không cần speculative decoding vẫn tăng mạnh:** Gemma 4 26B đạt 2.01x trên H200, Llama 3.1 8B Instruct đạt 1.96x trên GB300 và 1.84x trên B200 mà profile không bật speculative decoding.

## Bài học NVIDIA rút ra

1. **Speculative decoding góp phần vào mức tăng:** engine phát nhiều token được chấp nhận mỗi bước decode, nên cùng ngân sách ITL phục vụ được concurrency cao hơn.
2. **Chỉnh cấu hình thôi cũng đáng kể:** với Llama 3.1 8B Instruct, mức tăng có thể đến từ FP8 KV cache, compiler fusion và CUDA graph lớn hơn.
3. **Phần cứng và kiến trúc quyết định nút thắt:** băng thông và dung lượng bộ nhớ cao hơn của B200 có thể cho mô hình dense nhiều dư địa batching hơn dưới giới hạn ITL; trên H200, bước decode của mô hình MoE bị ràng buộc hơn nên có thể hưởng lợi nhiều hơn từ speculative decoding.
4. **Mỗi mô hình phản ứng khác nhau:** tuỳ kiến trúc, kích thước, kiểu attention, bố trí expert và họ mô hình; mô hình nhỏ như Nemotron 3 Nano có thể đã gần biên hiệu quả ngay với mặc định.

## Hệ sinh thái

- Các đợt tối ưu bao phủ họ Nemotron, Meta Llama, OpenAI GPT-OSS, Mistral, Google Gemma.
- NVIDIA cùng cộng đồng [[vLLM]] và [[SGLang]] làm công thức phục vụ (serving recipe) cho mô hình mới trên Hopper và Blackwell.
- **Elice Cloud**, một sovereign AI cloud ở Hàn Quốc, đang dùng NIM đã tối ưu cho giáo dục và dịch vụ công (ví dụ AI tutor cho học sinh và giáo viên).
- Có 37 mô hình trong bộ sưu tập *Certified NIM: LLM & VLM*; benchmark bằng NIM benchmarking guide và AIPerf (repo NVIDIA Dynamo AIPerf).

## Hạn chế và điều nguồn chưa nói

- "2x" là mức **tối đa**; mức điển hình trên toàn danh mục là **1.39x**, và có mô hình gần như không tăng.
- Baseline là engine mã nguồn mở với cài đặt **mặc định**, không phải cấu hình do chuyên gia tự chỉnh tay.
- Kết quả do chính NVIDIA đo, chỉ trên GPU NVIDIA (B200, H200, GB300 NVL72).
- Nguồn không nêu mô hình LLM nào điều khiển agent, thời gian/chi phí mỗi đợt tinh chỉnh, hay bộ kiểm tra độ chính xác cụ thể.

## Liên quan

- Tinh chỉnh suy luận bằng agent có cổng đo
- Speculative Decoding
- [[KV Cache]]
- [[LLM Serving]]
- [[vLLM]]
- [[SGLang]]