---
type: text-capture
created: 2026-12-03
tags:
- type/text-capture
status: draft
confidence: low
source: text:a3831bf0d7d29ccd
wiki_status: ingested
ingested_at: '2026-12-03'
ingested_hash: c447089ef0551e72b5ca5442332e390b52e3fd64
---

# DoorDash DSG — giảm 98% chi phí search grounding cho LLM (tóm tắt bài blog)

# DoorDash DSG (Decoupled Search Grounding) — tóm tắt bài blog

Nguồn: https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/ (đăng 2026-11-30; tóm tắt diễn giải lại, không phải nguyên văn)

## Vấn đề
Hệ thống hiểu ý định truy vấn (QIU – query intent understanding) của DoorDash dùng bằng chứng từ catalog và web để hiểu các truy vấn mơ hồ (vd "450 north" ban đầu bị hiểu là nhà hàng, grounding tìm ra là một nhà máy bia thủ công → phân vào Alcohol). Trước đó dùng "native search" (nhà cung cấp model tự search trong lời gọi API). Ba vấn đề:
- Control: model và backend search dính chặt, đổi cái này phải sửa tích hợp cái kia.
- Reuse: cùng một truy vấn từ các agent khác nhau đều trả phí search đầy đủ.
- Observability & output contract: không thấy chi phí/độ trễ theo từng truy vấn; bật search hay phá định dạng đầu ra bắt buộc. Trên HotpotQA, câu trả lời native search của Claude Sonnet 4 bỏ qua chỉ thị "chỉ trả lời đáp án" 78,1% số lần (có ca trả 245 ký tự khi cần 3 ký tự).

## Cách làm: DSG — tách grounding ra một gateway dùng chung, tương thích MCP
- Nhà cung cấp cắm-rút: Serper, BrightData, Firecrawl, Exa, Tavily sau một giao diện; native search cũng đăng ký như 1 provider. Thêm provider HTTP mới bằng adapter YAML (endpoint, template request, ánh xạ response, metadata chi phí), không sửa code ứng dụng.
- Chuỗi fallback: timeout/lỗi → chuyển sang provider kế tiếp.
- Cache 2 lớp: chuẩn hoá truy vấn → cache khớp chính xác → cache ngữ nghĩa (độ tương đồng embedding) trước khi search thật. Cache tách theo provider, TTL chỉnh theo tốc độ thông tin lỗi thời.
- Kết quả chuẩn hoá, giữ nguồn: mọi provider → cùng schema (title, URL, snippet), trả dạng tool response có cấu trúc → giữ provenance, giảm lệch định dạng.
- Độ sâu truy xuất (số kết quả) thành tham số cấu hình.
- Telemetry từng request: provider, cache hit/miss, độ sâu, độ trễ, chi phí.
Kiến trúc: agent gọi DSG gateway thay vì gọi API search trực tiếp; gateway lo cache, định tuyến provider, chuẩn hoá; model suy luận thay được độc lập. Cache dùng chung nên workload này hưởng hit của workload khác.

## Số liệu
QIU production (Gemini Flash làm model suy luận; chi phí /1K truy vấn chưa gồm inference model):
| Dataset | Native: độ chính xác / chi phí | DSG + Serper |
|---|---|---|
| Retail (N=7.988) | 93,40% / $7,90 | 93,90% / $0,110 |
| Long-tail synthetic (N=2.335) | 87,62% / $10,37 | 87,79% / $0,146 |
→ giảm >98% chi phí, độ chính xác bằng hoặc nhỉnh hơn.

Benchmark công khai (GPT-4o, GPT-4o-mini, Gemini 2.5 Flash/Pro, Claude Sonnet 4; HotpotQA, SimpleQA, FreshQA):
- DSG đạt 83–86% so với native 87,7%, rẻ hơn khoảng 10–30 lần.
- DSG + BrightData kém native 1,6 điểm, rẻ hơn ~11 lần. DSG + Serper < $0,70 / 1.000 truy vấn.
- FreshQA (cần thông tin mới): native thắng DSG ở cả 5 model.

Cache: lượt lạnh hit 6,2%, $0,738/1K, 4.570 ms; lượt ấm hit 99,4%, $0,004/1K, 1.465 ms (giảm 68% độ trễ).
Độ sâu (SimpleQA, 3 model): 2→6 kết quả: 78,7% → 84,9%; lên 10 chỉ thêm 0,6 điểm (85,5%).

## Bài học
- Coi grounding là một giao diện tường minh, đo được, không phải tính năng của model.
- Tool response có cấu trúc giảm lan man do search gây ra.
- Cache dùng chung tích luỹ giá trị qua nhiều workload.
- Độ sâu truy xuất và provider nên cấu hình theo từng workload.
- Native search vẫn mạnh hơn với truy vấn cần độ mới.

## Hạn chế
Phụ thuộc nhà cung cấp bên thứ ba (ổn định, độ trễ, chất lượng); suy luận multi-hop lợi ít từ search (có lẽ cần truy xuất lặp); lan man mới giảm chứ chưa hết → cần validator theo hợp đồng đầu ra. Dự định: định tuyến thích ứng theo truy vấn, kiểm tra đầu ra, truy xuất lặp.