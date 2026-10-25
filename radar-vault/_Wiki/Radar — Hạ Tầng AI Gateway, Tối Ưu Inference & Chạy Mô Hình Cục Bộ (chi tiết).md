---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-10-25
status: draft
source_count: 4
---

# Hạ Tầng AI Gateway, Tối Ưu Inference & Chạy Mô Hình Cục Bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ Tầng AI Gateway, Tối Ưu Inference & Chạy Mô Hình Cục Bộ]] · 4 nguồn · 🗓 2026-10-25

## Tổng hợp đầy đủ

Hạ tầng AI tập trung vào việc giảm độ trễ, tối ưu chi phí và quản lý đa nhà cung cấp:
- **Shepherd Model Gateway (SMG) (Bài 20) & Otari (Bài 23):** SMG là cổng định tuyến mô hình bằng Rust, sử dụng gRPC pipeline và KV cache-aware routing giúp tối đa hóa hiệu suất GPU trên vLLM, SGLang, TRT-LLM. Otari giúp doanh nghiệp quản lý hơn 40 nhà cung cấp AI qua 1 endpoint duy nhất, cho phép cấp key ảo, giới hạn ngân sách và theo dõi lưu lượng.
- **Uzu (Bài 13):** Engine suy luận hiệu năng cao viết bằng Rust cho ứng dụng cục bộ, tận dụng bộ nhớ hợp nhất (unified memory) trên thiết bị Apple để đạt độ trễ bằng 0.
- **BitNet (bitnet.cpp) từ Microsoft (Bài 55):** Phát hành VibeASR.cpp (nhận dạng giọng nói đa ngôn ngữ thời gian thực trên CPU) và các mô hình BitNet-embedding (0.6B và 270M) định dạng lượng hóa I2_S 1-bit, tăng tốc suy luận từ 1.32x đến 2.28x so với F16 trên CPU x86 và ARM.

---

## Nguồn (4)
- [[2026-10-23_radar_trymiraiuzu|trymirai/uzu]] · [link](https://github.com/trymirai/uzu)
- [[2026-10-21_radar_smg-projectsmg|smg-project/smg]] · [link](https://github.com/smg-project/smg)
- [[2026-10-20_radar_mozilla-aiotari|mozilla-ai/otari]] · [link](https://github.com/mozilla-ai/otari)
- [[2026-10-14_radar_microsoftBitNet|microsoft/BitNet]] · [link](https://github.com/microsoft/BitNet)
