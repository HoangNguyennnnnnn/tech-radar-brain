---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Tải trọng tài chính và mô hình kinh doanh Token Factory trong hạ tầng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tải trọng tài chính và mô hình kinh doanh Token Factory trong hạ tầng AI]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Ngành công nghiệp hạ tầng AI đang trải qua bước chuyển dịch mạnh mẽ sang mô hình "Token Factory", một khái niệm do CEO Nvidia Jensen Huang cổ vũ nhằm đánh giá hiệu năng phần cứng dựa trên sản lượng đầu ra (token throughput) và chi phí trên mỗi token thay vì thời gian hoạt động của GPU. Các đơn vị như Nebius, Baidu AI Cloud, Sarvam, AutoInference và Saturn Cloud đã đồng loạt thương mại hóa các gói dịch vụ theo mô hình này.

Sự phát triển của phần cứng cùng các giải pháp tối ưu phần mềm (caching, speculative decoding, disaggregated serving) đã kéo chi phí suy luận giảm sâu. Thống kê của Nvidia cho thấy chi phí sản xuất token cho mô hình DeepSeek-R1 chạy trên hệ thống Blackwell GB300 đạt mức 0,12 USD/triệu token khi tối ưu 100% công suất, so với 4,20 USD trên Hopper H200. Theo dữ liệu từ Ramp, mức giá trung bình mà các doanh nghiệp Mỹ phải trả cho 1 triệu token đã giảm 41%, từ 1,15 USD (tháng 3/2026) xuống 0,68 USD (tháng 9/2026). Rủi ro lớn nhất của mô hình này vẫn là thời gian GPU nhàn rỗi (idle time) gây lãng phí tài chính cho đơn vị vận hành.

---

## Nguồn (1)
- [[2026-12-29_radar_Cloud_hosts_and_NVIDIA_adopt_t|Cloud hosts and NVIDIA adopt token factories for metered AI inference]] · [link](https://digestai.news/story/cloud-hosts-and-nvidia-adopt-token-factories-for-metered-ai-inference?utm_source=rss) · 📅 Mon, 28 Dec 2026 21:47:17 GMT
