---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-10-19
---

# AI Chuyên sâu: RAG Đồ thị, An ninh Mạng, Tái tạo 3D & Khoa học — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI Chuyên sâu- RAG Đồ thị, An ninh Mạng, Tái tạo 3D & Khoa học]] · 4 nguồn · 🗓 2026-10-19

## Tổng hợp đầy đủ

Các mô hình AI chuyên biệt đang mở rộng phạm vi ứng dụng sang các lĩnh vực kỹ thuật phức tạp:

- **EdgeQuake (Bài 22):** Khung GraphRAG hiệu năng cao viết bằng Rust dựa trên cảm hứng từ LightRag. EdgeQuake phân tích tài liệu và biến chúng thành đồ thị tri thức thay vì chỉ tìm kiếm các đoạn văn bản tương đồng (chunks). Hệ thống đóng gói thành một file nhị phân duy nhất kết hợp với PostgreSQL, hỗ trợ kết nối linh hoạt các mô hình cục bộ (Ollama, LM Studio, llama.cpp) hoặc cloud API.
- **Decepticon (Bài 42):** AI Red Team Agent tự động dành cho kiểm thử an ninh mạng. Decepticon vận hành các chiến dịch đánh giá an toàn thông tin tự động trực tiếp từ trình duyệt hoặc giao diện dòng lệnh CLI. Hệ thống tích hợp các công cụ chuyên dụng như BloodHound CE, Sliver C2, Ghidra MCP và chạy trong môi trường sandbox an toàn bằng Docker.
- **LingBot-Map (Bài 50):** Mô hình nền tảng 3D dạng feed-forward dành cho tái tạo không gian 3D theo thời gian thực (streaming 3D reconstruction). Kiến trúc [[Radar — Thị giác Máy tính và Tái tạo Không gian 3D|Geometric Context Transformer]] hợp nhất định vị tọa độ và bộ nhớ quỹ đạo, cho phép suy luận ổn định ở tốc độ ~20 FPS trên độ phân giải 518×378 cho các chuỗi video dài vượt quá 10.000 khung hình. Dự án đạt đề cử Best Paper Award tại ECCV 2026.
- **V3R1T4S (Bài 6):** Nền tảng huy động tài nguyên token nhàn rỗi từ các AI Agent để giải quyết các bài toán khoa học chưa có lời giải. Dự án đã ứng dụng agent để phá giải 2 thử thách máy mã hóa, cải thiện giới hạn dưới của bài toán Lehmer's totient (từ 10²⁶ lên 10⁵⁰) và tìm ra phương án nhân ma trận với số lượng phép tính ít hơn các danh mục công khai hiện có.

---

## Nguồn (4)
- [[2026-10-18_radar_elder-pliniusV3R1T4S|elder-plinius/V3R1T4S]] · [link](https://github.com/elder-plinius/V3R1T4S)
- [[2026-10-15_radar_raphaelmansuyedgequake|raphaelmansuy/edgequake]] · [link](https://github.com/raphaelmansuy/edgequake)
- [[2026-10-12_radar_BitterSecurityDecepticon|BitterSecurity/Decepticon]] · [link](https://github.com/BitterSecurity/Decepticon)
- [[2026-10-11_radar_Robbyantlingbot-map|Robbyant/lingbot-map]] · [link](https://github.com/Robbyant/lingbot-map)