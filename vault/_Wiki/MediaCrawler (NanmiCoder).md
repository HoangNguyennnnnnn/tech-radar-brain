---
source_count: 0
sources: []
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# MediaCrawler (NanmiCoder)

> Công cụ thu thập dữ liệu mạng xã hội đa nền tảng (Python). Điểm hay nhất: **không reverse-engineer thuật toán ký request** mà chạy chính JS của trang trong một trình duyệt đã đăng nhập để lấy tham số đã ký → ý tưởng đáng mượn cho khâu enrich của Tech Radar.

## MediaCrawler là gì
Mã nguồn mở thu thập thông tin công khai từ 7 nền tảng TQ: Xiaohongshu (小红书), Douyin, Kuaishou, Bilibili, Weibo, Baidu Tieba, Zhihu. Mỗi nền tảng hỗ trợ: tìm theo từ khoá, lấy theo post ID, crawl trang creator, lấy comment lồng nhau, cache trạng thái đăng nhập.

## Cách tiếp cận kỹ thuật cốt lõi (phần đáng học)
- **Không giải mã [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] ký** (vd chữ ký `x-s` của Xiaohongshu). Thay vào đó **giữ một browser context đã đăng nhập** (Playwright) rồi **gọi biểu thức JS ngay trong trang** để trang tự sinh tham số đã ký → request đi qua được mà không phải bẻ khoá mã hoá.
- **CDP Mode (mặc định)**: nối tới **Chrome thật đang chạy** (≥ v144) qua remote debugging `127.0.0.1:9222`, **tái dùng session + cookie sẵn có** của người dùng → ít bị nhận diện bot hơn so với headless.
- **Standard Playwright Mode**: tự động hoá trình duyệt do Playwright cài (`playwright install`).
- Chống nhận diện: dùng Chrome thật (có extension, ngữ cảnh duyệt thật), xác nhận hộp thoại trong 60s, IP proxy pool để phân tán request; bản Pro có breakpoint-resume.

## Tính năng & kiến trúc
- Chế độ crawl: theo từ khoá · theo post ID · theo creator · comment lồng nhau.
- Tài khoản: đăng nhập QR/điện thoại, cache phiên; bản Pro có multi-account pool + IP proxy pool.
- Lưu trữ: CSV / JSON / JSONL / Excel / SQLite / MySQL.
- **WebUI (FastAPI, cổng 8080)**: cấu hình tham số, log thời gian thực, xem trước dữ liệu — không cần CLI.
- Bản Pro: tích hợp **[[AI Agent]]** (OpenClaw/Claude Code/Cursor) để tự động điều phối crawl.

## Tech stack
Python 3.11+ · **uv** (khuyến nghị) · **Playwright** · Node.js ≥16 (ký cho Douyin/Zhihu) · **FastAPI + Uvicorn** (WebUI) · async.
→ Trùng nhiều lựa chọn với hệ mình (Python 3.11 + uv + async): xác nhận stack mình đi đúng hướng.

## 💡 Điểm hay áp dụng vào hệ thống của mình
1. **Fetcher qua CDP/Playwright cho khâu enrich** *(giá trị cao nhất)* — `sb radar enrich` đang dùng `urllib` stdlib nên dính **403** ở economist.com, swiftpackageindex, một phần TechCrunch/HF. Mượn CDP mode: thêm fetcher **tuỳ chọn** nối tới Chrome thật của user (`--cdp`, cổng 9222) để lấy nội dung bài mà bot thường bị chặn — **dùng chính phiên đăng nhập hợp pháp của user**, không nhập credential thủ công. Giải đúng bài "Tech Radar vài trang không crawl đủ".
2. **WebUI bảng điều khiển** — FastAPI nhỏ để xem chủ đề nổi cộm, bấm chạy crawl, xem log thời gian thực; thay cho chạy CLI/Action thuần. Ưu tiên trung bình.
3. **AI-agent điều phối crawl** — bản Pro để agent tự quyết crawl gì. Mình đã có AI gom note; bước tiếp: agent đọc "khoảng trống" trong bảng nổi cộm → tự chọn từ khoá/nguồn để crawl bù.
4. **Cache trạng thái phiên** — lưu session trình duyệt để tái dùng (đỡ đăng nhập lại) nếu sau này cần nguồn cần auth.
5. **Tách Node.js cho phần ký** — kiến trúc gọi Node làm "signer" rời: gợi ý pattern tách phần phụ thuộc nặng/đặc thù khỏi lõi Python.

## ✅ Đã áp dụng vào hệ thống (2026-06-25)
Lấy phần crawl-engineering **hợp pháp + chạy được trên GitHub Action** (bỏ CDP-nối-Chrome-local vì CI headless, không có phiên đăng nhập của user):
- **Retry + backoff** trong `capture._fetch_url`: thử lại lỗi TẠM (timeout/5xx/429) có lùi dần + jitter; KHÔNG retry lỗi vĩnh viễn (403/404) — bền bỉ hơn, đỡ phiền server.
- **Tải feed song song** (`radar.crawl --concurrency 5`): mỗi feed 1 domain → nhanh mà vẫn lịch sự; feed lỗi không chặn feed khác.
- **Giãn cách lịch sự khi enrich** (`radar.enrich --sleep 0.5`): nghỉ ngẫu nhiên giữa các lần fetch (đúng tinh thần `CRAWLER_MAX_SLEEP_SEC=2`, `MAX_CONCURRENCY_NUM=1` của họ) → giảm bị rate-limit/chặn.
- **Word-cloud bản chữ → phân tích ĐỊNH LƯỢNG** (`radar.term_trends` / `sb radar terms`): học từ tính năng phân tích DUY NHẤT của họ (comment word cloud / 词云). Đếm tần suất từ khoá + cụm-2-từ trong tiêu đề tin → thấy nhanh thuật ngữ/sản phẩm đang nổi (vd Reasoning, Agents, [[Multimodal AI|multimodal]]), nhúng vào 'Bảng tin nổi cộm' để bổ trợ tổng hợp ĐỊNH TÍNH của [[Large Language Model|LLM]]. **Lưu ý**: [[MediaCrawler]] chỉ là công cụ THU THẬP — phần phân tích của họ rất mỏng; hệ mình đã làm nhiều hơn (LLM 2 lớp, decay, [[Thuật toán — Hybrid Search|hybrid search]], dreaming).

Chưa làm (cân nhắc sau): headless Playwright fallback cho trang 403/JS nặng (thêm `--extra browser` + bước `playwright install` trong Action — nặng CI, hiệu quả không chắc với anti-bot); WebUI dashboard; agent tự chọn từ khoá crawl bù khoảng trống.

## ⚠️ Lưu ý pháp lý
[[MediaCrawler]] **scrape** nền tảng MXH (rủi ro ToS/pháp lý). Tech Radar cố ý chỉ dùng **RSS công khai ($0, hợp pháp)**. Khi mượn ý tưởng browser-automation: chỉ fetch **trang công khai user có quyền truy cập hợp pháp**, tôn trọng robots/ToS — giữ nguyên lập trường hợp pháp của hệ mình.

## Nguồn
- [[2026-06-25_GitHub_-_NanmiCoderMediaCrawler_小红书笔记_评论|MediaCrawler — GitHub README]] · [github.com/NanmiCoder/MediaCrawler](https://github.com/NanmiCoder/MediaCrawler)

## Liên quan
- [[MediaCrawler]]