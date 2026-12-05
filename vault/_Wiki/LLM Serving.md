---
type: concept
aliases:
- Phục vụ LLM
- Triển khai LLM
- LLM inference serving
tags:
- type/concept
- auto-concept
sources:
- 2026-09-20_arxiv_230906180_Efficient_Memory_Management_fo
summary: LLM serving là vận hành mô hình ngôn ngữ lớn như một dịch vụ nhận nhiều yêu
  cầu cùng lúc; mục tiêu chính là tăng throughput (giảm chi phí mỗi yêu cầu) mà giữ
  độ trễ, và nút thắt là bộ nhớ KV cache.
updated: '2026-12-06'
status: draft
source_count: 1
---

# LLM Serving

**LLM serving** là vận hành một [[Large Language Model]] như **dịch vụ**: nhận rất nhiều yêu cầu đồng thời và sinh phản hồi cho từng yêu cầu. Các hãng đám mây đua nhau cung cấp ứng dụng LLM (trợ lý lập trình, chatbot) dạng dịch vụ host sẵn, nhưng chạy chúng rất đắt — cần nhiều GPU; theo ước tính được trích, xử lý một yêu cầu LLM có thể **đắt gấp 10×** một truy vấn từ khoá truyền thống. Vì vậy mục tiêu số một của hệ thống serving là **tăng throughput — tức giảm chi phí mỗi yêu cầu** — ở cùng mức độ trễ ([vLLM/PagedAttention, SOSP 2023](https://arxiv.org/abs/2309.06180)).

LLM Serving là quá trình triển khai và phục vụ các mô hình ngôn ngữ lớn, tối ưu hoá hiệu năng thông qua **batching**, quản lý độ trễ chuẩn hoá và lựa chọn kích thước batch tối đa dựa trên bộ nhớ GPU.

## Vì sao khó

- **Sinh tự hồi quy (autoregressive):** [[Transformer (deep learning)|Transformer]] sinh từng token một, dựa trên prompt và các token đã sinh; lặp tới khi gặp token kết thúc. Quá trình tuần tự này khiến workload bị **giới hạn bởi bộ nhớ (memory-bound)**, không tận dụng hết sức tính của GPU.  
- **Muốn throughput cao phải gộp lô (batching)** đủ nhiều yêu cầu một lúc — mà muốn gộp nhiều thì bộ nhớ cho từng yêu cầu phải được quản lý hiệu quả.  
- **[[KV Cache]] là phần quyết định:** ví dụ một LLM 13B tham số trên GPU NVIDIA A100 40GB — khoảng **65 %** bộ nhớ là trọng số mô hình (cố định suốt quá trình serving), phần lớn còn lại là KV cache (cấp/thu hồi theo từng yêu cầu), một phần nhỏ cho activation. Trọng số cố định và activation nhỏ, nên **cách quản lý KV cache quyết định batch size tối đa**, và do đó throughput.  
- **KV cache khó quản lý:** nó lớn lên và co lại theo thời gian khi sinh token, độ dài và vòng đời không biết trước. Hệ thống cũ lưu KV cache của mỗi yêu cầu vào vùng nhớ **liên tục**, cấp trước theo độ dài tối đa (vd 2048 token) → phân mảnh trong và ngoài; đo thực tế chỉ **20.4 %–38.2 %** bộ nhớ KV cache thực sự chứa trạng thái token. Chúng cũng không chia sẻ được KV cache giữa các chuỗi của cùng yêu cầu khi dùng parallel sampling hay beam search.

## Hướng giải

[[PagedAttention]] mượn ý tưởng bộ nhớ ảo và phân trang của hệ điều hành để quản lý KV cache theo khối không liên tục; hệ thống [[vLLM]] xây trên nó đạt gần như **không lãng phí** KV cache, chia sẻ KV cache linh hoạt trong và giữa các yêu cầu, và tăng throughput **2–4×** ở cùng độ trễ so với FasterTransformer và Orca — lợi thế lớn hơn khi chuỗi dài hơn, mô hình lớn hơn, [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] giải mã phức tạp hơn. Các hệ thống serving khác trong wiki: [[SGLang]]; các kỹ thuật tối ưu KV cache: [[KV Cache Optimization]], [[KV Cache Sharing and Disaggregation]].

## Kỹ thuật tối ưu

Trong bối cảnh **LLM Serving**, việc **batching** (gộp nhiều yêu cầu LLM vào một batch) là một kỹ thuật then chốt để nâng cao **compute utilization**. Khi các yêu cầu được gộp, chi phí di chuyển trọng số (weight transfer) của mô hình được chia sẻ giữa các yêu cầu, giảm đáng kể thời gian truyền tải và tăng hiệu suất tính toán trên GPU.

Tuy nhiên, **batching** không phải lúc nào cũng suôn sẻ. Các yêu cầu thường tới **asynchronously** và có **độ dài input/output** khác nhau. Để đồng nhất kích thước tensor, hệ thống phải thực hiện **padding**, dẫn đến việc tiêu tốn bộ nhớ và tính toán không cần thiết trên các token “đệm”. Hậu quả là **GPU memory waste** và **queue latency** tăng lên, làm giảm lợi ích mà batching mang lại.

Để đo lường hiệu quả của một pipeline serving, [[Orca (LLM Serving Engine)]] đã giới thiệu **normalized latency**:

\[
L_{\text{norm}} = \frac{\text{Average final latency per request}}{\text{Output length}}
\]

Công thức này chuẩn hoá độ trễ theo độ dài đầu ra, cho phép so sánh công bằng giữa các mô hình hoặc các cấu hình batch khác nhau.

Một yếu tố quyết định khả năng batch là **kích thước batch $B$**. Trong các thí nghiệm, $B$ được đặt **lớn nhất có thể** sao cho **GPU memory** vẫn đủ chứa toàn bộ tensor (bao gồm cả padding). Khi bộ nhớ GPU hạn chế, $B$ phải giảm, dẫn đến giảm mức độ chia sẻ chi phí trọng số và giảm hiệu suất tổng thể.

Tóm lại, **LLM Serving** cần cân bằng ba yếu tố:

| Yếu tố | Lợi ích | Thách thức |
|--------|---------|------------|
| **Batching** | Tăng compute utilization, chia sẻ chi phí trọng số | Padding lãng phí, độ trễ hàng đợi tăng |
| **Normalized latency** | Đánh giá công bằng dựa trên độ dài output | Yêu cầu đo lường chính xác thời gian cuối‑cùng |
| **Batch size $B$** | Tối đa hoá chia sẻ tài nguyên | Giới hạn bởi GPU memory, phụ thuộc vào độ dài input/output |

Việc tối ưu hoá **LLM Serving** đòi hỏi thiết kế hệ thống có khả năng **dynamic batching**, **smart padding** và **adaptive $B$ selection** để khai thác tối đa tài nguyên GPU mà không gây quá tải độ trễ.

## Liên quan
- [[Long-Context Language Model Inference]]
- [[vLLM]]
- [[PagedAttention]]
- [[SGLang]]
- [[KV Cache]]
- [[KV Cache Optimization]]
- [[KV Cache Sharing and Disaggregation]]
- [[Large Language Model]]
- [[NVIDIA]]