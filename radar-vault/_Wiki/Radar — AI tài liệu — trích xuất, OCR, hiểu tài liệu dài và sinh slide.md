---
aliases:
- document AI
- OCR
- Docling
- Nemotron Parse
- trích xuất có bằng chứng
- MultiChartNet
- OCR Bangla
- biểu đồ nhiều panel
source_count: 14
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-04
---

# AI tài liệu — trích xuất, OCR, hiểu tài liệu dài và sinh slide

> 🔬 Nghiên cứu · 14 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Mô hình mới: IBM Granite Docling V2 [[2026-12-01_radar_Granite_Docling_V2_Compact_Vis|nguồn]], NVIDIA [[Radar — Agent điều khiển máy tính, web và điện thoại|Nemotron]] 3.5 Parse cho RAG [[2026-11-27_radar_Building_on_Nemotron_35_Parse_|nguồn]], Cloudflare Clairic [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|open-weight]] [[2026-12-01_radar_Cloudflare_Clairic_System_One_|nguồn]], Typhoon OCR 2 [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] [[2026-11-24_radar_Typhoon_OCR_2_From_Thai_Docume|nguồn]].
- Tài liệu dài và nhiều trang: mã hoá xuyên trang (DocSEAM) [[2026-11-28_radar_DocSEAM_Bidirectional_Cross-Pa|nguồn]]; dựng cấu trúc theo mục lục (TETHER) [[2026-11-21_radar_TETHER_Training-Free_Elastic_T|nguồn]]; benchmark trích xuất theo schema cho các trường hợp khó (ExtractBench Pro) [[2026-11-28_radar_ExtractBench_Pro_The_Long_Tail|nguồn]].
- Trích xuất kiểm chứng được: mô hình mở nhỏ trích số từ hồ sơ SEC kèm trang và trích dẫn nguyên văn [[2026-11-21_radar_Show_Your_Work_Can_Small_Open_|nguồn]]; khôi phục dữ liệu từ hình trong bài báo khoa học (SciFig2Data) [[2026-11-27_radar_SciFig2Data_A_Workflow_for_Rec|nguồn]]; sinh hộ chiếu sản phẩm số bắt buộc ở EU [[2026-11-21_radar_From_Industrial_Product_Docume|nguồn]].
- Sinh tài liệu: KeyDeck sinh slide từ nhiều bài báo [[2026-11-28_radar_KeyDeck_Multi-Paper-to-Slide_G|nguồn]]; sinh code biểu đồ tương tác từ ảnh [[2026-11-27_radar_Beyond_Static_Charts_Benchmark|nguồn]].
- Dữ liệu dạy VLM hiểu biểu đồ nhiều panel (MultiChartNet) [[2026-12-03_radar_MultiChartNet_Task-Aware_Data_|nguồn]]; so sánh Tesseract và EasyOCR cho chữ Bangla [[2026-12-03_radar_Performance_Analysis_of_Tesser|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — AI tài liệu — trích xuất, OCR, hiểu tài liệu dài và sinh slide (chi tiết)|AI tài liệu — trích xuất, OCR, hiểu tài liệu dài và sinh slide — chi tiết]]

## Nguồn (14)
- [[2026-12-03_radar_MultiChartNet_Task-Aware_Data_|MultiChartNet: Task-Aware Data Generation for Multi-Panel Chart Understanding]] · [link](https://arxiv.org/abs/2612.02690) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Performance_Analysis_of_Tesser|Performance Analysis of Tesseract and EasyOCR for Bangla Optical Character Recognition on the Novel Bangla CrossHair Dataset]] · [link](https://arxiv.org/abs/2612.02779) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_KeyDeck_Multi-Paper-to-Slide_G|KeyDeck: Multi-Paper-to-Slide Generation via Cross-Paper Synthesis and Reference-Guided Personalization]] · [link](https://arxiv.org/abs/2611.33715) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_ExtractBench_Pro_The_Long_Tail|ExtractBench Pro: The Long Tail of Document Extraction]] · [link](https://arxiv.org/abs/2611.33791) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_DocSEAM_Bidirectional_Cross-Pa|DocSEAM: Bidirectional Cross-Page Encoding for Multi-Page Document Understanding]] · [link](https://arxiv.org/abs/2611.34420) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_SciFig2Data_A_Workflow_for_Rec|SciFig2Data: A Workflow for Recovering Structured Data from Scientific Figures]] · [link](https://arxiv.org/abs/2611.31787) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Beyond_Static_Charts_Benchmark|Beyond Static Charts: Benchmarking Interactive Chart-to-Code Generation for MLLMs]] · [link](https://arxiv.org/abs/2611.31345) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Typhoon_OCR_2_From_Thai_Docume|Typhoon OCR 2: From Thai Document Transcription to Multilingual, Multi-Task OCR]] · [link](https://arxiv.org/abs/2611.27494) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_TETHER_Training-Free_Elastic_T|TETHER: Training-Free, Elastic, ToC-Anchored Hierarchy Extraction and Recovery in Design-Driven Long Documents]] · [link](https://arxiv.org/abs/2611.24960) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Show_Your_Work_Can_Small_Open_|Show Your Work: Can Small Open Models Read SEC Filings with Evidence a Machine Can Check?]] · [link](https://arxiv.org/abs/2611.24990) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_From_Industrial_Product_Docume|From Industrial Product Documentation to Automated Digital Product Passport Generation: An Experimental Study of Large Language Models]] · [link](https://arxiv.org/abs/2611.24998) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-12-01_radar_Cloudflare_Clairic_System_One_|Cloudflare Clairic System One Extraction Models Are Now Open-Weight]] · [link](https://blog.cloudflare.com/open-clairic/) · 📅 Tue, 01 Dec 2026 03:08:58 +0000
- [[2026-12-01_radar_Granite_Docling_V2_Compact_Vis|Granite Docling V2: Compact Vision-Language Models for End-to-End Document Conversion]] · [link](https://huggingface.co/blog/ibm-granite/granite-docling-v2-compact-vision-language-models) · 📅 Mon, 30 Nov 2026 15:10:01 GMT
- [[2026-11-27_radar_Building_on_Nemotron_35_Parse_|Building on Nemotron 3.5 Parse: Open Data, Fine-Tuning, and Faster Inference]] · [link](https://huggingface.co/blog/nvidia/building-on-nemotron-35-parse-open-data-fine-tunin) · 📅 Thu, 26 Nov 2026 05:05:36 GMT