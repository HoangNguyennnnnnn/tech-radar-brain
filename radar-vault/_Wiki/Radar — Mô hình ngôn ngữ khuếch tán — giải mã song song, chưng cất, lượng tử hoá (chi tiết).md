---
type: note
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
updated: '2026-12-27'
---

# Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá]] · 10 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

8 bài arXiv cùng tháng về mô hình ngôn ngữ khuếch tán — dòng mô hình đang được nghiên cứu dày đặc.

- CommitQuant: lượng tử hoá có nhận biết 'cam kết' cho mô hình ngôn ngữ khuếch tán đa phương thức, vì lỗi lượng tử làm đổi quyết định vị trí–token và các bước khử nhiễu sau. [[2026-12-01_radar_CommitQuant_Commitment-Aware_Q|nguồn]]
- Xét lại chưng cất tri thức cho mô hình ngôn ngữ khuếch tán: nghiên cứu hệ thống đầu tiên, chỉ ra hai thất bại phản trực giác của forward-KL. [[2026-11-27_radar_Rethinking_Knowledge_Distillat|nguồn]]
- Cạm bẫy của giải mã 'sẵn phụ thuộc' cho mô hình ngôn ngữ khuếch tán dạng mặt nạ (vốn mạnh ở Sudoku, lập lịch, Countdown nhờ tự do thứ tự gỡ mặt nạ). [[2026-11-27_radar_Pitfalls_of_Dependency-Ready_D|nguồn]]
- Giải mã có dẫn đường bằng bằng chứng thị giác cho MLLM khuếch tán — độ tin cậy không phân biệt được token đến từ ảnh hay từ tiên nghiệm ngôn ngữ. [[2026-11-27_radar_Look_Before_You_Commit_Visual-|nguồn]]
- Quy tắc biên thấy được bao nhiêu phụ thuộc? Đo tương quan toàn phần bị mất khi mô hình ngôn ngữ khuếch tán chốt nhiều token song song mỗi bước. [[2026-11-27_radar_How_Much_Dependency_Can_a_Marg|nguồn]]
- DiCALM: công thức chuyển mô hình ngôn ngữ tự hồi quy lai tích chập–attention thành mô hình khuếch tán rời rạc. [[2026-11-27_radar_DiCALM_Converting_Autoregressi|nguồn]]
- Open CDLM: benchmark và thư viện cho mô hình ngôn ngữ khuếch tán liên tục — đánh giá cả độ khớp mô hình lẫn phân phối văn bản sinh ra. [[2026-11-24_radar_Open_CDLM_A_Benchmark_and_Libr|nguồn]]
- Hé lộ token hỗ trợ để giải mã mô hình ngôn ngữ khuếch tán nhanh — cân bằng chất lượng và độ trễ khi cập nhật nhiều vị trí song song. [[2026-11-21_radar_Supportive_Token_Revealing_for|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) về mô hình ngôn ngữ khuếch tán và thứ tự sinh.

- Chưng cất kiến thức ngôn ngữ từ mô hình tự hồi quy sang mô hình ngôn ngữ khuếch tán, xử lý chỗ khác nhau giữa hai cách sinh [[2026-12-03_radar_Distilling_Language_Knowledge_|nguồn]]
- Với mô hình tự hồi quy thứ tự bất kỳ, xác suất log của một chuỗi phụ thuộc nhiều vào [[Radar — Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá|thứ tự giải mã]]; đề xuất chấm điểm lấy biên theo thứ tự [[2026-12-03_radar_Order-Marginalized_Scoring_for|nguồn]]

## Nguồn (10)
- [[2026-12-03_radar_Distilling_Language_Knowledge_|Distilling Language Knowledge Across Generative Processes]] · [link](https://arxiv.org/abs/2612.03006) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Order-Marginalized_Scoring_for|Order-Marginalized Scoring for Any-Order Autoregressive Models]] · [link](https://arxiv.org/abs/2612.02848) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_CommitQuant_Commitment-Aware_Q|CommitQuant: Commitment-Aware Quantization for Multimodal Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.35760) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Rethinking_Knowledge_Distillat|Rethinking Knowledge Distillation for Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.33670) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Pitfalls_of_Dependency-Ready_D|Pitfalls of Dependency-Ready Decoding for Masked Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.33823) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Look_Before_You_Commit_Visual-|Look Before You Commit: Visual-Evidence-Guided Decoding for Multimodal Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.31677) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_How_Much_Dependency_Can_a_Marg|How Much Dependency Can a Marginal Rule See? Total Correlation in Diffusion LM Parallel Decoding]] · [link](https://arxiv.org/abs/2611.31990) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_DiCALM_Converting_Autoregressi|DiCALM: Converting Autoregressive Convolution-Attention Language Models into Discrete Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.33919) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Open_CDLM_A_Benchmark_and_Libr|Open CDLM: A Benchmark and Library for Continuous Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.27536) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Supportive_Token_Revealing_for|Supportive Token Revealing for Fast Diffusion Language Model Decoding]] · [link](https://arxiv.org/abs/2606.04236) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình ngôn ngữ khuếch tán liên tục vượt trội hơn GPT trong nhiệm vụ thông minh]]