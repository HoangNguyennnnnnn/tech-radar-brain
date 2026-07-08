---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-07-08
status: draft
source_count: 16
---

# Ứng dụng AI trong Y tế và Chăm sóc Sức khỏe — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Y tế và Chăm sóc Sức khỏe]] · 16 nguồn · 🗓 2026-07-08

## Tổng hợp đầy đủ

# BẢN CẬP NHẬT

Ứng dụng AI trong y khoa đang chuyển dịch mạnh mẽ hướng tới sự chính xác, khả năng giải thích, tính thích ứng cục bộ, tiếp cận đa phương thức và tăng cường độ tin cậy cho các quyết định lâm sàng:

*   **Phân tích và chẩn đoán hình ảnh y tế:**
    *   Mô hình **BTI-Net** giải quyết hạn chế của các kiến trúc chia sẻ bộ mã hóa (encoder-sharing) truyền thống trong việc phân tích ảnh y tế (như siêu âm, nội soi da, MRI não). Bằng cách thiết lập các mô-đun tương tác tác vụ (TIM) ở mọi cấp độ của bộ giải mã, BTI-Net cho phép truyền dẫn thông tin ranh giới không gian sang nhánh phân loại và truyền dẫn thông tin ngữ nghĩa toàn cục ngược lại nhánh phân vùng. Hệ thống tích hợp cơ chế chú ý proxy độ bất định (UPA) để tự động điều chỉnh mức độ tương tác tùy theo độ phức tạp của từng ảnh đầu vào, giúp tăng +2,36 điểm IoU phân vùng và +2,26 điểm chính xác phân loại.
    *   Mô hình **DA-SAM3** (Dual-Adaptive SAM3) giải quyết bài toán phân vùng ảnh y tế bằng cách sử dụng một bộ định tuyến chuyên gia động (Dynamic Expert Router) kết hợp với thiết kế chuyên gia phân rã tham số (DPE), giúp giảm tải hơn 80% chi phí bộ nhớ của kiến trúc MoE (Mixture of Experts) thông thường mà vẫn giữ nguyên độ chính xác.
    *   Nghiên cứu **GRCD** (Grounded Region Change Detection) hỗ trợ các bác sĩ X-quang so sánh các cặp ảnh chụp ngực trước và sau của bệnh nhân để theo dõi tiến trình bệnh lý bằng cách mã hóa sự thay đổi theo từng vùng giải phẫu cụ thể.
    *   Nghiên cứu ở **bài 52** đề xuất một khung kỹ thuật chất lượng giúp phân loại rủi ro đăng ký ảnh CT-MRI thành ba mức Xanh/Vàng/Đỏ để đảm bảo an toàn trong xạ trị và phẫu thuật.

*   **Kiểm chứng mô hình và xử lý dữ liệu lâm sàng:**
    *   **Kiểm chứng mô hình không nhãn:** Một nghiên cứu mới giải quyết thách thức thiếu nhãn thực tế trong ảnh chụp CT phổi bằng cách sử dụng các bản sao kỹ thuật số tổng hợp (synthetic digital twins). Nghiên cứu phát hiện ra rằng năng lực mô hình dựa trên các đặc điểm của nốt phổi ghép (donor-driven) sẽ bảo toàn khi chuyển từ môi trường tổng hợp sang thực tế, trong khi năng lực dựa trên giải phẫu xung quanh (host-driven) thì không. Phát hiện này cho phép dự đoán khả năng chuyển đổi mô hình (transferability) hoàn toàn không cần nhãn thực tế.
    *   **Khung CISM trong môi trường ICU:** Chứng minh rằng sự thiếu hụt dữ liệu đo lường (missingness) không đơn thuần là lỗi kỹ thuật mà là một tín hiệu lâm sàng quan trọng phản ánh quyết định của bác sĩ. Việc tích hợp luồng dữ liệu thiếu này vào spectrogram giúp đạt chỉ số AUROC dự đoán tử vong nội viện cao nhất (0.7225) trên cơ sở dữ liệu MIMIC-IV.

*   **Hỗ trợ quyết định lâm sàng và sàng lọc tại vùng nghèo tài nguyên:**
    *   Khung prompt **MANANA** được phát triển để hỗ trợ các bác sĩ lâm sàng tuyến đầu tại Uganda quản lý và điều trị bệnh động kinh ở trẻ em. MANANA chuyển đổi các lỗi kê đơn ghi nhận được thành các ký ức prompt có thể kiểm toán, giúp hệ thống thích ứng với thói quen kê đơn của địa phương từ các ghi chú bệnh án phi cấu trúc. Khi kết hợp với cơ chế trung bình hóa prompt Bayes, hệ thống không chỉ cải thiện độ chính xác kê đơn thêm 4-8% mà còn tự động đưa ra tín hiệu chuyển tuyến (deferral signal) cho các trường hợp có độ bất định cao để bác sĩ chuyên khoa thần kinh xử lý.
    *   Hệ thống **ShishuRaksha AI** tại Bangladesh (nơi chỉ có 6 bác sĩ tâm thần nhi khoa trên toàn quốc) hỗ trợ sàng lọc sớm chấn thương tâm lý ở trẻ em bị lạm dụng. Hệ thống kết hợp bốn nguồn dữ liệu: bảng câu hỏi chuẩn hóa, văn bản tự sự bằng tiếng Bengal, đặc trưng tranh vẽ House-Tree-Person (HTP) và biểu cảm khuôn mặt. Do các rào cản đạo đức trong việc thu thập dữ liệu thực tế, mô hình được đánh giá trên bộ dữ liệu tổng hợp mô phỏng nhiễu gồm 500 ca, đạt chỉ số AUC là 0.874, vượt trội so với mức 0.756 của phương pháp chỉ dùng bảng hỏi truyền thống.

