---
aliases:
- video dài
- suy luận không gian
- MLLM
- streaming
- video góc nhìn thứ nhất
- MEANDER
- video LLM
- video streaming
- định vị thời điểm
source_count: 17
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-04
---

# VLM cho video và suy luận không gian

> 🔬 Nghiên cứu · 17 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Suy luận không gian: agent dùng tool [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự tiến hoá]] kỹ năng (SpatialCraft) [[2026-11-27_radar_SpatialCraft_Evolving_Procedur|nguồn]]; dệt manh mối thị giác, hình học, ngôn ngữ thành chuỗi bằng chứng (Space-X) [[2026-11-21_radar_Space-X_Self-Evolving_Spatial_|nguồn]]; tưởng tượng góc nhìn chưa thấy bằng world model [[2026-11-21_radar_When_and_How_Much_to_Imagine_A|nguồn]].
- Video dài và streaming: tìm bằng chứng trong video siêu dài [[2026-11-27_radar_Searching_Ultra-Long_Videos_wi|nguồn]]; VLM streaming có thay được mô hình offline không ('streaming tax') [[2026-11-27_radar_Streaming_Tax_Can_Streaming_VL|nguồn]]; cảm nhận thời lượng của mô hình đa phương thức [[2026-11-27_radar_Psychophysics_of_Duration_Perc|nguồn]].
- Nhìn có chọn lọc: đầu cơ chỗ cần nhìn để 'suy nghĩ bằng ảnh' nhanh hơn (SpecLook) [[2026-11-21_radar_SpecLook_Speculating_Where_to_|nguồn]]; định vị đối tượng trong video theo câu hỏi [[2026-11-21_radar_Bridging_Time_and_Space_Decoup|nguồn]].
- Ứng dụng: vật cản lối đi trong [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video|video góc nhìn thứ nhất]] (EgoPass-Bench) [[2026-11-21_radar_EgoPass-Bench_Identifying_Obje|nguồn]]; phụ đề video audio-visual (AVQFormer) [[2026-11-27_radar_A_Semantics-First_Approach_to_|nguồn]].
- VLM còn yếu về thời gian và chuyển động: khó phân biệt hai video khác cấu trúc thời gian [[2026-12-03_radar_Seen_Forgotten_Regained_Label-|nguồn]]; kiểm tra hiểu quỹ đạo 3D qua nhiều góc nhìn (MEANDER) [[2026-12-03_radar_MEANDER_Diagnosing_and_Bridgin|nguồn]].
- Cách cải thiện: thêm nhiệm vụ dự đoán hình ảnh làm giám sát [[2026-12-03_radar_Prediction_Can_Benefit_Underst|nguồn]]; bộ nhớ cân bằng cho video streaming dài [[2026-12-03_radar_Remembering_What_Matters_Balan|nguồn]]; [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &|nén token]] theo truy vấn khi định vị thời điểm (QUOTE) [[2026-12-03_radar_QUOTE_Query-Anchored_Unbalance|nguồn]].
- Dự đoán hành động sắp tới bằng khuếch tán ý định [[2026-12-03_radar_Intent_Makes_the_Difference_In|nguồn]]; chưng cất nghe–nhìn cho thiết bị yếu (HAViST) [[2026-12-03_radar_HAViST_Heterogeneous_Audio-Vis|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — VLM cho video và suy luận không gian (chi tiết)|VLM cho video và suy luận không gian — chi tiết]]

## Nguồn (17)
- [[2026-12-03_radar_MEANDER_Diagnosing_and_Bridgin|MEANDER: Diagnosing and Bridging the Motion-Geometry Gap in Vision-Language Models]] · [link](https://arxiv.org/abs/2612.02737) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Prediction_Can_Benefit_Underst|Prediction Can Benefit Understanding: Visual Prediction as Complementary Supervision for Video LLMs]] · [link](https://arxiv.org/abs/2612.02876) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_QUOTE_Query-Anchored_Unbalance|QUOTE: Query-Anchored Unbalanced Optimal Transport for Efficient Video Temporal Grounding]] · [link](https://arxiv.org/abs/2612.02686) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Remembering_What_Matters_Balan|Remembering What Matters: Balanced Memory for Ultra-Long Streaming Videos]] · [link](https://arxiv.org/abs/2612.02863) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Seen_Forgotten_Regained_Label-|Seen, Forgotten, Regained: Label-Free Temporal Structure Recovery in MLLMs]] · [link](https://arxiv.org/abs/2612.03034) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Intent_Makes_the_Difference_In|Intent Makes the Difference: Intention Diffusion for Action Anticipation]] · [link](https://arxiv.org/abs/2612.03041) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_HAViST_Heterogeneous_Audio-Vis|HAViST: Heterogeneous Audio-Visual Spatial-Temporal Distillation]] · [link](https://arxiv.org/abs/2612.02732) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Streaming_Tax_Can_Streaming_VL|Streaming Tax: Can Streaming VLMs Replace Their Offline Parents?]] · [link](https://arxiv.org/abs/2611.33474) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_SpatialCraft_Evolving_Procedur|SpatialCraft: Evolving Procedural Intelligence from Experience and Skills for Spatial Reasoning Agents]] · [link](https://arxiv.org/abs/2611.31475) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Searching_Ultra-Long_Videos_wi|Searching Ultra-Long Videos with Decision Models]] · [link](https://arxiv.org/abs/2611.33368) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Psychophysics_of_Duration_Perc|Psychophysics of Duration Perception in Multimodal Large Language Models]] · [link](https://arxiv.org/abs/2611.33176) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_A_Semantics-First_Approach_to_|A Semantics-First Approach to Multimodal Video Captioning with Frozen Encoders and Stabilized Reinforcement Learning]] · [link](https://arxiv.org/abs/2611.33409) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_When_and_How_Much_to_Imagine_A|When and How Much to Imagine: Adaptive Test-Time Scaling with World Models for Visual Spatial Reasoning]] · [link](https://arxiv.org/abs/2602.08236) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_SpecLook_Speculating_Where_to_|SpecLook: Speculating Where to Look for Fast and Reliable Agentic MLLMs]] · [link](https://arxiv.org/abs/2611.23483) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Space-X_Self-Evolving_Spatial_|Space-X: Self-Evolving Spatial Agents Weaving Clues into Evidence Chains]] · [link](https://arxiv.org/abs/2611.24004) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_EgoPass-Bench_Identifying_Obje|EgoPass-Bench: Identifying Objects That May Affect the Wearer's Passage in Egocentric Video]] · [link](https://arxiv.org/abs/2611.24995) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Bridging_Time_and_Space_Decoup|Bridging Time and Space: Decoupled Spatio-Temporal Alignment for Video Grounding]] · [link](https://arxiv.org/abs/2604.08014) · 📅 Fri, 20 Nov 2026 00:00:00 -0500