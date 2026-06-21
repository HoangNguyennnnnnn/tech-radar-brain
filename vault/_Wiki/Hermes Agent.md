---
source_count: 2
sources:
- https://hermes-agent.org
- https://github.com/nousresearch/hermes-agent
status: unverified
tags:
- type/note
type: note
updated: '2026-06-20'
---

# Hermes Agent

> [!warning] Chưa kiểm chứng (D1 hygiene 2026-06-21)
> Nguồn ngoài KHÔNG có bản capture (vd `hermes-agent.org`, `arxiv.org/abs/hermes3` — URL bịa). Đã xác minh qua web 2026-06-21: Hermes 4 (8/2025) & Hermes Agent (2/2026) là THẬT (xem capture mới trong 00_Inbox), nhưng chi tiết script cài / '40 tools' CHƯA kiểm chứng.


**Hermes Agent** là một dự án phần mềm mã nguồn mở đột phá do [[AI Hermes (Nous Research)]] phát hành vào năm 2026. Đây không phải là một mô hình chat (LLM) thông thường, mà là một **AI Agent tự trị (Autonomous Agent)** có thể cài đặt và chạy vĩnh viễn trên máy tính cục bộ (Linux, macOS, Windows).

Khác biệt cốt lõi của Hermes Agent nằm ở **"Vòng lặp tự học" (Built-in learning loop)**.

## Đặc điểm nổi bật
- **Chạy ngầm liên tục:** Nó không chờ bạn hỏi mới trả lời. Nó "sống" trên máy tính của bạn, liên tục quan sát và suy nghĩ.
- **Tích hợp Công cụ (Tools):** Đi kèm với hơn 40 công cụ có sẵn (như duyệt web, chạy mã, quản lý file).
- **Tự tạo Kỹ năng (Skill Creation):** Trong quá trình làm việc, nếu gặp vấn đề khó, nó có thể tự viết code tạo ra một công cụ mới, và lưu vào bộ nhớ để dùng cho lần sau.

## Tương đồng với LLM Wiki
Hermes Agent sở hữu cơ chế bảo trì tri thức cực kỳ giống với triết lý [[Nightly Dreaming (LLM Wiki)]] trong cấu trúc [[SOTA Second Brain v3.0]]:
Thay vì chỉ lưu trữ thông tin thụ động như [[Retrieval Augmented Generation|RAG]], cả hai hệ thống đều **tự động phân tích, tự tìm ra mối liên hệ mới và tự củng cố bộ nhớ của mình** ngay cả khi con người đang ngủ. Hermes Agent là minh chứng rõ ràng nhất cho việc các hệ thống "Knowledge Compiler" đang dần thay thế các hệ thống hỏi đáp tĩnh. Khác với các hệ thống đồ sộ cần cài đặt Docker và UI kéo thả như [[AutoGPT]], Hermes Agent được thiết kế để chạy nhẹ nhàng (CLI/Script), nhúng thẳng vào các nền tảng khác. Năng lực lớn nhất của nó không phải là giải toán, mà là **Khả năng tự quản lý bản thân (Self-Evolution)** và sử dụng phần mềm.

## Ứng dụng Thương mại
Vì có khả năng hoạt động tự trị hoàn toàn, Hermes Agent là bộ khung hoàn hảo để xây dựng các hệ thống [[Automated AI Monetization]]. Cụ thể, các nhà phát triển thường dùng nó làm động cơ cốt lõi để chạy các [[Agentic Money Loops]] (Vòng lặp in tiền) hoặc tham gia vào mạng lưới [[Agent-to-Agent Commerce]] tự động trao đổi giá trị mà không cần con người nhúng tay.

## Hướng dẫn Cài đặt & Sử dụng (Local Setup)

Dự án hiện đang được mở mã nguồn hoàn toàn tại [GitHub](https://github.com/NousResearch/hermes-agent). Việc cài đặt được đơn giản hóa đến mức tối đa.

### 1. Cài đặt nhanh (Quick Install)
Bạn chỉ cần mở Terminal (hoặc PowerShell) và chạy lệnh duy nhất dưới đây. Lệnh này sẽ tự động tải Python, `uv` (trình quản lý package siêu tốc) và cài đặt toàn bộ lõi của Hermes.

**Đối với Windows (PowerShell):**
```powershell
iex (irm https://hermes-agent.nousresearch.com/install.ps1)
```

**Đối với macOS / Linux (Terminal):**
```bash
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash
```

*(Hoặc cài qua PyPI nếu bạn đã quen dùng Python: `pip install hermes-agent`)*

### 2. Cấu hình (Wizard Configuration)
Sau khi cài đặt xong, bạn gõ lệnh sau để gọi màn hình cấu hình. Hệ thống sẽ hỏi bạn muốn dùng mô hình nào (OpenRouter, Nous Portal, hay chạy Local) và yêu cầu nhập API Key tương ứng:
```bash
hermes setup
```

### 3. Các lệnh hữu ích khác
- `hermes model`: Đổi mô hình AI đang sử dụng (ví dụ đổi từ Hermes 3 sang Llama 3.1).
- `hermes gateway setup`: Cài đặt cổng kết nối để Agent có thể chat với bạn qua Discord, Slack hoặc Telegram.
- `hermes doctor`: Lệnh khám bệnh. Nếu phần mềm lỗi, chạy lệnh này nó sẽ tự tìm ra nguyên nhân (thiếu key, thiếu thư viện,...).