*   **Dự đoán và theo dõi bệnh lý chuyên sâu:**
    *   Các mô hình học máy giải thích được (**SVR, Elastic Net, Random Forest, XGBoost**) đã được huấn luyện thành công trên dữ liệu của 28 người tham gia để dự đoán mức độ nghiêm trọng của bệnh Parkinson (thang MDS-UPDRS Part III) từ các đặc trưng hình ảnh QSM MRI và fMRI, đạt tỷ lệ dự đoán chính xác trong phạm vi sai số +/-5 điểm lên tới 75%.

## Nguồn (16)
- [[2026-07-08_radar_GRCD_Grounded_Region_Change_De|GRCD: Grounded Region Change Detection for Multi-Finding Chest X-Ray Pairs]] · [link](https://arxiv.org/abs/2607.02719) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-08_radar_Explainable_AI_for_Screening_A|Explainable AI for Screening Abuse-Related Trauma in Bangladeshi Children: A Training-Free Multimodal Framework Evaluated on Noise-Aware Synthetic Data]] · [link](https://arxiv.org/abs/2607.04010) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-08_radar_Dual-Adaptive_SAM3_Hierarchica|Dual-Adaptive SAM3: Hierarchical Routing over Low-Rank Expert Layers for Parameter-Efficient Medical Image Segmentation]] · [link](https://arxiv.org/abs/2607.02571) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-08_radar_Interpretable_machine_learning|Interpretable machine learning predicts Parkinson's disease severity using motion-corrected QSM MRI and multiband multiecho fMRI features]] · [link](https://arxiv.org/abs/2607.02553) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-08_radar_Can_Conversational_Temporal_Dy|Can Conversational Temporal Dynamics Improve Depression Detection in Dyads? A Preliminary Investigation in Multi-Modality Perspectives]] · [link](https://arxiv.org/abs/2607.03744) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-08_radar_Reliability-Aware_CT-MRI_Regis|Reliability-Aware CT-MRI Registration: A Quality Engineering Framework with Stability Analysis and Risk Classification]] · [link](https://arxiv.org/abs/2607.02585) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-08_radar_Missingness_as_Signal_Channel-|Missingness as Signal: Channel-Independent Spectrogram Learning for Clinical Time Series Prediction]] · [link](https://arxiv.org/abs/2607.02938) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_BTI-Net_Bidirectional_Decoder-|BTI-Net: Bidirectional Decoder-Level Task Interaction via Uncertainty-Aware Gating for Multi-Task Medical Image Analysis]] · [link](https://arxiv.org/abs/2606.29102) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_When_Does_Synthetic_CT_Transfe|When Does Synthetic CT Transfer? A Label-Free Donor/Host Diagnostic for Medical Vision-Language Model Routing on Real Lung CT]] · [link](https://arxiv.org/abs/2606.29232) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Teaching_LLMs_to_Recommend_and|Teaching LLMs to Recommend and Defer in Underrepresented Epilepsy Care]] · [link](https://arxiv.org/abs/2606.31036) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-06-28_radar_The_fittest_founder_in_the_roo|The fittest founder in the room got cancer. Here’s how he used AI to fight back.]] · [link](https://techcrunch.com/2026/06/27/the-fittest-founder-in-the-room-got-cancer-heres-how-he-used-ai-to-fight-back/) · 📅 Sat, 27 Jun 2026 14:00:00 +0000
- [[2026-06-28_radar_NASA_tests_AI_medic_for_astron|NASA tests AI medic for astronauts too far from Earth to call a doctor]] · [link](https://www.theregister.com/ai-and-ml/2026/06/27/nasa-tests-ai-medic-for-astronauts-too-far-from-earth-to-call-a-doctor/5262828) · 📅 Sat, 27 Jun 2026 11:20:00 +0200
- [[2026-06-28_radar_A_Pipeline_for_Generating_Long|A Pipeline for Generating Longitudinal Synthetic Clinical Notes Using Large Language Models]] · [link](https://arxiv.org/abs/2606.26879) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_TAVR-VLM_Risk-Conditioned_Caus|TAVR-VLM: Risk-Conditioned Causal Grounding for Hallucination-Resistant Report Generation]] · [link](https://arxiv.org/abs/2606.26874) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Reducing_Redundancy_in_Whole-S|Reducing Redundancy in Whole-Slide Image Patching for Scalable Indexing and Retrieval]] · [link](https://arxiv.org/abs/2606.26157) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Language-Based_Digital_Twins_f|Language-Based Digital Twins for Elderly Cognitive Assistance]] · [link](https://arxiv.org/abs/2606.27334) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
