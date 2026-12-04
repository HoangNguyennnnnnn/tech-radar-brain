---
source_count: 14
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# AI tài liệu — trích xuất, OCR, hiểu tài liệu dài và sinh slide — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI tài liệu — trích xuất, OCR, hiểu tài liệu dài và sinh slide]] · 14 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Tin và nghiên cứu về mô hình đọc, trích xuất và sinh tài liệu.

- KeyDeck: sinh bộ slide từ nhiều bài báo — tổng hợp xuyên bài và cá nhân hoá theo bộ slide tham chiếu. [[2026-11-28_radar_KeyDeck_Multi-Paper-to-Slide_G|nguồn]]
- ExtractBench Pro: benchmark trích xuất tài liệu theo schema, 6 kiểu khó ít có trong dữ liệu hiện có, tạo bằng bộ sinh tài liệu tổng hợp tất định. [[2026-11-28_radar_ExtractBench_Pro_The_Long_Tail|nguồn]]
- DocSEAM: mã hoá xuyên trang hai chiều cho hiểu tài liệu nhiều trang — VLM hiện mã hoá từng trang riêng nên đứt mạch ở ranh giới trang. [[2026-11-28_radar_DocSEAM_Bidirectional_Cross-Pa|nguồn]]
- SciFig2Data: workflow khôi phục dữ liệu có cấu trúc từ hình ghép trong bài báo khoa học ở quy mô cả kho tài liệu. [[2026-11-27_radar_SciFig2Data_A_Workflow_for_Rec|nguồn]]
- Benchmark sinh code biểu đồ tương tác (không chỉ biểu đồ tĩnh) từ ảnh cho mô hình đa phương thức lớn. [[2026-11-27_radar_Beyond_Static_Charts_Benchmark|nguồn]]
- Typhoon OCR 2: từ chép tài liệu tiếng Thái lên OCR [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]], đa tác vụ — trích thông tin và giữ cấu trúc trang trong một mô hình theo prompt. [[2026-11-24_radar_Typhoon_OCR_2_From_Thai_Docume|nguồn]]
- TETHER: trích xuất và khôi phục cấu trúc phân cấp neo theo mục lục cho tài liệu dài thiết kế phức tạp, không cần huấn luyện. [[2026-11-21_radar_TETHER_Training-Free_Elastic_T|nguồn]]
- 'Show Your Work': [[Radar — Tranh luận kiểm soát AI — mô hình mở, minh bạch của lab, quyền của con người|mô hình mở]] nhỏ chạy trên một GPU phổ thông có trích số liệu từ hồ sơ SEC kèm bằng chứng máy kiểm được (số trang + trích nguyên văn chứa con số) không. [[2026-11-21_radar_Show_Your_Work_Can_Small_Open_|nguồn]]
- Từ tài liệu sản phẩm công nghiệp tới tự động sinh 'hộ chiếu sản phẩm số' (DPP) bắt buộc khi bán ở EU bằng LLM — nghiên cứu thực nghiệm. [[2026-11-21_radar_From_Industrial_Product_Docume|nguồn]]
- Cloudflare tự nhận là 'neolab' tự xây mô hình: phát hành [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|open-weight]] Clairic bản cập nhật (trích xuất tài liệu phức tạp gồm ảnh, [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]]; xử lý bảng, danh sách, ngày tốt hơn) cùng System One. [[2026-12-01_radar_Cloudflare_Clairic_System_One_|nguồn]]
- IBM Granite Docling V2: VLM nhỏ chuyển đổi tài liệu end-to-end, giữ nghĩa của bảng, công thức, code, danh sách, hình và thứ tự đọc. [[2026-12-01_radar_Granite_Docling_V2_Compact_Vis|nguồn]]
- NVIDIA Nemotron 3.5 Parse: mô hình tài liệu nhỏ chuyển ảnh trang thành dữ liệu có cấu trúc cho RAG; bài mới công bố dữ liệu mở, cách fine-tune và suy luận nhanh hơn. [[2026-11-27_radar_Building_on_Nemotron_35_Parse_|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) về hiểu biểu đồ và OCR.

- [[Radar — AI tài liệu — trích xuất, OCR, hiểu tài liệu dài và sinh slide|MultiChartNet]]: sinh dữ liệu lớn có căn cứ để dạy VLM hiểu [[Radar — AI tài liệu — trích xuất, OCR, hiểu tài liệu dài và sinh slide|biểu đồ nhiều panel]] và suy luận xuyên panel [[2026-12-03_radar_MultiChartNet_Task-Aware_Data_|nguồn]]
- So sánh Tesseract và EasyOCR cho nhận dạng chữ Bangla trên bộ dữ liệu mới Bangla-CrossHair [[2026-12-03_radar_Performance_Analysis_of_Tesser|nguồn]]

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