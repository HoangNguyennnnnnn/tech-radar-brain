---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-31
status: draft
source_count: 4
---

# Mô hình và engine tạo video, đồ họa 3D — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình và engine tạo video, đồ họa 3D]] · 4 nguồn · 🗓 2026-12-31

## Tổng hợp đầy đủ

Hệ sinh thái công cụ đồ họa AI ghi nhận nhiều bản nâng cấp:
1. **MAGI-2 (Bài 24, 25)**: Sand AI mở mã nguồn mô hình MAGI-2 tạo video có tiếng. Dù cấu hình gốc đòi hỏi 8 GPU (240GB VRAM/GPU), cộng đồng đã phát hành các phiên bản ComfyUI tinh chỉnh (QTIP 2-bit, Ternary, W4A8) giúp chạy được trên các dòng card RTX 4090/5090 hoặc card từ 12GB VRAM.
2. **Kandinsky3D (Bài 30)**: Dự án mã nguồn mở hỗ trợ tạo mô hình 3D (mesh) chất lượng cao kèm chất liệu PBR từ một hình ảnh duy nhất.
3. **RAEA Engine (Bài 31)**: Render Anything Engine cho phép AI Agent cắt dựng video quảng cáo, làm hiệu ứng chuyển động và game bằng câu lệnh. RAEA chạy trực tiếp trên GPU người dùng qua TypeScript, Solid và Three.js.

---

## Nguồn (4)
- [[2026-12-31_radar_AlissonerdxMAGI-2-ComfyUI_mode|Alissonerdx/MAGI-2-ComfyUI — model text-to-video đang nổi trên Hugging Face]] · [link](https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI) · 📅 2026-12-28T16:49:27.000Z
- [[2026-12-31_radar_The_Daily_Wednesday_30_Decembe|The Daily · Wednesday 30 December 2026 — Sand AI releases MAGI-2 video model weights with commercial limits]] · [link](https://ai.info/daily/2026-12-30) · 📅 Wed, 30 Dec 2026 00:31:16 GMT
- [[2026-12-31_radar_ai-foreverKandinsky3D|ai-forever/Kandinsky3D]] · [link](https://github.com/ai-forever/Kandinsky3D) · 📅 2026-12-29T23:02:26Z
- [[2026-12-31_radar_shinyobjectzraea|shinyobjectz/raea]] · [link](https://github.com/shinyobjectz/raea)
