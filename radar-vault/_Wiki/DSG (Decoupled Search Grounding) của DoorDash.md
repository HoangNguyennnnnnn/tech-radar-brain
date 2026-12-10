---
type: concept
aliases:
- Decoupled Search Grounding
- DSG
- DoorDash search grounding
source_count: 2
sources:
- 2026-12-03_DoorDash_DSG_giảm_98_chi_phí_search_grou
- 2026-12-01_radar_DoorDash_reduced_LLM_search_co
status: draft
summary: Kiến trúc tách search grounding khỏi LLM thành gateway MCP dùng chung (provider
  cắm-rút, cache 2 lớp, telemetry) — giảm >98% chi phí ở DoorDash
tags:
- type/concept
updated: '2026-12-10'
---

# DSG (Decoupled Search Grounding) của DoorDash

> 🗓 2026-11-30 · Nguồn: [DoorDash Engineering](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/) · thảo luận trên Hacker News 227 điểm

## Vấn đề
Hệ thống hiểu ý định truy vấn (QIU) của [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|DoorDash]] cần **grounding** — tra catalog và web để hiểu truy vấn mơ hồ (vd "450 north" hoá ra là một nhà máy bia → nhóm Alcohol). Ban đầu dùng **native search** (nhà cung cấp model tự search bên trong lời gọi API), gặp 3 vấn đề:
- **Control**: model và backend search dính chặt.
- **Reuse**: cùng truy vấn từ nhiều agent đều trả phí search lại từ đầu.
- **Observability & định dạng**: không thấy chi phí/độ trễ từng truy vấn; bật search hay phá định dạng đầu ra. Trên HotpotQA, Claude Sonnet 4 với native search bỏ qua chỉ thị "chỉ trả đáp án" **78,1%** số lần.

## Cách làm
Đưa grounding ra **một gateway dùng chung, tương thích MCP**; agent gọi gateway thay vì gọi API search:
1. **Provider cắm-rút** — Serper, BrightData, Firecrawl, Exa, Tavily (và cả native search) sau một giao diện; thêm provider bằng adapter YAML, không sửa code.
2. **Fallback chain** — lỗi/timeout → provider kế tiếp.
3. **Cache 2 lớp** — chuẩn hoá truy vấn → cache khớp chính xác → cache ngữ nghĩa (embedding) → mới search thật; TTL theo tốc độ lỗi thời.
4. **Kết quả chuẩn hoá có nguồn** — schema chung (title, URL, snippet) trả dạng tool response có cấu trúc.
5. **Độ sâu truy xuất là tham số cấu hình** + **telemetry từng request** (provider, cache, độ sâu, độ trễ, chi phí).

## Số liệu
| Workload QIU (model Gemini Flash) | Native: chính xác / $ per 1K | DSG + Serper |
|---|---|---|
| Retail (N=7.988) | 93,40% / $7,90 | 93,90% / $0,110 |
| Long-tail synthetic (N=2.335) | 87,62% / $10,37 | 87,79% / $0,146 |

- Benchmark công khai (5 model; HotpotQA, SimpleQA, FreshQA): DSG 83–86% vs native 87,7%, rẻ hơn ~10–30×. **FreshQA (cần tin mới): native thắng ở cả 5 model.**
- Cache: lạnh hit 6,2% · $0,738/1K · 4.570 ms → ấm hit 99,4% · $0,004/1K · 1.465 ms (−68% độ trễ).
- Độ sâu: 2→6 kết quả tăng 78,7%→84,9%; lên 10 chỉ thêm 0,6 điểm.

## Bài học & hạn chế
- Grounding nên là **giao diện tường minh, đo được**, không phải tính năng gắn vào model; độ sâu và provider cấu hình theo từng workload.
- Hạn chế: phụ thuộc vendor bên thứ ba; multi-hop lợi ít từ search (cần truy xuất lặp); lan man mới giảm chứ chưa hết.

## Liên quan
- [[Radar — Dự báo thời gian và mô phỏng đám đông]]
- [[Radar — AI và Tối ưu hóa Tìm kiếm-Truy xuất Thông tin]]
- [[LLM Serving]]