---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-26
status: draft
source_count: 31
---

# Robot Manipulation & World Models — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Robot Manipulation & World Models]] · 31 nguồn · 🗓 2026-12-26

## Tổng hợp đầy đủ

Dưới đây là bản tổng hợp tin công nghệ đã được tích hợp đầy đủ:

# TỔNG HỢP CÁC NGHIÊN CỨU MỚI TRONG ROBOTICS

*   **Khắc phục hạn chế của mô hình thế giới và VLA:**
    *   Các nghiên cứu tập trung vào việc giải quyết hạn chế của các mô hình thế giới hiện tại vốn thường chỉ dựa trên hình ảnh (appearance-centric).
    *   Các nghiên cứu tập trung vào việc khắc phục hạn chế của các mô hình VLA (Vision-Language-Action) truyền thống vốn thường thất bại ở các tác vụ đòi hỏi độ chính xác cao hoặc các tình huống chưa từng gặp.
    *   Các mô hình như W-WAM đang dần thay thế VLA nhờ khả năng dự đoán tương lai tốt hơn trong quá trình huấn luyện.
    *   Các nghiên cứu tập trung vào việc cải thiện khả năng tổng quát hóa và độ chính xác của robot trong môi trường thực tế.

*   **Tối ưu hóa hình học và không gian 3D:**
    *   Các giải pháp mới như GoWAM, Gae-WAM và GAF-WAM đưa các ràng buộc hình học (geometric constraints) vào quá trình dự báo để robot hiểu rõ hơn về không gian 3D.
    *   Các mô hình như GC-WAM tập trung vào việc học hình học 3D thay vì chỉ dự đoán video RGB để cải thiện tính nhất quán.
    *   SplatWorlds giải quyết vấn đề thiếu dữ liệu huấn luyện bằng cách tái cấu trúc môi trường 3D hiệu quả.

*   **Phản hồi xúc giác và tương tác vật lý:**
    *   GrimoDex nổi bật trong việc xử lý các tác vụ thao tác khéo léo (nhiều ngón tay) bằng cách kết hợp phản hồi xúc giác và các kỹ năng có thể tái sử dụng.
    *   Giải pháp Tactile Flow Reversal Steering (TacFRS) bổ sung phản hồi xúc giác tần số cao để sửa lỗi hành động theo thời gian thực.
    *   Các công trình như Memento và ForceWorld nhấn mạnh tầm quan trọng của việc tách biệt đối tượng khỏi bối cảnh (moment) và tích hợp phản hồi lực để mô phỏng chính xác hơn các tương tác vật lý.

*   **Lập kế hoạch và thích nghi:**
    *   Các phương pháp lập kế hoạch như PALM và SRS cho phép robot thích nghi tốt hơn với các tác vụ mới thông qua việc tối ưu hóa quỹ đạo hoặc tinh chỉnh chính sách (policy) trực tuyến.
    *   STARS* và MiniSkydive nhấn mạnh vào khả năng tự cải tiến và phản hồi thời gian thực, cho phép robot xử lý các tác vụ phức tạp như tháo dỡ linh kiện hoặc điều khiển máy tính mà không cần mô phỏng tốn kém.

