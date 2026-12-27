---
type: note
aliases:
- sinh video
- chuyển động người–vật
- nhân vật 3D
- NVFP4
- renderer thần kinh
- LogicDirector
- text-to-video
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Sinh video, chuyển động và nội dung 3D

> 🔬 Nghiên cứu · 11 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Video có điều khiển: mô hình sinh video thành renderer lập trình được (NeurCo) [[2026-11-28_radar_Neural_Rendering_Compiler_Gene|nguồn]]; chuyển chuyển động nhiều vật thể (MotionGrounder) [[2026-11-21_radar_MotionGrounder_Grounded_Multi-|nguồn]]; sinh video từ thơ có hiểu ẩn dụ (PoVi) [[2026-11-28_radar_PoVi_Agentic_Poetry-to-Video_G|nguồn]].
- Tốc độ và nén: [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention|sparse attention]] lượng tử [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention|NVFP4]] cho sinh video (JetDiffusion) [[2026-11-27_radar_JetDiffusion_Pushing_the_Speed|nguồn]]; nén video sinh tạo có LLM dẫn đường [[2026-11-27_radar_LLMVC_Large_Language_Model-Gui|nguồn]].
- 3D và chuyển động: tạo dáng nhân vật 3D feed-forward [[2026-11-21_radar_Make-It-Poseable_Feed-forward_|nguồn]]; thao tác vật thể 3D từ một ảnh [[2026-11-21_radar_OMINI_Towards_Consistent_3D_Ob|nguồn]]; chuyển động người–vật phối hợp [[2026-11-21_radar_CoRelate_Coordinated_Human-Obj|nguồn]]; agent sinh tương tác người–cảnh dài hạn [[2026-11-21_radar_Inhabitant_An_Agent_Framework_|nguồn]].
- PenGPT sinh chữ viết tay theo nét của người lạ chỉ từ 1–3 từ mẫu [[2026-11-25_radar_PenGPT_A_Generative_Transforme|nguồn]].
- LogicDirector buộc mô hình text-to-video tuân theo quan hệ thời gian cơ bản giữa các sự kiện [[2026-12-03_radar_LogicDirector_Enforcing_Tempor|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sinh video, chuyển động và nội dung 3D (chi tiết)|Sinh video, chuyển động và nội dung 3D — chi tiết]]

## Nguồn (11)
- [[2026-12-03_radar_LogicDirector_Enforcing_Tempor|LogicDirector: Enforcing Temporal Composition in Text-to-Video Generation]] · [link](https://arxiv.org/abs/2612.02684) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_PoVi_Agentic_Poetry-to-Video_G|PoVi: Agentic Poetry-to-Video Generation with Knowledge Grounding and Figurative Understanding]] · [link](https://arxiv.org/abs/2611.34690) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Neural_Rendering_Compiler_Gene|Neural Rendering Compiler: Generative Video Models as Programmable Renderers]] · [link](https://arxiv.org/abs/2611.34680) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_LLMVC_Large_Language_Model-Gui|LLMVC: Large Language Model-Guided Generative Video Compression]] · [link](https://arxiv.org/abs/2611.33580) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_JetDiffusion_Pushing_the_Speed|JetDiffusion: Pushing the Speed Limits of Video Generation with NVFP4 Sparse Attention]] · [link](https://arxiv.org/abs/2611.33268) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_OMINI_Towards_Consistent_3D_Ob|OMINI: Towards Consistent 3D Object Manipulation via Generative Texturing and Adaptive Lighting]] · [link](https://arxiv.org/abs/2501.12935) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_MotionGrounder_Grounded_Multi-|MotionGrounder: Grounded Multi-Object Motion Transfer via Diffusion Transformer]] · [link](https://arxiv.org/abs/2604.00853) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Make-It-Poseable_Feed-forward_|Make-It-Poseable: Feed-forward Latent Posing Model for 3D Characters]] · [link](https://arxiv.org/abs/2512.16767) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Inhabitant_An_Agent_Framework_|Inhabitant: An Agent Framework for Long-Horizon Human-Scene Interaction with Spatial Control and Quantitative Feedback]] · [link](https://arxiv.org/abs/2611.25005) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_CoRelate_Coordinated_Human-Obj|CoRelate: Coordinated Human-Object Motion Synthesis through Interaction Relations]] · [link](https://arxiv.org/abs/2611.25166) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-25_radar_PenGPT_A_Generative_Transforme|PenGPT: A Generative Transformer for Handwriting and Sketches]] · [link](https://greydanus.github.io/2026/11/12/pengpt/) · 📅 Wed, 25 Nov 2026 00:54:49 +0000

## Liên quan
- [[Radar — NeuRender- Render video chân thực từ tín hiệu Game Engine]]
- [[Radar — Tối ưu hóa suy luận và kiến trúc mô hình]]
- [[Radar — Thị giác Máy tính, Xử lý Video và Tái tạo Hình ảnh]]