---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-23'
status: draft
source_count: 5
---

# Tăng tốc suy luận và quản lý KV Cache cho mô hình ngôn ngữ lớn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tăng tốc suy luận và quản lý KV Cache cho mô hình ngôn ngữ lớn]] · 5 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Suy luận trên đoạn ngữ cảnh dài (Long-Context) và gọi công cụ đa lượt khiến chi phí prefill KV Cache trở thành điểm nghẽn chính của LLM. Reprise giải quyết vấn đề này bằng cách nắn hướng (steering) các trạng thái ẩn đã lưu trữ của phản hồi công cụ theo hướng biểu diễn của tiền tố mới, loại bỏ chi phí tính toán lại từ đầu. TideCache khắc phục lỗi lệch pha góc xoay Rotary khi chèn/xóa token trong mô hình Diffusion LM thông qua cơ chế hiệu chỉnh vị trí và nội dung chính xác. Đối với kiến trúc looped LM (tái sử dụng khối mạng $R$ lần), SinkLoop phát hiện hiện tượng tràn attention sink và khắc phục bằng cách giữ nguyên độ sâu 4 vị trí đầu, giúp GPU 40GB phục vụ gấp 4 lần lượng yêu cầu đồng thời. Trong kỹ thuật Speculative Decoding, ReTree tái sử dụng các nhánh cây đã được chấm điểm bởi mô hình mục tiêu thay vì bỏ đi khi gặp lỗi lệch từ, còn Ocyroe chưng cất mô hình cây nháp (draft tree) và tách attention thành hai lượt unmasked/masked, mang lại gia tốc tính toán 4,19 lần không tổn hại độ chính xác.

---

## Nguồn (5)
- [[2026-12-18_radar_Recovering_Tool_Caches_from_Mu|Recovering Tool Caches from Mutable Contexts via Projection Steering]] · [link](https://arxiv.org/abs/2612.25827) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_TideCache_Training-free_KV_Cac|TideCache: Training-free KV Caching for Insertion-Deletion Editing in Diffusion Language Models]] · [link](https://arxiv.org/abs/2612.26137) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_SinkLoop_Aligned_Shallow-Prefi|SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language ModelsZuowei Zhang, Xiaotian Li, Siyuan Li, Te Sun, Shipeng Luo, Chenghao Sun, Hanbo Song]] · [link](https://arxiv.org/abs/2612.26528) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_ReTree_Reusing_Target-Scored_B|ReTree: Reusing Target-Scored Branches for Training-Free Speculative Decoding to Accelerate LLM Inference]] · [link](https://arxiv.org/abs/2612.26034) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Ocyroe_Learning_and_Verifying_|Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding]] · [link](https://arxiv.org/abs/2612.26162) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khôi phục Attention Sink cho mô hình ngôn ngữ lai Hybrid LLM]]