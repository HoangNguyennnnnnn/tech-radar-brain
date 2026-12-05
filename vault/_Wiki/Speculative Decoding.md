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
- Giải mã dự đoán
- Speculative decoding
- Giải mã suy đoán
summary: 'Kỹ thuật tăng tốc sinh token: nháp nhiều token rồi mô hình đích duyệt một
  lượt, phát nhiều token được chấp nhận mỗi bước decode (MTP, EAGLE3, draft head)'
---

# Speculative Decoding

**Speculative decoding** (giải mã dự đoán) là kỹ thuật tăng tốc giai đoạn sinh token của [[Large Language Model]]. Một cơ chế nháp đề xuất trước nhiều token, rồi mô hình đích kiểm tra cả loạt, nhờ vậy engine phát ra **nhiều token được chấp nhận trong mỗi bước decode** thay vì một token ([[[NVIDIA]] Technical Blog, 04/12/2026](https://developer.nvidia.com/blog/how-nvidia-nim-tuning-delivers-2x-throughput-for-open-models/)).

## Cơ chế (kiến thức nền, không từ nguồn)

- Bình thường mô hình sinh từng token một, mỗi token cần một lượt chạy toàn mạng, lượt sau phải chờ lượt trước.
- Với speculative decoding, bộ nháp (draft) đoán trước *k* token. Mô hình đích chạy **một lượt** để kiểm cả *k* token: giữ phần đầu khớp với lựa chọn của nó, và tự sinh lại từ token đầu tiên bị từ chối.
- Với quy tắc chấp nhận chuẩn, phân phối đầu ra giống hệt khi mô hình đích tự sinh (lossless); lợi ích phụ thuộc tỉ lệ token nháp được chấp nhận.

## Các biến thể được nhắc trong nguồn

- **MTP (Multi-token prediction):** mô hình dự đoán nhiều token tương lai làm bản nháp.
- **EAGLE3:** mô hình nháp chuyên dụng; profile GPT-OSS-120B trên B200 của [[NVIDIA NIM Tuning]] dùng EAGLE3.
- **DSpark:** draft model được NVIDIA liệt kê cùng MTP và EAGLE3.
- **Built-in draft heads:** đầu nháp có sẵn trong mô hình.

## Khi nào có lợi (theo số đo NIM)

- Vì mỗi bước decode ra nhiều token, **cùng ngân sách inter-token latency (ITL) phục vụ được concurrency cao hơn**, tức nhiều token hơn mỗi GPU.
- Trên H200, mô hình mixture-of-experts (MoE) có bước decode bị ràng buộc hơn nên có thể hưởng lợi nhiều hơn từ speculative decoding.
- **Không phải lúc nào cũng cần:** một số mô hình có mức tăng lớn nhất trong danh mục NIM mà profile không bật speculative decoding (xem [[NVIDIA NIM Tuning]]).
- Trong NIM, speculative decoding chỉ được bật cho profile đạt yêu cầu chính sách và độ chính xác.

## Liên quan
- [[Generation-time correction (LLM)]]

- [[NVIDIA NIM Tuning]]
- [[Tinh chỉnh suy luận bằng agent có cổng đo]]
- [[LLM Serving]]
- [[vLLM]]
- [[KV Cache]]