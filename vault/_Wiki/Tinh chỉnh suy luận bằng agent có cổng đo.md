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
- Agentic measurement-gated tuning
- Measurement-gated search
- Agentic inference tuning
- Vòng tinh chỉnh agent của NIM
summary: Vòng lặp AI agent đặt giả thuyết → vá cấu hình → benchmark GPU thật → chỉ
  giữ thay đổi qua cổng độ trễ/độ chính xác; cách NVIDIA dựng profile NIM
---

# Tinh chỉnh suy luận bằng agent có cổng đo

Đây là vòng lặp tự động mà [[NVIDIA]] dùng để biến việc tinh chỉnh suy luận thành một **bài toán tìm kiếm có cổng đo (measurement-gated search problem)**: mỗi ý tưởng tối ưu chỉ được giữ khi số đo thật trên GPU chứng minh nó tốt hơn. Kết quả của vòng này là các profile của [[NVIDIA NIM Tuning]] ([NVIDIA Technical Blog, 04/12/2026](https://developer.nvidia.com/blog/how-nvidia-nim-tuning-delivers-2x-throughput-for-open-models/)).

## Những gì giữ cố định trong mỗi đợt

Mỗi đợt tối ưu (optimization campaign) khoá cứng: container NIM, checkpoint mô hình, topology GPU, độ dài ngữ cảnh và traffic trace. Thứ duy nhất được phép đổi là cấu hình phục vụ, và mọi thay đổi đều bị chấm theo giới hạn mean inter-token latency 20 ms.

## Các bước của một vòng lặp

1. **Sinh giả thuyết.** Một AI agent đọc dữ liệu benchmark của các vòng trước, rồi viết giả thuyết gồm ba phần: cơ chế cụ thể, kết quả dự kiến, và tiêu chí bác bỏ (refutation criteria).
2. **Xếp hạng tất định.** Một thuật toán xếp hạng *tất định* (không phải LLM) chấm từng ứng viên theo năm tiêu chí: confidence, observability, headroom, relevance, projected impact. Nó chọn một tập **tối đa 5** giả thuyết không xung đột nhau.
3. **Chuyển thành bản vá cấu hình.** Mỗi giả thuyết được đổi thành patch rời rạc trên các nhóm: độ chính xác [[KV Cache]], tham số batching, kích thước CUDA graph, [[Speculative Decoding]].
4. **Benchmark trên GPU thật.** Chạy cấu hình mới trên GPU Hopper và Blackwell dành riêng, thu throughput, độ trễ, log và trace NVIDIA Nsight.
5. **Qua cổng.** Ứng viên phải đồng thời: đạt mục tiêu độ trễ, cải thiện đánh đổi throughput–độ trễ, và qua kiểm tra độ chính xác (accuracy validation). Kết quả, dù thắng hay thua, làm đầu vào cho vòng sau.
6. **Kiểm chứng trước khi phát hành.** Cấu hình thắng được chạy lại qua entry point NIM, so với engine mã nguồn mở mặc định và các công thức đã công bố ở cùng mức concurrency. Nó chỉ trở thành profile NIM chính thức sau khi vượt các mặc định hiện có **và** qua một vòng engineering review của con người.

## Vì sao thiết kế như vậy

- **Agent đề xuất, số đo quyết định.** LLM chỉ sinh ý tưởng; việc chọn ý nào để thử do thuật toán tất định làm, và việc giữ hay bỏ do benchmark làm.
- **Giả thuyết có tiêu chí bác bỏ** nên mỗi lần thử đều cho ra kết luận rõ ràng, không chỉ "có vẻ nhanh hơn".
- **Tối đa 5 thay đổi không xung đột mỗi vòng** giúp biết được thay đổi nào gây ra hiệu ứng.
- **Tự động hoá ở quy mô lớn:** theo NVIDIA, pipeline này kiểm thử và xác thực cấu hình cho hàng chục mô hình mở mỗi chu kỳ phát hành, và lưu đủ số đo thử nghiệm cho từng profile, thay cho vài tuần chỉnh tay mỗi mô hình.

## Điều nguồn chưa nói

Nguồn không nêu: agent dùng mô hình LLM nào, mỗi đợt chạy bao nhiêu vòng hay tốn bao nhiêu giờ GPU, công thức cụ thể của thuật toán xếp hạng, và bộ dữ liệu dùng để kiểm tra độ chính xác.

## Liên quan

- [[NVIDIA NIM Tuning]]
- [[AI Agent]]
- Speculative Decoding
- [[KV Cache]]