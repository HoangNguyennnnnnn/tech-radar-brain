---
aliases:
- Platonic Representation Theorem
- Proving and Improving the Platonic Representation Hypothesis with JEPAs
- arXiv 2610.39302
source_count: 1
sources:
- 2026-12-18_arxiv_261039302_Proving_and_Improving_the_Plat
status: draft
summary: 'Bài arXiv 2610.39302: JEPA huấn luyện riêng trên nhiều modality với good
  views học cùng biểu diễn tới một phép xoay; 109M text JEPA vượt LLM 72B về căn chỉnh'
tags:
- type/concept
type: concept
updated: '2026-12-18'
---

# Định lý biểu diễn Platonic (Balestriero & LeCun)

Bài *"Proving and Improving the Platonic Representation Hypothesis with JEPAs"* — Randall Balestriero (Brown, AMI Labs), Yann LeCun (NYU, AMI Labs), arXiv 2610.39302, 2026-10-29. Mục tiêu: biến [[Giả thuyết biểu diễn Platonic (PRH)]] từ quan sát thành định lý cho JEPA, rồi dùng định lý để *cải thiện* độ căn chỉnh.

## Mô hình lý tưởng
- Thế giới là tập hữu hạn trạng thái z với xác suất p(z) > 0; mỗi modality m quan sát qua phép hiển thị **đơn ánh** x = g_m(z) (pixel của ảnh, token của caption).
- JEPA của modality m học trên cặp dương (g_m(z), g_m(z′)), (z, z′) ~ π_m đối xứng, hai biên đều là p. Mục tiêu: L_m(f) = E ℓ(f(g_m(z)), f(g_m(z′))) + Ω(f) — số hạng dự đoán ℓ cộng số hạng chống sụp đổ Ω, cả hai bất biến với phép xoay. Predictor là hàm đồng nhất (JEPA kiểu world model có predictor học được thì không thuộc phân tích).
- JEPA có chống sụp đổ bậc hai được làm trắng (whitened) học **các vector riêng đầu của đồ thị mà cặp dương vẽ ra** — dạng quần thể của Laplacian eigenmaps; duy nhất tới phép xoay khi phổ có khe (spectral gap).

## Các kết quả lý thuyết
1. **Định lý biểu diễn Platonic**: nếu các modality cùng hiển thị một thế giới và cặp dương của chúng nối *cùng những trạng thái thế giới*, bài toán huấn luyện của chúng là một bài toán viết trong các hệ toạ độ khác nhau → nghiệm trùng nhau tới **một phép xoay** mỗi modality, với bất kỳ số modality nào. Giả định then chốt: nghiệm duy nhất tới phép xoay (có với JEPA làm trắng dưới spectral gap; với SIGReg của LeJEPA thì để là giả định).
2. **Khi cặp dương khác nhau**: sai lệch sau phép xoay tốt nhất bị chặn bởi độ khác nhau giữa hai đồ thị cặp dương và độ rộng khe phổ. Hướng nằm sau khe lớn được bảo vệ; hướng gần cuối phổ không nhất thiết khớp. Kiểm trên 300 thế giới hữu hạn ngẫu nhiên (8–39 trạng thái, k = 1–5): sai số luôn dưới cận.
3. **Cần bao nhiêu cặp**: hai momen đầu của dữ liệu không ghép cặp không tìm ra phép xoay; **k cặp** ở vị trí tổng quát là đủ xác định nó.
4. **Nhiễu tốn chiều**: cặp dương chỉ làm hỏng một quan sát khiến encoder dành chiều cho nhiễu của modality → xem [[Good-view và bad-view JEPA]]; next-token prediction là một [[Good-view và bad-view JEPA|bad-view JEPA]].

## Kết quả thực nghiệm chính
- Flickr30k (ViT-S từ đầu, BERT-S 33M, LeJEPA λ = 0.02, không encoder nào thấy modality kia): good-view JEPA truy hồi đúng caption đầu tiên cho 4,4% ảnh test qua một phép xoay (44 lần ngẫu nhiên). Với DINOv2 ViT-B/14 đóng băng: R@1 .246 (gấp đôi bad-view .133, next-token .118, Qwen2.5-0.5B .135); fit phép xoay trên 30k cặp → .346.
- Căn chỉnh tập trung ở các hướng phổ đầu: tương quan ảnh–chữ 0,70 ở hướng chính đầu tiên, giảm còn ~0,1 ở hướng thứ 60.
- Quy mô (BERT-B 109M, 900M mẫu từ chữ của 940M ảnh web Recap-DataComp, đọc 116B token chữ): trên benchmark WIT-1024 của bài PRH gốc, mutual 10-NN với DINOv2 ViT-B = **.184**, trên Qwen2.5-72B (.154) và Llama-3-70B (.151); next-token cùng dữ liệu .111, bad-view .088. CKA .507 so với .418 của Qwen2.5-72B.
- **Luật scaling của căn chỉnh**: R@1 = a + d·log M + b·log(1 + q^α M^β N^γ / c) (q = tỉ lệ mục có good view, M = số mẫu, N = số ảnh). Fit 45 ô lưới tới 80M mẫu (RMSE .007), dự đoán trước 85 lượt mới với RMSE .0093 — ngang chênh lệch giữa hai seed (.0096). Gãy khi ra xa: ở 320M mẫu đoán dư cho các lượt có good view (không có số hạng cho dữ liệu lặp).
- **Ứng dụng**: captioner chỉ fit *một phép xoay* trên cặp ảnh–caption (DINOv2/DINOv3 đóng băng + decoder huấn luyện chỉ trên chữ, thêm nhiễu Gauss σ = (c⁻² − 1)^½ ≈ 3 khớp với cosine dư c ≈ .3): CIDEr .838 trên COCO; video MSR-VTT CIDEr .246 dù không thành phần nào thấy video. Phép xoay chuyển miền tốt hơn ánh xạ tuyến tính tự do (COCO .802 so với .635). Căn chỉnh không cần cặp nào: vượt mọi độ chính xác zero-shot mà benchmark Schnaus et al. báo cáo.

## Lưu ý tác giả tự nêu
- Một seed thứ tư (trọng số SIGReg gấp đôi) chỉ đạt .121 trên WIT; trung bình 4 seed .168 — vẫn trên mọi LLM đã đo.
- Recaptioner viết phần lớn chữ huấn luyện nhìn ảnh qua CLIP ViT-L/14.
- Ít nhất 43/1.024 caption của WIT có trong alt-text Recap-DataComp (bỏ đi thay đổi ≤ .002).
- Định lý chỉ cho mô hình lý tưởng (tối ưu quần thể, hiển thị đơn ánh, nghiệm duy nhất tới phép xoay); không thí nghiệm nào thoả đúng các giả thiết. Phản biện: [[Phản biện cặp cùng trạng thái cho định lý biểu diễn Platonic]].

## Liên quan
- Giả thuyết biểu diễn Platonic (PRH) · [[Good-view và bad-view JEPA]]
- Nguồn: [arXiv 2610.39302](https://arxiv.org/abs/2610.39302)