## Nguồn (31)
- [[2026-12-26_radar_SplatWorlds_Scaling_Visual_Env|SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation]] · [link](https://arxiv.org/abs/2612.40948) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_STARS_Staged_Agentic_Robotic_D|STARS*: Staged Agentic Robotic Disassembly System with a Self-Improving Frontier Model]] · [link](https://arxiv.org/abs/2612.40330) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_ChangeJEPA_Learning_and_Planni|ChangeJEPA: Learning and Planning in the Space of Changes]] · [link](https://arxiv.org/abs/2612.32781) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_InfiniRUA_Asynchronous_Context|InfiniRUA: Asynchronous Context Compaction for Continuous Robot Use]] · [link](https://arxiv.org/abs/2612.32891) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_WAM_Beats_VLA_on_Most_Tasks_in|WAM Beats VLA on Most Tasks in a Controlled Comparison]] · [link](https://arxiv.org/abs/2612.41454) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-26_radar_Spatial_Coding_First_Exam_Eval|Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space]] · [link](https://arxiv.org/abs/2612.39846) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-25_radar_MiniSkydive_Exploring_Open-Sou|MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction]] · [link](https://arxiv.org/abs/2612.35593) · 📅 2026-12-23T00:00:00.000Z
- [[2026-12-22_radar_STAGE-WAM_Hierarchical_Generat|STAGE-WAM: Hierarchical Generative Replay for Continual Robot Learning with World Action Models]] · [link](https://arxiv.org/abs/2612.29539) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_KDDMKuramoto_Decision_Diffusio|KDDM:Kuramoto Decision Diffusion Models]] · [link](https://arxiv.org/abs/2612.29864) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_GeoFirst_Learning_World-Consis|GeoFirst: Learning World-Consistent Geometry for Robust Robot Manipulation]] · [link](https://arxiv.org/abs/2612.29886) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_EventVLA_Where_Actions_Meet_th|EventVLA: Where Actions Meet the World]] · [link](https://arxiv.org/abs/2612.29910) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Drift-WAM_Tailoring_Video_and_|Drift-WAM: Tailoring Video and Action Objectives for One-Step World-Action Models]] · [link](https://arxiv.org/abs/2612.29867) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_The_Evaluator_Within_Uncoverin|The Evaluator Within: Uncovering Emergent Self-Evaluation in Embodied Models]] · [link](https://arxiv.org/abs/2612.30320) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_UniHand2Rob_Contact-Guided_Cro|UniHand2Rob: Contact-Guided Cross-Morphology Latent Space for Unified Hand-to-Robot Dexterous Manipulation]] · [link](https://arxiv.org/abs/2612.30212) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Robot_Design-and-Use_Agent_Tow|Robot Design-and-Use Agent: Towards Autonomous Embodied Morphology-Control Co-Design for Modular Manipulators]] · [link](https://arxiv.org/abs/2612.30328) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Vision-Language_Reward_Models_|Vision-Language Reward Models Confuse Near-Misses with Successes in Robot Manipulation]] · [link](https://arxiv.org/abs/2612.30279) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_TacFRS_Plug-in_Flow_Reversal_f|TacFRS: Plug-in Flow Reversal for High-Frequency Tactile Revision of VLA Models]] · [link](https://arxiv.org/abs/2612.30045) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_SAM-FoundationX_An_Open-Source|SAM-FoundationX: An Open-Source, End-to-End Perception Pipeline for Millimetre-Accurate Zero-Shot 6-DoF Pose Estimation]] · [link](https://arxiv.org/abs/2612.29622) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_PrefNBV_Learning_Next-Best-Vie|PrefNBV: Learning Next-Best-View Policy from Vision-Language Model Preferences for Robotic Grasping]] · [link](https://arxiv.org/abs/2612.29877) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Phase-Frame-Object_Pre-Executi|Phase-Frame-Object: Pre-Execution Screening for One-Shot Imitation Learning in Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.29549) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Memento_Separating_the_Object_|Memento: Separating the Object from the Moment in Deformable Digital Twins]] · [link](https://arxiv.org/abs/2612.29875) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Learning_from_Last-Mile_Failur|Learning from Last-Mile Failures in Fine-Grained Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.30370) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_GoWAM_World_Action_Models_with|GoWAM: World Action Models with Subgoal Imagination]] · [link](https://arxiv.org/abs/2612.28160) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Gae-WAM_Aligning_Visual_and_Ac|Gae-WAM: Aligning Visual and Action Predictions through Geometric Action Effects]] · [link](https://arxiv.org/abs/2612.28177) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_GAF-WAM_Geometry-Aligned_Featu|GAF-WAM: Geometry-Aligned Features for Direct Geometric Conditioning within the Action Expert in World Action Models]] · [link](https://arxiv.org/abs/2612.28387) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Pose-JEPA_Learning_Pose-Ground|Pose-JEPA: Learning Pose-Grounded Representation for Latent World Models]] · [link](https://arxiv.org/abs/2612.27869) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Unsupervised_Discovery_of_Kine|Unsupervised Discovery of Kinematics-Regularized Action Abstractions for Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.28315) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_SuperServo_How_Can_Precise_Sys|SuperServo: How Can Precise System 0 Empower System 2 for Robotics?]] · [link](https://arxiv.org/abs/2612.28275) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Multiple_Shooting_for_Gradient|Multiple Shooting for Gradient-Based Planning with World Models]] · [link](https://arxiv.org/abs/2612.27954) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_GrimoDex_How_Far_Can_Robot-Use|GrimoDex: How Far Can Robot-Use Agents Reach in Cross-Embodiment Dexterous Manipulation?]] · [link](https://arxiv.org/abs/2612.28344) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Steer_Refine_and_Select_Adapti|Steer, Refine, and Select: Adapting Generative Policies for Robot Manipulation via Online RL]] · [link](https://arxiv.org/abs/2612.28005) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
