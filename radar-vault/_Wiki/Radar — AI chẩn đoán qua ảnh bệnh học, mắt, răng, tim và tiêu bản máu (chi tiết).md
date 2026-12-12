---
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu]] · 11 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

8 bài arXiv về AI đọc ảnh bệnh học, mắt, răng, tim và tiêu bản.

- Học nguyên mẫu tổn thương từ nhãn mức độ để chấm bệnh [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|võng mạc tiểu đường]] tổng quát hoá sang miền ảnh chưa thấy. [[2026-11-27_radar_Look_at_What_Matters_Learning_|nguồn]]
- TRACE-Mal: học sâu giải thích được để phát hiện ký sinh trùng sốt rét và phân biệt P. falciparum với P. vivax (quyết định phác đồ) trên tiêu bản máu dày — nghiên cứu khả thi thí điểm. [[2026-11-27_radar_Explainable_Deep_Learning_for_|nguồn]]
- DDxBasis: giải thích phân loại ảnh y khoa bằng chẩn đoán phân biệt chính xác (vài dấu hiệu tách chẩn đoán khỏi phương án khác) trên encoder nền đóng băng. [[2026-11-27_radar_DDxBasis_Explaining_Frozen_Fou|nguồn]]
- CariesBench: benchmark đa góc nhìn, phân cấp cho sàng lọc [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|sâu răng]] và suy luận chẩn đoán từ scan 3D trong miệng. [[2026-11-27_radar_CariesBench_A_Hierarchical_Mul|nguồn]]
- OpenTME: bộ dữ liệu mở hồ sơ vi môi trường khối u định lượng, tạo bằng AI từ ảnh nhuộm H&E của TCGA. [[2026-11-21_radar_OpenTME_An_Open_Dataset_of_AI-|nguồn]]
- MADJEPA: kiến trúc JEPA đa giai đoạn cho phát hiện bất thường ảnh y khoa chỉ học từ dữ liệu người khoẻ. [[2026-11-21_radar_MADJEPA_Enhanced_Multi-Stage_J|nguồn]]
- LoC-Path: học nén cho MLLM bệnh học — ảnh tiêu bản gigapixel sinh hàng nghìn token thị giác dư thừa. [[2026-11-21_radar_LoC-Path_Learning_to_Compress_|nguồn]]
- [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|ECG]] được hướng dẫn bởi [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|MRI]] tim cho phép phát hiện bệnh cơ tim có cơ sở sinh học — [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|MRI]] tim đắt và khó [[Radar — AI cho ngôn ngữ ký hiệu — sinh chuyển động và avatar ký hiệu|tiếp cận]], [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|ECG]] thì phổ biến. [[2026-11-21_radar_Cardiac_MRI-informed_electroca|nguồn]]

**🔄 Bổ sung 2026-12-04:**
3 bài arXiv (3/12) về AI cho tiêu bản bệnh học, [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|điện tâm đồ]] và nha khoa.

- [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|DUET]]: phát hiện 2 kiểu hỏng ngoài phân phối của mô hình [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|phân đoạn khối u]] trên tiêu bản số, dựa vào chính [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] của bộ mã hoá [[2026-12-03_radar_DUET_A_Dual_Horizon_Pipeline_f|nguồn]]
- MCSP: [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|sinh răng]] bị mất bằng mô hình khuếch tán có ràng buộc nhất quán nhiều góc nhìn và tiên nghiệm hình dạng [[2026-12-03_radar_MCSP_Incorporating_multi-view_|nguồn]]
- Mô phỏng nhiễu ở từng điện cực và dựng lại [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|điện tâm đồ]] 12 chuyển đạo bị nhiễu, có thử với nhiễu thật [[2026-12-03_radar_Electrode-level_artifact_simul|nguồn]]

## Nguồn (11)
- [[2026-12-03_radar_DUET_A_Dual_Horizon_Pipeline_f|DUET: A Dual Horizon Pipeline for Uncertainty-Aware Tumor Segmentation]] · [link](https://arxiv.org/abs/2612.02849) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_MCSP_Incorporating_multi-view_|MCSP: Incorporating multi-view coherence and shape priors in diffusion models for tooth generation]] · [link](https://arxiv.org/abs/2612.02959) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Electrode-level_artifact_simul|Electrode-level artifact simulation and corruption-aware gated reconstruction of the 12-lead ECG, with real-noise and paper-ECG external validation]] · [link](https://arxiv.org/abs/2612.02736) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Look_at_What_Matters_Learning_|Look at What Matters: Learning Lesion Prototypes from Severity Labels for Domain-Generalized Diabetic Retinopathy Grading]] · [link](https://arxiv.org/abs/2611.33671) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Explainable_Deep_Learning_for_|Explainable Deep Learning for Malaria Parasite Detection and Species Differentiation in Thick Blood Smear Images: A Pilot Feasibility Study]] · [link](https://arxiv.org/abs/2611.31855) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_DDxBasis_Explaining_Frozen_Fou|DDxBasis: Explaining Frozen Foundation Encoder-based Medical Classification by Exact Differential Diagnosis]] · [link](https://arxiv.org/abs/2611.33358) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_CariesBench_A_Hierarchical_Mul|CariesBench: A Hierarchical Multi-view Benchmark for Dental Caries Screening and Diagnostic Reasoning from 3D Intraoral Scans]] · [link](https://arxiv.org/abs/2611.33643) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_OpenTME_An_Open_Dataset_of_AI-|OpenTME: An Open Dataset of AI-powered H&E Tumor Microenvironment Profiles from TCGA]] · [link](https://arxiv.org/abs/2604.12075) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_MADJEPA_Enhanced_Multi-Stage_J|MADJEPA: Enhanced Multi-Stage Joint-Embedding Predictive Architecture for Medical Anomaly Detection]] · [link](https://arxiv.org/abs/2611.25194) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_LoC-Path_Learning_to_Compress_|LoC-Path: Learning to Compress for Pathology Multimodal Large Language Models]] · [link](https://arxiv.org/abs/2512.05391) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Cardiac_MRI-informed_electroca|Cardiac MRI-informed electrocardiography enables biologically grounded cardiomyopathy detection]] · [link](https://arxiv.org/abs/2611.23925) · 📅 Fri, 20 Nov 2026 00:00:00 -0500