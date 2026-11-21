---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-07
---

# Thư viện Kỹ năng (Agent Skills) và Tối ưu hóa cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thư viện Kỹ năng (Agent Skills) và Tối ưu hóa cho AI Agent]] · 9 nguồn · 🗓 2026-09-07

## Tổng hợp đầy đủ

- **Quản lý và Đồng bộ Kỹ năng**:
  - **Skills Hub** (bài 46) là ứng dụng desktop xây dựng bằng Tauri + React giúp cài đặt, sắp xếp và đồng bộ hóa các kỹ năng của agent vào thư mục toàn cục của các công cụ như Claude Code, Codex, Cursor, OpenCode theo nguyên tắc "cài một lần, đồng bộ mọi nơi".
  - **HumanLayer Skills** (bài 36) cung cấp các kỹ năng chuyên dụng cho Claude Code như `improve-claude-md` (tối ưu hóa file hướng dẫn CLAUDE.md), `narrow-react-prop-types` (thu hẹp prop types trong React), và `design-control-loop` (thiết kế vòng lặp kiểm soát agent).
  - **Agent Skills của Addy Osmani** (bài 45) đóng gói các quy trình kỹ thuật chuẩn của kỹ sư cấp cao thành 9 lệnh gạch chéo (như `/spec`, `/plan`, `/build`, `/test`, `/review`, `/ship`) để agent tuân thủ nhất quán qua từng giai đoạn phát triển.
- **Bộ kỹ năng chuyên ngành**:
  - **[[Radar — Thư viện Kỹ năng (Agent Skills) và Tối ưu hóa cho AI Agent|Everything Claude Code]]** (bài 16) là bộ sưu tập cấu hình, kỹ năng, lệnh và hook được tối ưu hóa cho Claude Code (đạt giải hackathon của Anthropic), tập trung vào tối ưu hóa token, duy trì bộ nhớ và tự động trích xuất mẫu session thành kỹ năng tái sử dụng.
  - **[[Radar — Thư viện Kỹ năng (Agent Skills) và Tối ưu hóa cho AI Agent|Text-to-CAD]]** (bài 24) cung cấp thư viện kỹ năng cho agent trong lĩnh vực CAD, CAE và CAM, cho phép tạo, kiểm tra, tìm kiếm linh kiện STEP, vẽ DXF 2D và viết file cấu trúc robot URDF/SRDF từ mô tả tự nhiên hoặc hình ảnh.
  - **MathModelAgent** (bài 23) là agent chuyên biệt cho toán mô hình, tự động phân tích đề bài, viết mã (qua local/cloud interpreter), sửa lỗi và xuất ra bài báo cáo hoàn chỉnh đạt chuẩn nộp bài thi.
  - **GEO-first SEO** (bài 55) là kỹ năng tối ưu hóa công cụ tìm kiếm thế hệ mới (Generative Engine Optimization) dành cho Claude Code, giúp tối ưu hóa website để hiển thị tốt trên các công cụ tìm kiếm bằng AI (ChatGPT, Claude, Perplexity, Gemini) thông qua việc chấm điểm trích dẫn và phân tích crawler.
- **Tích hợp dịch vụ lớn**:
  - **Google Skills** (bài 25) cung cấp các kỹ năng chính thức để agent tương tác với Google Cloud, bao gồm thiết lập kiến trúc giải pháp, phân tích dữ liệu chéo đám mây, tìm kiếm lai (hybrid search) bằng AlloyDB và quản lý vòng đời mô hình trên GKE.
  - **NotebookLM-py** (bài 58) cung cấp thư viện Python và kỹ năng agent không chính thức để truy cập lập trình vào các tính năng của Google Gemini Notebook (tên mới của NotebookLM), cho phép agent tương tác sâu với tài liệu học tập.

---

## Nguồn (9)
- [[2026-09-07_radar_WorldFlowAIeverything-claude-c|WorldFlowAI/everything-claude-code]] · [link](https://github.com/WorldFlowAI/everything-claude-code)
- [[2026-09-06_radar_jihe520MathModelAgent|jihe520/MathModelAgent]] · [link](https://github.com/jihe520/MathModelAgent)
- [[2026-09-06_radar_earthtojaketext-to-cad|earthtojake/text-to-cad]] · [link](https://github.com/earthtojake/text-to-cad)
- [[2026-09-06_radar_googleskills|google/skills]] · [link](https://github.com/google/skills)
- [[2026-09-06_radar_humanlayerskills|humanlayer/skills]] · [link](https://github.com/humanlayer/skills)
- [[2026-09-05_radar_addyosmaniagent-skills|addyosmani/agent-skills]] · [link](https://github.com/addyosmani/agent-skills)
- [[2026-09-05_radar_qufei1993skills-hub|qufei1993/skills-hub]] · [link](https://github.com/qufei1993/skills-hub)
- [[2026-09-04_radar_zubair-trabzadageo-seo-claude|zubair-trabzada/geo-seo-claude]] · [link](https://github.com/zubair-trabzada/geo-seo-claude)
- [[2026-09-04_radar_teng-linnotebooklm-py|teng-lin/notebooklm-py]] · [link](https://github.com/teng-lin/notebooklm-py)