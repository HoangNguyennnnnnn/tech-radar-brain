---
source_count: 26
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-07'
---

# Công nghệ Tái tạo 3D/4D, Đồ họa Máy tính và Thị giác Máy tính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính]] · 26 nguồn · 🗓 2026-07-06

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tổng hợp tin công nghệ, đã tích hợp toàn bộ thông tin cũ và mới theo yêu cầu của bạn:

*   **Giải thưởng của Anna's Archive:** Thư viện số Anna's Archive công bố giải thưởng trị giá 200.000 USD cho bất kỳ ai tìm ra phương pháp khả thi để quét và tải xuống toàn bộ cơ sở dữ liệu sách của Google Books (hiện chỉ hiển thị các đoạn trích nhỏ xung quanh kết quả tìm kiếm) hoặc các bộ sưu tập sách có quy mô tương đương của các công ty AI, đặc biệt là các bộ sưu tập lưu trữ sách hiếm. Giải thưởng cũng kêu gọi các nhân viên Google có quyền truy cập dữ liệu thực hiện hành vi rò rỉ này vì mục đích lưu trữ.
*   **Lỗ hổng đánh giá 3DGS:** Nghiên cứu chỉ ra rằng quy trình đánh giá 3D [[Radar — Nghiên cứu AI- Thị giác máy tính, Gaussian Splatting và định vị không gian|Gaussian Splatting]] (3DGS) kiểu MipNeRF360 tiêu chuẩn (giữ lại mỗi khung hình thứ N để kiểm tra) thực chất chỉ đo lường khả năng nội suy gần quỹ đạo (near-trajectory interpolation) do các khung hình kiểm tra luôn có các khung hình huấn luyện lân cận ở cả hai phía. Khi thiết lập quy trình đánh giá công bằng (matched-count protocol) để cô lập hiệu ứng này giữa nội suy và ngoại suy không gian (extrapolation), nghiên cứu phát hiện khoảng cách sai lệch lớn từ 3-12dB trên cả ba họ biểu diễn (bao gồm cả NeRF thể tích phi Gaussian), cho thấy các đánh giá tiêu chuẩn không phản ánh khả năng tổng quát hóa không gian. Khi chuyển sang thử nghiệm ngoại suy trên một phân vùng không gian liền kề, hiệu năng giảm mạnh từ 3 đến 12dB.
*   **Mặt nạ cấu trúc X-LogSMask:** Giới thiệu X-LogSMask, một mặt nạ cấu trúc logarit đa đầu có thể giải thích được dành cho Graph Transformer. X-LogSMask nhúng trực tiếp cấu trúc liên kết đồ thị được chuẩn hóa đối xứng vào logits chú ý dưới dạng tín hiệu cổng nhận biết cấu trúc liên kết, giúp triệt tiêu các tương tác nút không được hỗ trợ trong khi vẫn giữ nguyên sự chú ý phụ thuộc vào đặc trưng. Thử nghiệm trên 20 bộ chuẩn đạt hiệu năng vượt trội trên 13 tập dữ liệu.
*   **Học biểu diễn bất đối xứng:** Đề xuất đầu phân kỳ lồi thần kinh nhận biết vai trò (role-aware neural convex divergence head) cho học biểu diễn bất đối xứng trong các bài toán quan hệ có hướng (như kéo theo từ vựng, kéo theo câu, phân cấp bản thể luận). Đầu phân kỳ này áp dụng các phép chiếu vai trò nguồn và đích trước khi đánh giá phân kỳ Bregman thần kinh lồi đầu vào, giúp cải thiện độ chính xác định hướng trên các bộ chuẩn ngữ nghĩa và bản thể luận.
*   **Nhận diện lại người qua video (Video Re-ID):** Đề xuất mô hình chuyên gia nhận biết đầu vào có thể mở rộng (input-aware extendable expert module) nhằm nâng cao khả năng khai thác thông tin chi tiết trong bài toán nhận diện lại người qua video. Mô hình tích hợp cơ chế lựa chọn chuyên gia nhận biết đầu vào và cơ chế lựa chọn không gian-thời gian để kích hoạt động các chuyên gia trên các tập con mẫu tương tự nhau, giúp nhận diện các khác biệt tinh tế về ngoại hình. Phương pháp này cho phép huấn luyện các mô-đun chuyên gia trên các tập con chứa các mẫu tương đồng ngoại hình để tăng độ nhạy bén với các chi tiết nhỏ và cho phép mở rộng thêm chuyên gia mới khi cần thiết.
*   **Điều khiển [[Radar — Robot điều khiển và Điều hướng tự hành|Quadrotor]] nhận biết gió:** Nghiên cứu xây dựng quy trình học máy hai giai đoạn giúp ước lượng gió cục bộ từ động học trên bo mạch, từ đó tối ưu hóa bộ điều khiển bay bằng [[Học tăng cường]] (RL) cho quadrotor nhỏ trong điều kiện gió bão giả lập.
    *   *Giai đoạn một:* Ước lượng vectơ gió ngang cục bộ từ động học và động lực học trên bo mạch bằng mạng hồi quy có cổng tăng cường chú ý (đạt sai số RMSE 0,40 m/s và sai số hướng 3,2 độ).
    *   *Giai đoạn hai:* Sử dụng bộ điều khiển tối ưu hóa chính sách cận kề (PPO) nhận đầu ra từ bộ ước lượng gió để giảm 48% sai số bám quỹ đạo ngang so với bộ điều khiển PD thông thường trong điều kiện gió từ 4 m/s đến 12 m/s.
