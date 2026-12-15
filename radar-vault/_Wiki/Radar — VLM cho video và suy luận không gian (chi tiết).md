---
source_count: 17
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# VLM cho video và suy luận không gian — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — VLM cho video và suy luận không gian]] · 17 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

10 bài arXiv về [[Radar — Mô hình đa phương thức GPT-6.3 Astra từ OpenAI|mô hình đa phương thức]] hiểu video và không gian.

- '[[Radar — VLM cho video và suy luận không gian|Streaming]] tax': VLM [[Radar — VLM cho video và suy luận không gian|streaming]] (tương tác trực tiếp) có thay được mô hình offline gốc trên tác vụ offline không — để bớt phải duy trì hai mô hình. [[2026-11-27_radar_Streaming_Tax_Can_Streaming_VL|nguồn]]
- SpatialCraft: [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tiến hoá]] trí tuệ thủ tục từ kinh nghiệm và kỹ năng cho agent [[Radar — VLM cho video và suy luận không gian|suy luận không gian]] dùng tool ([[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|tái dựng 3D]], phân đoạn, tính hình học). [[2026-11-27_radar_SpatialCraft_Evolving_Procedur|nguồn]]
- Tìm kiếm trong video siêu dài bằng mô hình quyết định — truy xuất theo độ tương đồng mã hoá câu hỏi và video riêng rẽ nên bỏ sót bằng chứng cần suy luận. [[2026-11-27_radar_Searching_Ultra-Long_Videos_wi|nguồn]]
- Tâm–vật lý học về cảm nhận thời lượng trong mô hình đa phương thức lớn: đo giới hạn cảm nhận thời gian trôi. [[2026-11-27_radar_Psychophysics_of_Duration_Perc|nguồn]]
- AVQFormer: kiến trúc phụ đề video audio-visual đặt ngữ nghĩa lên trước (LLM 2,7B, module căn chỉnh 16 token cố định), ổn định bằng RL tự phê bình. [[2026-11-27_radar_A_Semantics-First_Approach_to_|nguồn]]
- Tưởng tượng khi nào và bao nhiêu: mở rộng tính toán lúc test có thích ứng với world model cho suy luận không gian thị giác ở góc nhìn chưa thấy. [[2026-11-21_radar_When_and_How_Much_to_Imagine_A|nguồn]]
- SpecLook: đầu cơ chỗ cần nhìn để MLLM 'suy nghĩ bằng ảnh' (xen suy luận với zoom) chạy nhanh hơn và có điểm tin cậy cho câu trả lời. [[2026-11-21_radar_SpecLook_Speculating_Where_to_|nguồn]]
- Space-X: agent [[Radar — VLM cho video và suy luận không gian|suy luận không gian]] [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự tiến hoá]], dệt các manh mối thị giác, hình học, ngôn ngữ thành chuỗi bằng chứng nhất quán. [[2026-11-21_radar_Space-X_Self-Evolving_Spatial_|nguồn]]
- EgoPass-Bench: nhận diện vật có thể cản lối đi của người đeo camera trong video góc nhìn thứ nhất. [[2026-11-21_radar_EgoPass-Bench_Identifying_Obje|nguồn]]
- Căn chỉnh không gian và thời gian tách rời cho bài toán định vị đối tượng trong video theo câu hỏi ngôn ngữ. [[2026-11-21_radar_Bridging_Time_and_Space_Decoup|nguồn]]

**🔄 Bổ sung 2026-12-04:**
7 bài arXiv (3/12) về hiểu video và chuyển động của mô hình đa phương thức.

- [[Radar — VLM cho video và suy luận không gian|MEANDER]]: kiểm tra VLM có hiểu quỹ đạo chuyển động 3D qua nhiều góc nhìn hay chỉ dựa vào dấu hiệu 2D và ngoại hình, rồi đề xuất cách thu hẹp khoảng cách [[2026-12-03_radar_MEANDER_Diagnosing_and_Bridgin|nguồn]]
- Thêm nhiệm vụ dự đoán nội dung hình ảnh chưa thấy làm tín hiệu giám sát bổ sung cho video LLM, vốn chỉ được dạy bằng ngôn ngữ [[2026-12-03_radar_Prediction_Can_Benefit_Underst|nguồn]]
- QUOTE: [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &|nén token]] video theo truy vấn bằng vận chuyển tối ưu không cân bằng, không cần tham số, cho bài toán [[Radar — VLM cho video và suy luận không gian|định vị thời điểm]] trong video [[2026-12-03_radar_QUOTE_Query-Anchored_Unbalance|nguồn]]
- Bộ nhớ cân bằng cho MLLM xem video phát trực tiếp siêu dài, tránh lệch về khung hình gần đây làm mờ nội dung cũ [[2026-12-03_radar_Remembering_What_Matters_Balan|nguồn]]
- MLLM khó phân biệt hai video cùng nội dung khác cấu trúc thời gian; thông tin thời gian từ bộ mã hoá thị giác mất dần qua các lớp giải mã và được khôi phục không cần nhãn [[2026-12-03_radar_Seen_Forgotten_Regained_Label-|nguồn]]
- Dự đoán hành động sắp tới trong video bằng khuếch tán ý định, xử lý cả quan sát thiếu lẫn việc một quan sát ứng với nhiều ý định [[2026-12-03_radar_Intent_Makes_the_Difference_In|nguồn]]
- HAViST: chưng cất thông tin không gian–thời gian từ MLLM sang mô hình nghe–nhìn nhẹ để chạy thời gian thực trên thiết bị yếu [[2026-12-03_radar_HAViST_Heterogeneous_Audio-Vis|nguồn]]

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