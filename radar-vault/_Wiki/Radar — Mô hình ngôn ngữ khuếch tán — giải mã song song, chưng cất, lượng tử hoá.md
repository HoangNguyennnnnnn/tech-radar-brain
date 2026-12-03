---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-summary]
aliases: ["diffusion language model", "giải mã song song", "masked diffusion", "chưng cất", "lượng tử hoá"]
updated: 2026-12-03
status: draft
source_count: 8
---

# Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá

> 📈 Xu hướng · 8 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Giải mã song song là điểm mạnh và điểm yếu: chốt nhiều token mỗi bước làm mất phụ thuộc giữa chúng (đo bằng tương quan toàn phần) [[2026-11-27_radar_How_Much_Dependency_Can_a_Marg|nguồn]]; cạm bẫy của giải mã 'sẵn phụ thuộc' [[2026-11-27_radar_Pitfalls_of_Dependency-Ready_D|nguồn]]; hé lộ token hỗ trợ để cân bằng tốc độ và chất lượng [[2026-11-21_radar_Supportive_Token_Revealing_for|nguồn]].
- Kỹ thuật mang từ mô hình tự hồi quy sang phải làm lại: chưng cất forward-KL có hai thất bại phản trực giác [[2026-11-27_radar_Rethinking_Knowledge_Distillat|nguồn]]; lượng tử hoá cần nhận biết 'cam kết' token [[2026-12-01_radar_CommitQuant_Commitment-Aware_Q|nguồn]].
- Đa phương thức: dẫn giải mã bằng bằng chứng thị giác [[2026-11-27_radar_Look_Before_You_Commit_Visual-|nguồn]].
- Hạ tầng: chuyển mô hình lai tích chập–attention sang khuếch tán (DiCALM) [[2026-11-27_radar_DiCALM_Converting_Autoregressi|nguồn]]; Open CDLM chuẩn hoá đánh giá mô hình khuếch tán liên tục [[2026-11-24_radar_Open_CDLM_A_Benchmark_and_Libr|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá (chi tiết)|Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá — chi tiết]]

## Nguồn (8)
- [[2026-12-01_radar_CommitQuant_Commitment-Aware_Q|CommitQuant: Commitment-Aware Quantization for Multimodal Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.35760) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Rethinking_Knowledge_Distillat|Rethinking Knowledge Distillation for Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.33670) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Pitfalls_of_Dependency-Ready_D|Pitfalls of Dependency-Ready Decoding for Masked Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.33823) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Look_Before_You_Commit_Visual-|Look Before You Commit: Visual-Evidence-Guided Decoding for Multimodal Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.31677) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_How_Much_Dependency_Can_a_Marg|How Much Dependency Can a Marginal Rule See? Total Correlation in Diffusion LM Parallel Decoding]] · [link](https://arxiv.org/abs/2611.31990) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_DiCALM_Converting_Autoregressi|DiCALM: Converting Autoregressive Convolution-Attention Language Models into Discrete Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.33919) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Open_CDLM_A_Benchmark_and_Libr|Open CDLM: A Benchmark and Library for Continuous Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.27536) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Supportive_Token_Revealing_for|Supportive Token Revealing for Fast Diffusion Language Model Decoding]] · [link](https://arxiv.org/abs/2606.04236) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
