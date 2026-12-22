---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-22'
---

# Mô hình Sinh Khuếch tán và Tối ưu hoá Sampling — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Sinh Khuếch tán và Tối ưu hoá Sampling]] · 3 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Mô hình khuếch tán không gian liên tục (Continuous Diffusion) dành cho văn bản như Embedded Language Flows (ELF) thường yêu cầu 32-64 bước khử nhiễu, gây trễ lớn khi triển khai thực tế. Phương pháp AdaELF giải quyết điểm nghẽn này bằng cách theo dõi độ lệch L2 giữa các dự đoán $\hat{x}_0$ liên tiếp. Khi nhận thấy ước lượng không gian ẩn đã hội tụ, AdaELF kích hoạt dừng sớm. Kỹ thuật không cần huấn luyện này giúp AdaELF tăng tốc thời gian chạy thực tế từ 3.0 đến 4.2 lần trên các tập dữ liệu WMT14, XSum và OpenWebText, đồng thời cải thiện độ phức tạp perplexity từ 23.4 xuống 21.0.

Đối với sinh hình ảnh, mô hình Transformer khuếch tán dạng lặp (Looped-DiTs) nâng cao chất lượng ảnh nhờ tinh chỉnh liên tục qua các khối layer dùng chung, nhưng lại làm gia tăng chi phí tính toán. Kiến trúc C-Looped-DiTs khắc phục hạn chế này bằng cách đưa vào module nén token dựa trên độ hỗn loạn vùng (entropy-based region grouping). Các vùng có độ phức tạp thấp sẽ được nén trước khi đi vào vòng lặp và giải nén sau đó, giúp giảm 40% tổng chi phí tính toán trong quá trình lấy mẫu mà vẫn duy trì chất lượng ảnh tương đương trên các benchmark GenEval, DPG và SpatialGenEval.

Cuối cùng, nghiên cứu lý thuyết về mô hình sinh ngẫu nhiên mở rộng sang các quá trình không phải Gaussian (non-Gaussian dynamics). Bằng cách sử dụng dòng xác suất score phân số có thứ tự (ordered bridge fractional score) và xây dựng phương trình vi phân thường (ODE) tương đương, nghiên cứu đã đưa khung Denoising Score Matching (DSM) ứng dụng thành công cho mô hình cầu Lévy. Thử nghiệm trên CIFAR-10, CelebA-64 và AFHQ-64 cho thấy phương pháp mới đạt hiệu năng vượt trội trong các bài toán làm sạch ảnh (denoising) và [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|khôi phục ảnh]] khuyết góc ([[Radar — Mô hình Sinh Ảnh-Video Dựa trên Diffusion & Autoregressive|inpainting]]).

---

## Nguồn (3)
- [[2026-12-17_radar_AdaELF_Adaptive_Sampling_for_E|AdaELF: Adaptive Sampling for Efficient Embedded Language Flows via Convergence-Aware Early Stopping and $\hat{x}_0$-Decoding]] · [link](https://arxiv.org/abs/2612.23806) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_C-Looped-DiTs_Compressed_Loope|C-Looped-DiTs: Compressed Looped Diffusion Transformers for Efficient Text-to-Image Synthesis]] · [link](https://arxiv.org/abs/2612.23492) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Fractional_Score_Probability_F|Fractional Score Probability Flows for L\'{e}vy Bridge Generative Models]] · [link](https://arxiv.org/abs/2612.23747) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp DiffPrompt thích ứng liên tục tại thời điểm kiểm tra (Continual TTA)]]