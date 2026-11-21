---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-14
---

# Hạ tầng, Phần cứng & Tối ưu hóa Chạy Mô hình LLM (LLM Infrastructure, Hardware — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng, Phần cứng & Tối ưu hóa Chạy Mô hình LLM (LLM Infrastructure, Hardware]] · 3 nguồn · 🗓 2026-09-14

## Tổng hợp đầy đủ

- **Gộp tài nguyên phân tán**: `Mesh-LLM` giải quyết bài toán thiếu hụt phần cứng bằng cách kết nối các nút (nodes) riêng lẻ thành một mạng lưới (mesh). Hệ thống tự động quyết định chạy mô hình cục bộ, chuyển hướng đến nút đồng cấp (peer), hoặc chia tách mô hình (Skippy stage splits) khi mô hình quá lớn so với một máy đơn lẻ.
- **Quản lý cụm GPU doanh nghiệp**: `gpustack/gpustack` là trình quản lý cụm GPU mã nguồn mở hỗ trợ phân bổ tài nguyên trên máy chủ vật lý, Kubernetes và đám mây. Nó tích hợp sẵn các công cụ phục vụ hiệu năng cao (vLLM, SGLang, [[Radar — Hạ tầng Phục vụ Suy luận AI (AI Inference Infrastructure)|TensorRT-LLM]]), hỗ trợ các kỹ thuật giảm độ trễ TTFT (LMCache, HiCache) và các phương pháp giải mã suy đoán ([[Radar — Tối ưu hóa chi phí và hiệu năng LLM|speculative decoding]]) như EAGLE3, [[Radar — Tối ưu hóa Phần cứng, Suy luận và Xử lý Tài liệu AI|MTP]]. Ngoài ra, GPUStack cho phép khởi tạo các instance GPU truy cập qua SSH theo yêu cầu.
- **Suy luận mô hình cực lớn trên phần cứng yếu**: `JustVugg/colibri` là một công cụ suy luận viết bằng C thuần (zero dependencies) nhằm chạy các mô hình Mixture of Experts (MoE) khổng lồ như GLM-5.2/5.3 (744B), Kimi K3 (2.8T), DeepSeek V4 Flash (284B). Colibrì coi VRAM, RAM và ổ cứng lưu trữ là một hệ thống phân tầng bộ nhớ duy nhất (AI memory multitiering) để truyền trực tiếp (stream) các chuyên gia (experts) từ ổ đĩa, giúp giảm thiểu sự phụ thuộc vào các dòng GPU đắt đỏ.

---

## Nguồn (3)
- [[2026-09-13_radar_Mesh-LLMmesh-llm|Mesh-LLM/mesh-llm]] · [link](https://github.com/Mesh-LLM/mesh-llm)
- [[2026-09-12_radar_gpustackgpustack|gpustack/gpustack]] · [link](https://github.com/gpustack/gpustack)
- [[2026-09-12_radar_JustVuggcolibri|JustVugg/colibri]] · [link](https://github.com/JustVugg/colibri)