*   **Tưởng niệm David Potter:** David Potter, người sáng lập công ty máy tính bỏ túi Psion mang tính biểu tượng của Anh, đã qua đời vào ngày 28/6/2026 ở tuổi 82. Psion là công ty tiên phong cung cấp phần mềm cho các máy tính đời đầu của Sinclair Research (ZX80, ZX81, ZX Spectrum) và bộ ứng dụng văn phòng XChange cho Sinclair QL (sau này là PC-Four trên DOS).
*   **Tranh cãi cấm dùng ChatGPT:** Bài viết quan điểm cá nhân trên Substack bày tỏ sự bức xúc và coi là hành vi phân biệt đối xử khi tác giả không được phép sử dụng gợi ý (prompting) ChatGPT trong buổi thuyết trình bảng (chalk talk) của mình.
*   **Bảng [[Radar — Bổ sung thuật ngữ AI vào ngôn ngữ ký hiệu Anh (BSL)|thuật ngữ AI]]:** [[Radar — Sự kiện Công nghệ TechCrunch Disrupt 2026|TechCrunch]] cập nhật bảng [[Radar — Bổ sung thuật ngữ AI vào ngôn ngữ ký hiệu Anh (BSL)|thuật ngữ AI]] thường gặp trong năm bao gồm các định nghĩa dễ hiểu về AGI (Trí tuệ nhân tạo tổng quát), [[Radar — AI Agent tự trị tấn công hạ tầng của Hugging Face|AI Agent]] (tác tử AI thực hiện chuỗi tác vụ thay thế con người), RAG, RLHF, v.v.
*   **Phát hiện vật thể ngụy trang với CamoNAS:** CamoNAS tự động tìm kiếm cả các hoạt động ở cấp độ tế bào và các đường dẫn giảm mẫu (downsampling) ở cấp độ mạng. Khung này sử dụng kiến trúc hai luồng tần số-RGB, kết hợp phép biến đổi wavelet có thể học được với luồng không gian RGB, đạt hiệu năng vượt trội trên bốn tập dữ liệu chuẩn (CAMO, COD10K, NC4K, CHAMELEON).
*   **Đánh giá tạo ảnh đa đối tượng (MIBE):** Việc tạo ảnh cá nhân hóa chứa nhiều đối tượng thường gặp lỗi bỏ sót thực thể hoặc gán sai tương tác. MIBE giải quyết vấn đề này bằng cách cung cấp một tập dữ liệu chuẩn hóa (MIB) gồm 60.000 cặp ảnh được gán nhãn bởi VLM (Silver Set) và 4.000 cặp ảnh đánh giá mù bởi con người (Gold Set). Đi kèm là công cụ đánh giá MIE siêu nhẹ, đạt độ tương quan cao với sở thích của con người.

