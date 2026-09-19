---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Tài liệu chi tiết về cấu hình phần cứng, tập dữ liệu tiền huấn luyện và quét siêu tham số cho các mô hình LCLM."
aliases: ["LCLM Training Datasets", "Architecture Search and Training LCLM"]
---

# LCLM Architecture Search and Training Datasets

Tài liệu chi tiết về cấu hình phần cứng, các tập dữ liệu tiền huấn luyện tiếp theo (continual pre-training), và quét siêu tham số của họ mô hình [[LCLM (Latent Context Language Models)]].

## Tập dữ liệu Huấn luyện Tiếp theo (Continual Pre-training Datasets)
Quá trình huấn luyện dòng mô hình LCLM sử dụng hỗn hợp dữ liệu phong phú với tổng cộng $192.06\mathrm{M}$ mẫu và $283.78\mathrm{B}$ token trước khi nén. Các tập dữ liệu thành phần bao gồm:
- **Nemotron CC dataset**: $84.84\mathrm{M}$ mẫu, $60.69\mathrm{B}$ token trước nén.
- **Nemotron Code dataset**: $46.85\mathrm{M}$ mẫu, $51.18\mathrm{B}$ token trước nén.
- **Nemotron Reasoning dataset**: $16.62\mathrm{M}$ mẫu, $52.32\mathrm{B}$ token trước nén.
- **Longmino dataset**: $0.548\mathrm{M}$ mẫu, $26.62\mathrm{B}$ token trước nén.
- **SFT dataset**: $20.67\mathrm{M}$ mẫu, $42.21\mathrm{B}$ token trước nén.
- **Reconstruction dataset**: $23.53\mathrm{M}$ mẫu, $50.75\mathrm{B}$ token trước nén.

Để chuẩn hóa chất lượng, Qwen3-235B-A22B-Instruct-2507 được dùng để tái tạo mục tiêu cho các tập dữ liệu công khai cũ, trong khi Qwen3-30B-A3B-Instruct-2507 (cùng với Qwen3-235B-A22B-Instruct-2507 phát hành theo giấy phép Apache-2.0) tạo ra các phần bù tổng hợp (synthetic completions). Tổng dữ liệu tinh chỉnh hướng dẫn (SFT) chứa $17.32\mathrm{M}$ mẫu với $68.62\mathrm{B}$ token trước nén và $21.63\mathrm{B}$ token sau nén, phân bổ cho Long-Context Instruction Tuning ($7.32\mathrm{M}$ mẫu, chiếm $49.16\%$ token sau nén), General Instruction Following ($5.26\mathrm{M}$ mẫu, chiếm $20.91\%$), và Reconstruction Data ($2.08\mathrm{M}$ mẫu, chiếm $12.05\%$).

## Môi trường Phần cứng và Thử nghiệm Kiến trúc
Các thí nghiệm tiền huấn luyện từ đầu được chạy trên $16$ node GPU MI300A (mỗi node chứa $4$ GPU). Các thí nghiệm huấn luyện tiền huấn luyện tiếp theo toàn diện cho mô hình $0.6\mathrm{B}-4\mathrm{B}$ được thực hiện trên $32$ node GPU MI300A ($4$ GPU mỗi node), trong khi các thử nghiệm mở rộng sử dụng encoder Qwen3-Embedding-4B và decoder [[Llama 3.1 8B]] (hoặc Qwen3-8B) chạy trên các cụm H200 gồm $32$ node. 

Để chống quá khớp prompt (prompt overfitting), một ngân hàng gồm $100$ mẫu prompt cho mỗi nguồn được áp dụng. Các quy tắc gói gọn (packing) tài liệu xử lý tài liệu dài trên $16384$ token giữ lại $8192$ token có thể huấn luyện và nhận $4-8$ cặp phân đoạn, tài liệu dưới $2048$ token nhận $1$ cặp, và tin nhắn ngắn dưới $32$ token luôn được bọc toàn bộ.

---

## Liên quan
- [[Nghiên cứu Kiến trúc và Tối ưu hóa LCLM]]
- [[Huấn luyện tiền liên tục (Continual Pre-training)]]
- [[Huấn luyện và Quy trình Đào tạo LCLM]]