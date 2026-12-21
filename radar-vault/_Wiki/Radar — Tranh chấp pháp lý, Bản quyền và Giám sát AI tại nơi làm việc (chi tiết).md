---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-12-18'
---

# Tranh chấp pháp lý, Bản quyền và Giám sát AI tại nơi làm việc — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tranh chấp pháp lý, Bản quyền và Giám sát AI tại nơi làm việc]] · 5 nguồn · 🗓 2026-07-20

## Tổng hợp đầy đủ

# KẾT QUẢ (bản đã tích hợp = giữ hết cũ + thêm mới):

- **Vụ kiện bí mật thương mại giữa Apple và OpenAI**: 
    * Apple đã chính thức đệ đơn kiện OpenAI vi phạm bí mật thương mại, cáo buộc một mô hình hành vi sai trái có hệ thống liên quan đến việc cố tình lôi kéo các cựu nhân viên và nhân viên hiện tại của [[Radar — Tranh chấp pháp lý, Bản quyền và Giám sát AI tại nơi làm việc|Apple]] nhằm đánh cắp thông tin mật. Đơn khiếu nại tuyên bố có hơn 400 cựu nhân viên [[Radar — Tranh chấp pháp lý, Bản quyền và Giám sát AI tại nơi làm việc|Apple]] đang làm việc tại OpenAI và hành vi sai trái này liên quan đến cả Giám đốc phần cứng của OpenAI.
    * OpenAI phản hồi rằng họ chưa thấy bất kỳ bằng chứng nào chứng minh cáo buộc này có cơ sở.
    * Vụ kiện diễn ra vào thời điểm nhạy cảm khi OpenAI được cho là đang chuẩn bị cho kế hoạch IPO. Các chuyên gia trên podcast Equity của TechCrunch nhận định rằng, dù tòa án có đưa ra lệnh cấm hay không, vụ kiện này chắc chắn sẽ làm chậm trễ kế hoạch phát triển thiết bị phần cứng di động và nỗ lực IPO của OpenAI.
- **Patreon siết chặt kiểm soát dữ liệu**: Patreon thông báo hợp tác với Cloudflare để trực tiếp chặn các bot AI thu thập dữ liệu của nhà sáng tạo mà không được phép. Patreon sử dụng công nghệ AI Crawl Control của Cloudflare để thực thi chính sách này. Động thái này diễn ra sau khi Patreon ra mắt các công cụ khám phá mới như Home Feed và Quips, vô tình khiến nội dung dễ bị bot tiếp cận hơn. Cloudflare hiện cũng cung cấp công cụ "Pay Per Crawl" cho phép các trang web tính phí các bot AI muốn thu thập dữ liệu.
- **Điều dưỡng phản đối giám sát bằng AI**: Các điều dưỡng tại Kaiser Permanente (California) bày tỏ lo ngại sâu sắc về việc ban quản lý sử dụng phần mềm AI để giám sát thời gian gọi điện thoại hỗ trợ bệnh nhân (bị khiển trách nếu gọi quá 15 phút), dự đoán năng suất làm việc hàng ngày và đánh giá mức độ đồng cảm qua giọng nói. Hiệp hội Điều dưỡng California (CNA) đại diện cho 25.000 điều dưỡng đang đàm phán hợp đồng mới để hạn chế tình trạng này, trong bối cảnh các nhà lập pháp California đang xem xét các dự luật bảo vệ nhân viên y tế khỏi sự trả đũa khi họ không tuân theo quyết định tự động của AI.
- **[[Radar — Quản trị và an toàn AI|Rủi ro]] bảo mật từ Claude Code và giải pháp cô lập**: Claude Code là một [[Radar — Hệ sinh thái công cụ và ứng dụng AI|công cụ lập trình]] mạnh mẽ nhưng việc chạy nó trực tiếp trên máy tính làm việc chính mang lại rủi ro an ninh lớn, đặc biệt là khi sử dụng cờ `--dangerously-skip-permissions`. Để giải quyết vấn đề này, các nhà phát triển đã chia sẻ hướng dẫn từng bước để biến một máy Mac cũ/phụ thành một môi trường chạy Claude Code độc lập, cho phép điều khiển từ xa qua SSH hoặc ứng dụng Claude trên điện thoại. Phương pháp này giúp bảo vệ dữ liệu nhạy cảm trên máy chính trong khi vẫn tận dụng được năng lực của công cụ.

## Nguồn (5)
- [[2026-07-20_radar_Can_an_Apple_lawsuit_derail_Op|Can an Apple lawsuit derail OpenAI’s hardware plans?]] · [link](https://techcrunch.com/2026/07/19/can-an-apple-lawsuit-derail-openais-hardware-plans/) · 📅 Sun, 19 Jul 2026 19:24:45 +0000
- [[2026-07-18_radar_Setting_up_your_spare_Mac_for_|Setting up your spare Mac for Claude Code to control, a step-by-step guide]] · [link](https://ykdojo.github.io/claude-controls-mac/) · 📅 Sat, 18 Jul 2026 16:12:08 +0000
- [[2026-07-17_radar_Kaiser_nurses_say_AI_workplace|Kaiser nurses say AI, workplace surveillance are making their jobs, care worse]] · [link](https://localnewsmatters.org/2026/07/15/kaiser-nurses-say-ai-workplace-surveillance-are-making-their-jobs-and-patient-care-worse/) · 📅 Fri, 17 Jul 2026 22:26:30 +0000
- [[2026-07-17_radar_How_Apples_big_lawsuit_could_d|How Apple’s big lawsuit could disrupt OpenAI’s IPO plans]] · [link](https://techcrunch.com/video/how-apples-big-lawsuit-could-disrupt-openais-ipo-plans/) · 📅 Fri, 17 Jul 2026 17:45:46 +0000
- [[2026-07-17_radar_Patreon_stops_asking_AI_bots_n|Patreon stops asking AI bots not to scrape — and starts blocking them]] · [link](https://techcrunch.com/2026/07/17/patreon-stops-asking-ai-bots-not-to-scrape-and-starts-blocking-them/) · 📅 Fri, 17 Jul 2026 15:21:17 +0000

## Liên quan
- [[Radar — Tranh cãi pháp lý về trách nhiệm cảnh báo vi phạm an ninh của OpenAI]]