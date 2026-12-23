---
conjecture_id: cj-3c10b9
conjecture_mode: pairs
conjecture_pair: Radar — Bộ nhớ Agent và quản lý ngữ cảnh Prompt||Radar — Chẩn đoán
  sự cố Prompt Cache và nén KV-Cache bằng KVBytePack
conjecture_status: đề-xuất
elo: 984.1
matches: 3
scores:
  evidence: 0.518
  feasibility: 1.0
  impact: 0.5
  momentum: 1.0
  novelty: 0.25
  testability: 1.0
source_count: 6
sources:
- 2026-12-10_radar_KVBytePack_Diagnosing_Byte-Lev
- 2026-12-18_radar_Frames_The_Prompt_Cache_as_a_T
- 2026-12-18_radar_KG-Based_Memory_of_Interventio
- 2026-12-18_radar_My_Mom_Is_Not_Your_Mom_Measuri
- 2026-12-18_radar_RAMP_Risk-Aware_Memory-Guided_
- 2026-12-18_radar_The_Duty_to_Remember_Memory_th
status: draft
tags:
- type/conjecture
test_weeks: 1.0
triage: 0.753
type: note
updated: '2026-12-18'
---

# Giả thuyết — Kiểm toán chi phí prompt cache cho đội chạy agent

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine: một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.75; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu quét log gọi API của agent để tìm 7 kiểu phá cache theo byte (như [[Radar — Chẩn đoán sự cố Prompt Cache và nén KV-Cache bằng KVBytePack|KVBytePack]]) và tự sắp lại cấu trúc prompt, thì phần ghi cache trong ngân sách input giảm từ mức 54–68% xuống dưới 30%, tiết kiệm ít nhất 20% hoá đơn LLM so với để nguyên.

## Vì sao có thể đúng
[[Radar — Chẩn đoán sự cố Prompt Cache và nén KV-Cache bằng KVBytePack|KVBytePack]] đã tự sửa 5/6 sự cố phá cache phổ biến, đưa hit-rate từ 0% lên 75,81–86,88%. Vault ghi nhận ghi cache chiếm 54–68% ngân sách input dù hit-rate báo cáo cao, tức tiền mất ở chỗ ghi lại, không phải ở hit-rate.

## Ai quan tâm
Công ty và đội nội bộ chạy agent nhiều (hỗ trợ khách hàng, coding agent), bộ phận FinOps.

## Giá trị nếu đúng
Hoá đơn LLM của đội chạy agent có thể giảm 20% trở lên; bán dạng báo cáo kiểm toán một lần cộng kiểm tra trong CI.

## Bài thử nhỏ nhất
Lấy log 1 tuần của 2–3 agent đang chạy (hoặc agent nội bộ), chạy [[Radar — Chẩn đoán sự cố Prompt Cache và nén KV-Cache bằng KVBytePack|KVBytePack]], sửa cấu trúc prompt, chạy lại cùng tác vụ và so chi phí. Khoảng 1 tuần.

## Bỏ nếu
Tiết kiệm dưới 10% hoá đơn, hoặc Datadog/nhà cung cấp LLM đã làm sẵn tính năng tự sửa tương đương.

## Giả định
- Log có trường cache_creation/cache_read
- Khách cho xem log gọi API

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: giảm hoá đơn LLM do ghi cache thừa
- Cơ chế: phát hiện lỗi phá cache theo byte + sắp lại prompt
- Cách đo: tỉ lệ ghi cache trong input, % tiết kiệm trên log thật

## Khả thi
- ✅ Có dữ liệu/benchmark công khai để thử ngay
- ✅ Có model/code mở để dùng lại
- ✅ Chạy được trên ≤1 GPU / máy cá nhân
- ✅ Bài thử nhỏ nhất làm xong trong ≤2 tuần
- ✅ Không cần quyền đặc biệt (hiện trường, dữ liệu mật, phần cứng đắt, giấy phép)

## Điểm
| Tiêu chí | Điểm 0–1 | Nguồn điểm |
|---|---|---|
| Khả thi (checklist) | 1.00 | code từ checklist |
| Kiểm chứng được | 1.00 | LLM, thang 1–5 |
| Tác động | 0.50 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.52 | code: số nguồn |
| Độ mới × phạm vi | 0.25 | LLM, trọng số thấp |
| Độ nóng | 1.00 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (vấn-đề): [[Radar — Bộ nhớ Agent và quản lý ngữ cảnh Prompt]]
  - Bộ nhớ của AI Agent thường xuyên gặp lỗi gộp nhầm đại từ phụ thuộc ngữ cảnh ([[Radar — Bộ nhớ Agent và quản lý ngữ cảnh Prompt|Context-Dependent Reference]] Merges), ví dụ gộp "mẹ của tôi" từ hai người nói khác nhau thành một nhân vật duy nhất ([[Radar — Bộ nhớ Agent và quản lý ngữ cảnh Prompt|Graphiti]] bị lỗi ở 39/120 kịch bản).
  - Chi phí ghi cache (cache writes) chiếm 54-68% ngân sách input prompt của agent dù tỷ lệ hit-rate báo cáo cao, do thiếu cơ chế quản lý cấu trúc prompt ổn định.
- **Năng lực** (nghiên-cứu): [[Radar — Chẩn đoán sự cố Prompt Cache và nén KV-Cache bằng KVBytePack]]
  - Ra mắt công cụ [[Radar — Chẩn đoán sự cố Prompt Cache và nén KV-Cache bằng KVBytePack|KVBytePack]] (v0.5.0) phát hiện và khắc phục tự động các sự cố ngầm làm giảm tỷ lệ trúng Prompt-Cache về 0%.
  - Phân loại 7 mã sự cố phá vỡ cache do sai lệch byte (sắp xếp lại khóa json, thêm timestamp vào byte đầu, trôi sliding window...).
  - Tự động sửa chữa 5/6 sự cố phổ biến trên GitHub, phục hồi tỷ lệ hit-rate từ 0% lên 75.81% - 86.88%.
  - Tích hợp codec [[Radar — Chẩn đoán sự cố Prompt Cache và nén KV-Cache bằng KVBytePack|KVZ1]] giúp nén tensor KV dạng byte, nâng tỷ lệ nén Zstandard-1 trên Qwen BF16 từ 1.29x lên 1.60x.
- **Cầu nối**: tỷ lệ hit rate, cache, prompt
- **Đã có người làm?** https://www.datadoghq.com/blog/prompt-cache-investigation-ccm-agent-observability.md (Datadog điều tra cache miss), https://dev.to/mukundakatta/cachebench-stop-finding-out-about-prompt-cache-regressions-from-the-invoice-j7m (agenttrace, claude-cost)