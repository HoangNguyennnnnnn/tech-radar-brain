---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-17'
---

# Công cụ và Nền tảng Lập trình & Tự động hóa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ và Nền tảng Lập trình & Tự động hóa]] · 15 nguồn · 🗓 2026-09-17

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tổng hợp tin công nghệ đã được tích hợp đầy đủ, đảm bảo giữ nguyên toàn bộ dữ liệu cũ, gộp các thông tin trùng lặp và bảo toàn các nguồn tham chiếu:

*   **NestJS (3)**: Là một framework Node.js tiến bộ, được xây dựng với TypeScript, nhằm mục đích cung cấp kiến trúc ứng dụng sẵn có để tạo ra các ứng dụng dễ kiểm thử, có khả năng mở rộng và dễ bảo trì.
*   **Hệ điều hành & [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá|Điều phối Agent]] (Agent OS & Orchestrator)**:
    *   **[[Radar — Hệ sinh thái và Framework phát triển AI Agent|OpenFang]] (5)**: Tự định vị là một "Agent Operating System" mã nguồn mở, tập trung vào các agent tự động hoạt động 24/7.
    *   **Agent-Native (54)**: Là một framework TypeScript để xây dựng các ứng dụng agentic với giao diện người dùng tích hợp.
    *   **Orca (47)**: Là một "AI Orchestrator" cho phép chạy nhiều agent lập trình song song.
    *   **Background Agents (44)**: Cung cấp một hệ thống coding agent chạy nền, có thể truy cập môi trường phát triển đầy đủ và tích hợp với nhiều nền tảng.
*   **Claude Code và hệ sinh thái liên quan (6, 17, 55, 56)**: Đang định hình lại cách các nhà phát triển tương tác với AI để viết mã, bao gồm các dự án liên quan như:
    *   **[[Radar — Khung phát triển & Kỹ năng cho AI Agent|Claude Skills]] (6)**: Cung cấp 67 kỹ năng chuyên biệt cho các nhà phát triển full-stack.
    *   **Agent Skills (37)**: Kho kỹ năng an toàn và đã được xác minh cho các agent lập trình chuyên nghiệp.
    *   **LibreChat (17)**: Bản sao ChatGPT nâng cao với các tính năng agentic.
    *   **Hyperresearch (56)**: Biến Claude Code thành một agent nghiên cứu sâu.
    *   **System Prompts Leaks (55)**: Cung cấp các prompt hệ thống bị rò rỉ từ các mô hình AI lớn.
*   **Công cụ hỗ trợ lập trình & Đánh giá mã nguồn**:
    *   **Atlas (10)**: Cung cấp hệ thống kiểm soát phiên bản cho các agent lập trình, theo dõi thay đổi và truy vấn chúng.
    *   **OpenCodeReview (40)**: Công cụ đánh giá mã nguồn AI, có khả năng tạo bình luận chi tiết ở cấp độ dòng mã, được phát triển dựa trên kinh nghiệm của [[Radar — Công nghệ tạo video ngắn bằng trí tuệ nhân tạo|Alibaba]].
*   **Bảo mật & Kiểm thử**:
    *   **[[Radar — Bảo mật AI & Kiểm thử Xâm nhập Tự động (AI Security, Red-Teaming & Pentesting)|PentAGI]] (48)**: Hệ thống [[AI Agent]] tự động cho các tác vụ kiểm thử thâm nhập (penetration testing).
*   **Phân tích & Tối ưu hóa AI**:
    *   **[[Radar — Hệ sinh thái AI Coding Agent và Công cụ hỗ trợ lập trình|AI Engineer Coach]] (34)**: Đọc nhật ký phiên [[Radar — Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD|AI cục bộ]] và biến chúng thành thông tin chi tiết có thể hành động, giúp phân tích việc sử dụng trợ lý AI.
*   **Trợ lý AI & Kỹ năng**:
    *   **Gemini Skills (52)**: Cung cấp các kỹ năng cho API [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], SDK và tương tác mô hình/agent.
    *   **ZeroClaw (30)**: Trợ lý AI cá nhân tự động, có thể triển khai ở bất kỳ đâu.
*   **Tích hợp hệ thống**:
    *   **Nango (26)**: Nền tảng mã nguồn mở để xây dựng tích hợp sản phẩm, hỗ trợ hơn 1000 API và hoạt động với mọi ngôn ngữ backend, công cụ lập trình AI và SDK agent.

## Nguồn (15)
- [[2026-09-17_radar_nestjsnest|nestjs/nest]] · [link](https://github.com/nestjs/nest)
- [[2026-09-17_radar_RightNow-AIopenfang|RightNow-AI/openfang]] · [link](https://github.com/RightNow-AI/openfang)
- [[2026-09-17_radar_Jeffallanclaude-skills|Jeffallan/claude-skills]] · [link](https://github.com/Jeffallan/claude-skills)
- [[2026-09-17_radar_pacifioatlas|pacifio/atlas]] · [link](https://github.com/pacifio/atlas)
- [[2026-09-16_radar_rlaopeoh-my-hermes|rlaope/oh-my-hermes]] · [link](https://github.com/rlaope/oh-my-hermes)
- [[2026-09-16_radar_danny-avilaLibreChat|danny-avila/LibreChat]] · [link](https://github.com/danny-avila/LibreChat)
- [[2026-09-16_radar_NangoHQnango|NangoHQ/nango]] · [link](https://github.com/NangoHQ/nango)
- [[2026-09-15_radar_zeroclaw-labszeroclaw|zeroclaw-labs/zeroclaw]] · [link](https://github.com/zeroclaw-labs/zeroclaw)
- [[2026-09-15_radar_microsoftAI-Engineering-Coach|microsoft/AI-Engineering-Coach]] · [link](https://github.com/microsoft/AI-Engineering-Coach)
- [[2026-09-15_radar_tech-leads-clubagent-skills|tech-leads-club/agent-skills]] · [link](https://github.com/tech-leads-club/agent-skills)
- [[2026-09-15_radar_alibabaopen-code-review|alibaba/open-code-review]] · [link](https://github.com/alibaba/open-code-review)
- [[2026-09-15_radar_ColeMurraybackground-agents|ColeMurray/background-agents]] · [link](https://github.com/ColeMurray/background-agents)
- [[2026-09-14_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-09-14_radar_vxcontrolpentagi|vxcontrol/pentagi]] · [link](https://github.com/vxcontrol/pentagi)
- [[2026-09-14_radar_google-geminigemini-skills|google-gemini/gemini-skills]] · [link](https://github.com/google-gemini/gemini-skills)

## Liên quan
- [[Radar — Công cụ và Nền tảng Lập trình & Phát triển Web]]