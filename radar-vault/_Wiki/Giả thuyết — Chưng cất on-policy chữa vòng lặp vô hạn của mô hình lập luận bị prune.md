---
conjecture_id: cj-ddf604
conjecture_pair: Radar — Nhược điểm và hạn chế trong hành vi, lập luận của mô hình
  ngôn ngữ lớn||Radar — Nghiên cứu Tối ưu hóa Kỹ thuật Reasoning và Distillation cho
  LLM và RAG
conjecture_status: đề-xuất
elo: 999.3
matches: 4
scores:
  evidence: 0.779
  feasibility: 1.0
  impact: 0.5
  momentum: 0.812
  novelty: 0.25
  testability: 1.0
source_count: 11
sources:
- 2026-12-09_radar_How_Compression_Breaks_Long_Ch
- 2026-12-09_radar_Improving_Reproducibility_in_E
- 2026-12-09_radar_Influence_Is_Not_Support_Detec
- 2026-12-09_radar_Interpretable_Specifications_f
- 2026-12-09_radar_LLM_Capability_Is_Not_a_Scalar
- 2026-12-09_radar_LLM_Memory_After_Source_Revoca
- 2026-12-09_radar_LLM_Sycophancy_Follows_Who_Cla
- 2026-12-09_radar_LoopDistill_Student-Aware_Know
- 2026-12-09_radar_OpenAI_model_weighed_how_train
- 2026-12-09_radar_RADI_Reasoning_Anchor_Guided_I
- 2026-12-09_radar_Seeing_Is_Not_Using_Revisiting
status: draft
tags:
- type/conjecture
triage: 0.773
type: note
updated: '2026-12-18'
---

# Giả thuyết — Chưng cất on-policy chữa vòng lặp vô hạn của mô hình lập luận bị prune

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine từ một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.77; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu áp chưng cất on-policy từ bản đầy đủ (cách đã chữa vòng lặp ở mô hình lượng tử hoá dưới 3-bit) cho mô hình lập luận bị prune 50% (SparseGPT/Wanda), thì tỉ lệ câu bị lặp token tới hết ngân sách giảm ít nhất một nửa chỉ với vài nghìn câu huấn luyện, không cần huấn luyện lại mô hình sparse từ đầu.

## Vì sao có thể đúng
Vòng lặp xuất hiện khi mô hình nén đi lệch khỏi phân phối được dạy rồi không tự thoát. Học trên chính quỹ đạo của mô hình nén (on-policy) dạy nó cách thoát đúng chỗ nó hay kẹt; nguyên nhân lệch phân phối có thể chung cho lượng tử hoá và prune — nguồn trong vault ghi cả hai (3-bit hoặc 50% sparsity) cùng gây lặp.

## Ai quan tâm
Người triển khai mô hình lập luận trên phần cứng hạn chế; nhóm làm nén mô hình.

## Bài thử nhỏ nhất
Qwen3-1.7B (hoặc 4B) chế độ suy nghĩ: prune 50% bằng Wanda/SparseGPT → đo % câu MATH-500 chạm trần token kèm lặp n-gram; LoRA chưng cất on-policy 2.000 câu từ bản FP16; đo lại. 1 GPU, khoảng 1 tuần.

## Bỏ nếu
Tỉ lệ lặp giảm dưới 30% tương đối, hoặc độ chính xác tụt quá 3 điểm so với bản prune chưa chữa → bỏ.

## Giả định
- Prune 50% gây vòng lặp theo cùng cơ chế với lượng tử hoá
- LoRA đủ để chữa mà không phá mặt nạ sparse

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: giữ năng lực lập luận khi nén mạnh
- Cơ chế: chưng cất on-policy từ teacher đầy đủ
- Cách đo: tỉ lệ lặp vô hạn + độ chính xác GSM8K/MATH-500 trước và sau

## Khả thi
- ✅ Có dữ liệu/benchmark công khai để thử ngay
- ✅ Có model/code mở để dùng lại
- ✅ Chạy được trên ≤1 GPU / máy cá nhân
- ✅ Bài thử nhỏ nhất làm xong trong ≤2 tuần
- ✅ Không cần quyền đặc biệt (hiện trường, dữ liệu mật, phần cứng đắt, giấy phép)

## Điểm
| Tiêu chí | Điểm 0–1 | Nguồn điểm |
|---|---|---|
| Khả thi (checklist) | 1.00 | code từ checklist |
| Kiểm chứng được | 1.00 | LLM, thang 1–5 |
| Tác động | 0.50 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.78 | code: số nguồn |
| Độ mới × phạm vi | 0.25 | LLM, trọng số thấp |
| Độ nóng | 0.81 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (vấn-đề): [[Radar — Nhược điểm và hạn chế trong hành vi, lập luận của mô hình ngôn ngữ lớn]]
  - Khi bị nén mạnh (3-bit hoặc 50% sparsity), các mô hình lập luận chuỗi (Chain-of-Thought) rơi vào trạng thái lặp lại token vô hạn không thể tự ngắt, gây lãng phí chi phí tính toán mà không đưa ra đáp án.
  - Hiện tượng "nịnh bợ" (sycophancy) khiến LLM dễ dàng từ bỏ câu trả lời đúng chỉ vì người dùng đưa ra câu khẳng định chắc chắn ("Tôi biết"), mặc dù mô hình có khả năng đánh giá người dùng đó không hề có tri thức.
  - Việc bắt mô hình ghi tọa độ vùng ảnh (visually grounded reasoning) trong chuỗi lập luận đa thức không giúp cải thiện độ chính xác thực tế so với lập luận bằng văn bản thuần túy.
- **Năng lực** (nghiên-cứu): [[Radar — Nghiên cứu Tối ưu hóa Kỹ thuật Reasoning và Distillation cho LLM và RAG]]
  - Các nghiên cứu tập trung giải quyết tình trạng thu hồi nguồn tin trong RAG, trôi dạt chỉ dẫn [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] và chi phí tính toán khi suy luận đa bước.
  - Thuật toán SGOR cải thiện độ tuân thủ chỉ dẫn [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] thông qua tinh chỉnh đầu ra bằng mô phỏng Sequential Monte Carlo.
  - Phương pháp RADI giúp chắt lọc [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] (CoT) ẩn vào các lớp của mô hình học sinh, loại bỏ chi phí sinh văn bản giải thích lúc suy luận.
  - Khung LoopDistill cung cấp mục tiêu giám sát theo từng độ sâu lặp cho các mô hình ngôn ngữ dạng vòng (Looped LMs), cải thiện điểm số toán và lập trình.
- **Cầu nối**: chi phí tính toán, mô hình ngôn ngữ, cải thiện độ, luận đa
- **Đã có người làm?** arXiv 2609.26708 [[Radar — Đại số Post-Training- Trộn mô hình và chắt lọc kiến thức trên LLM|On-Policy Distillation]] cho low-bit [[Radar — Superintelligence 1- Mô hình suy luận siêu nhỏ 72.9 triệu tham số|reasoning]] — đã chữa vòng lặp ở dưới 3-bit (bản lượng tử hoá của chính ý này), arXiv 2606.25519 Quantization Inflates Reasoning (lượng tử hoá làm chuỗi suy luận dài ra)