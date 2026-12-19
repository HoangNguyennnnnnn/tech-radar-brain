---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-14'
---

# Bộ nhớ, Tìm kiếm & Trích xuất tri thức cho AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ nhớ, Tìm kiếm & Trích xuất tri thức cho AI]] · 6 nguồn · 🗓 2026-08-11

## Tổng hợp đầy đủ

- **Hindsight**: Hệ thống [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|bộ nhớ Agent]] vượt qua các hạn chế của RAG và đồ thị tri thức thông thường. Được kiểm chứng độc lập bởi Virginia Tech và The Washington Post, Hindsight cho phép tích hợp vào Agent hiện có chỉ với 2 dòng mã.
- **GBrain**: Được Garry Tan xây dựng để vận hành các Agent cá nhân ([[Radar — Trợ lý AI Cá nhân & Giao diện Web cho Agent|OpenClaw]]/Hermes). GBrain xử lý hàng trăm nghìn trang tài liệu, email, cuộc gọi, tự động hợp nhất bộ nhớ qua đêm và hỗ trợ phân quyền truy cập không rò rỉ dữ liệu giữa các thành viên.
- **Sourcebot**: Công cụ giúp con người và Agent hiểu cơ sở mã thông qua tìm kiếm nhanh, điều hướng cấp IDE (đi đến định nghĩa, tìm tham chiếu) và trả lời câu hỏi kèm trích dẫn.
- **Open Notebook**: Hỗ trợ hơn 18 nhà cung cấp mô hình (OpenAI, Anthropic, Ollama...), cho phép trò chuyện với ngữ cảnh tài liệu đa phương tiện ([[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]], video, âm thanh) và tạo [[Radar — Danh sách podcast AI đáng chú ý năm 2026|podcast]] chuyên nghiệp với nhiều giọng đọc.
- **LanceDB**: Nền tảng dữ liệu đa phương tiện xây dựng trên định dạng cột Lance, hỗ trợ tìm kiếm vector, tìm kiếm toàn văn và truy vấn SQL trên hàng tỷ vector với độ trễ mili-giây.
- **DeepTutor**: Hệ thống gia sư cá nhân hóa trọn đời cập nhật phiên bản v1.5.11, cải thiện khả năng gọi công cụ DSML, tích hợp Gemini [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|Embedding]] 2 và tối ưu hóa bộ nhớ đệm.

---

## Nguồn (6)
- [[2026-08-11_radar_sourcebot-devsourcebot|sourcebot-dev/sourcebot]] · [link](https://github.com/sourcebot-dev/sourcebot)
- [[2026-08-11_radar_garrytangbrain|garrytan/gbrain]] · [link](https://github.com/garrytan/gbrain)
- [[2026-08-11_radar_lfnovoopen-notebook|lfnovo/open-notebook]] · [link](https://github.com/lfnovo/open-notebook)
- [[2026-08-11_radar_HKUDSDeepTutor|HKUDS/DeepTutor]] · [link](https://github.com/HKUDS/DeepTutor)
- [[2026-08-09_radar_vectorize-iohindsight|vectorize-io/hindsight]] · [link](https://github.com/vectorize-io/hindsight)
- [[2026-08-09_radar_lancedblancedb|lancedb/lancedb]] · [link](https://github.com/lancedb/lancedb)

## Liên quan
- [[Radar — Bộ nhớ dài hạn và Hệ thống quản lý tri thức cho AI]]