## Nguồn (26)
- [[2026-07-04_radar_Spatial-Temporal_Expert_Learni|Spatial-Temporal Expert Learning for Video-based Person Re-identification]] · [link](https://arxiv.org/abs/2607.01353) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Mind_the_Gap_Standard_3DGS_Eva|Mind the Gap: Standard 3DGS Evaluation Primarily Measures Near-Trajectory Interpolation]] · [link](https://arxiv.org/abs/2607.01556) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_MIBE_Multi-subject_Interaction|MIBE: Multi-subject Interaction Benchmark and Evaluator for Personalized Image Generation]] · [link](https://arxiv.org/abs/2607.01383) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_CamoNAS_Neural_Architecture_Se|CamoNAS: Neural Architecture Search for Enhanced Camouflaged Object Detection]] · [link](https://arxiv.org/abs/2607.01870) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-05_radar_Google_Books_or_similar_all_bo|Google Books (or similar) all book scans – $200k bounty (2025)]] · [link](https://software.annas-archive.gl/AnnaArchivist/annas-archive/-/work_items/234) · 📅 Sat, 04 Jul 2026 16:51:26 +0000
- [[2026-07-04_radar_The_only_AI_glossary_youll_nee|The only AI glossary you’ll need this year]] · [link](https://techcrunch.com/2026/07/03/artificial-intelligence-definition-glossary-hallucinations-guide-to-common-ai-terms/) · 📅 Fri, 03 Jul 2026 21:20:00 +0000
- [[2026-07-04_radar_I_Wasnt_Allowed_Prompting_Chat|I Wasn't Allowed Prompting ChatGPT During My Chalk Talk: This Is Discrimination (2025)]] · [link](https://inpreparation.substack.com/p/opinion-i-was-not-allowed-to-type) · 📅 Fri, 03 Jul 2026 17:46:10 +0000
- [[2026-07-05_radar_David_Potter_the_man_who_put_P|David Potter, the man who put Psion in the palm of your hand, logs off at 82]] · [link](https://www.theregister.com/personal-tech/2026/07/03/david-potter-the-man-who-put-psion-in-the-palm-of-your-hand-logs-off-at-82/5266624) · 📅 Fri, 03 Jul 2026 19:24:00 +0200
- [[2026-07-04_radar_Wind-Aware_Reinforcement_Learn|Wind-Aware Reinforcement Learning Control of a Small Quadrotor Using Learned Onboard Wind Estimation in Simulated Atmospheric Turbulence]] · [link](https://arxiv.org/abs/2607.01528) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_X-LogSMask_Expand_Transformer_|X-LogSMask: Expand Transformer for Graph-Structured Data]] · [link](https://arxiv.org/abs/2607.01553) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Role-Aware_Neural_Convex_Diver|Role-Aware Neural Convex Divergence Heads for Asymmetric Representation Learning]] · [link](https://arxiv.org/abs/2607.01762) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_The_Turning_Point_of_3D_Plant_|The Turning Point of 3D Plant Phenotyping: 3D Foundation Models Enable Minute-to-Second Cross-Crop Reconstruction and Beyond]] · [link](https://arxiv.org/abs/2607.01753) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_AnchorSplat_Fast_and_Structure|AnchorSplat: Fast and Structure Consistent Detail Synthesis for Gaussian Splatting]] · [link](https://arxiv.org/abs/2607.01290) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_CPG-PAD_Concept-Informed_Promp|CPG-PAD: Concept-Informed Prompts Guided Presentation Attack Detection]] · [link](https://arxiv.org/abs/2607.01303) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Beyond_Heatmaps_Unsupervised_C|Beyond Heatmaps: Unsupervised Concept-Graph Reasoning for Interpretable Visual Explanation]] · [link](https://arxiv.org/abs/2607.01416) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Hidden-Shot_Towards_One-Shot_T|Hidden-Shot: Towards One-Shot Task Generalization for Low-Level Vision Generalist Models]] · [link](https://arxiv.org/abs/2607.01535) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_LASER_A_Corrective_Lens_for_LV|LASER: A Corrective Lens for LVLMs via Visual Attention Preservation and Sink Suppression]] · [link](https://arxiv.org/abs/2607.01707) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Geometric_Foundation_Model_Dis|Geometric Foundation Model Distillation for Efficient Lunar 3D Reconstruction]] · [link](https://arxiv.org/abs/2607.01851) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_SciFlow_Semantic_Cross_Interfe|SciFlow: Semantic Cross Interference for Self-Supervised Optical Flow Domain Generalization]] · [link](https://arxiv.org/abs/2606.29004) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_HorizonRelight_Relighting_Long|HorizonRelight: Relighting Long-horizon Videos Consistently via Diffusion Transformers]] · [link](https://arxiv.org/abs/2606.29095) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Ground4D_Consistency-Aware_4D_|Ground4D: Consistency-Aware 4D Reconstruction from Monocular Video]] · [link](https://arxiv.org/abs/2606.28828) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_RefGlass-GS_A_UAV-Enabled_Fusi|RefGlass-GS: A UAV-Enabled Fusion Framework for Photorealistic, Semantic and Interactive Digitization of Reflective Glass Facades via Gaussian Splatting]] · [link](https://arxiv.org/abs/2606.28826) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Adaptive_Spectrum-Aware_Featur|Adaptive Spectrum-Aware Feature Disentangled Network for Small Object Detection]] · [link](https://arxiv.org/abs/2606.29029) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Patch-PODiff-ViT_Structured_La|Patch-PODiff-ViT: Structured Latent Diffusion with Patchwise POD for Super-Resolution and Uncertainty Quantification]] · [link](https://arxiv.org/abs/2606.31290) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_DLGStream_Dynamic_Language-emb|DLGStream: Dynamic Language-embedded Guassian Splatting for Open-vocabulary Enabled Free-viewpoint Video Streaming]] · [link](https://arxiv.org/abs/2606.28840) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Thinking_Before_Retrieving_Rob|Thinking Before Retrieving: Robust Zero-Shot Composed Image Retrieval via Strategic Planning and Self-Criticism]] · [link](https://arxiv.org/abs/2606.31222) · 📅 Wed, 01 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Tin tức Công nghệ và Tài chính nổi bật khác]]