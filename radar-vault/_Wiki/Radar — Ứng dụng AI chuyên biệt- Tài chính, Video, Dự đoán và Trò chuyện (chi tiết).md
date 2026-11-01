---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-29'
---

# Ứng dụng AI chuyên biệt: Tài chính, Video, Dự đoán và Trò chuyện — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI chuyên biệt- Tài chính, Video, Dự đoán và Trò chuyện]] · 8 nguồn · 🗓 2026-08-25

## Tổng hợp đầy đủ

- **Sản xuất Video & Hình ảnh**: 
  - `OpenMontage` cung cấp 12 pipeline sản xuất, hơn 100 công cụ và 700 tệp kỹ năng/kiến thức để biến các trợ lý AI thành một studio dựng phim tự động từ khâu lên kịch bản, tìm kiếm tài nguyên đến biên tập.
  - `awesome-gpt-image-2` cung cấp thư viện prompt công nghiệp và template đảo ngược (reverse-engineered) với hơn 470 ca sử dụng cho GPT-Image2.
- **Tài chính & Giao dịch**:
  - `Vibe-Trading` tích hợp cổng MCP chính thức của Interactive Brokers (IBKR) để đọc thông tin danh mục đầu tư và vị thế thực tế, hỗ trợ công cụ lên lịch nghiên cứu tự động. Dự án đưa ra cảnh báo bảo mật nghiêm ngặt về việc bị mạo danh tài khoản X và các hợp đồng token giả mạo.
  - `Tick-Stock-Panel (TSP)` (gồm bản gốc và bản tùy biến theo nguồn dữ liệu TickFlow) là bàn làm việc định lượng tự host, không tốn chi phí vận hành dành cho thị trường cổ phiếu A-share Trung Quốc. Hệ thống sử dụng thư viện Polars để quét toàn bộ thị trường trong mili-giây, hỗ trợ 18 chiến lược tích hợp, kiểm thử lịch sử (backtest), phân tích tài chính bằng AI và gửi cảnh báo qua Feishu.
- **Mô phỏng & Dự đoán**: `MiroFish` sử dụng công nghệ multi-agent để xây dựng một thế giới kỹ thuật số song song từ các thông tin đầu vào (tin tức, chính sách). Hàng ngàn agent có tính cách và trí nhớ riêng sẽ tương tác để người điều hành có thể thử nghiệm các biến số và dự đoán xu hướng tương lai ở quy mô vĩ mô.
- **Tương tác & Âm thanh**:
  - `AIRI` là dự án nguồn mở tự host lấy cảm hứng từ Neuro-sama, tạo ra các nhân vật ảo (cyber waifu) có khả năng trò chuyện thoại thời gian thực và chơi game cùng người dùng.
  - `VoiceStudio` (trước đây là OmniVoice-Studio) là giải pháp thay thế ElevenLabs chạy hoàn toàn cục bộ (offline-first). Công cụ hỗ trợ 16 công cụ TTS, 11 công cụ ASR, danh mục 646 ngôn ngữ, cho phép nhân bản giọng nói, lồng tiếng video và tạo sách nói trực tiếp trên thiết bị của người dùng (hỗ trợ [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]], Apple Silicon MPS/[[Radar — Công nghệ Tạo Video và Đa phương tiện bằng AI|MLX]]).

---

## Nguồn (8)
- [[2026-08-25_radar_calesthioOpenMontage|calesthio/OpenMontage]] · [link](https://github.com/calesthio/OpenMontage)
- [[2026-08-25_radar_HKUDSVibe-Trading|HKUDS/Vibe-Trading]] · [link](https://github.com/HKUDS/Vibe-Trading)
- [[2026-08-24_radar_shy3130tick-stock-panel|shy3130/tick-stock-panel]] · [link](https://github.com/shy3130/tick-stock-panel)
- [[2026-08-24_radar_moeru-aiairi|moeru-ai/airi]] · [link](https://github.com/moeru-ai/airi)
- [[2026-08-24_radar_freestyleflyawesome-gpt-image-|freestylefly/awesome-gpt-image-2]] · [link](https://github.com/freestylefly/awesome-gpt-image-2)
- [[2026-08-24_radar_666ghjMiroFish|666ghj/MiroFish]] · [link](https://github.com/666ghj/MiroFish)
- [[2026-08-23_radar_shy3130tickflow-stock-panel|shy3130/tickflow-stock-panel]] · [link](https://github.com/shy3130/tickflow-stock-panel)
- [[2026-08-23_radar_debpalashVoiceStudio|debpalash/VoiceStudio]] · [link](https://github.com/debpalash/VoiceStudio)

## Liên quan
- [[Radar — Ứng dụng AI tạo tác & Đa phương tiện]]
- [[Radar — AI Agent ứng dụng chuyên biệt (Tài chính, Video, Thiết kế, Đời sống)]]