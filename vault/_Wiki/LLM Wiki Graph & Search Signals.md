---
source_count: 1
sources:
- '[[2026-06-21_httpsrawgithubusercontentcomnashsullm_wi|2026-06-21 httpsrawgithubusercontentcomnashsullm
  wi]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Đặc tả thuật toán về trọng số liên kết đồ thị, chỉ số kết dính cụm và điểm thưởng tìm kiếm trong hệ thống LLM Wiki."
aliases: ["Tín hiệu Đồ thị LLM Wiki", "Search Signals LLM Wiki"]
---

# LLM Wiki Graph & Search Signals

- **Type**: algorithm-spec
- **Aliases**: `Tín hiệu Đồ thị LLM Wiki`, `Search Signals LLM Wiki`, `Cohesion Scoring`
- Tóm tắt: Chi tiết về trọng số liên kết đồ thị, các chỉ số kết dính cụm, điểm thưởng tìm kiếm và cấu hình cửa sổ ngữ cảnh trong LLM Wiki Graph & Search Signals.

## Trọng số Liên kết và Tín hiệu Đồ thị

LLM Wiki Graph & Search Signals định nghĩa hệ thống đánh trọng số [[Knowledge Graph|đồ thị tri thức]] dựa trên các liên kết thực tế giữa các [[Knowledge base|trang wiki]]. Cụ thể, các liên kết trực tiếp giữa các trang thông qua [[Wiki layer (LLM Wiki)|wikilinks]] có trọng số cơ sở là 3.0 (`weight of 3.0`). Các trang chia sẻ chung một nguồn gốc thô thông qua trường frontmatter sources ([[Raw sources]]) nhận được trọng số liên kết là 4.0 (`weight of 4.0`). 

Đối với phương pháp Adamic-Adar signal, các trang chia sẻ láng giềng chung được điều chỉnh trọng số dựa trên bậc của láng giềng với giá trị là 1.5 (`weight of 1.5`). Thêm vào đó, Type affinity signal cung cấp điểm thưởng cho các trang có cùng kiểu loại ([[Learning Layers (LLM Wiki)|page type]]) với giá trị là 1.0 (`weight of 1.0`).

| Loại Tín hiệu Đồ thị | Mô tả Đặc trưng | Trọng số ($\mathrm{Weight}$) |
| :--- | :--- | :--- |
| **Source Overlap** | Chia sẻ chung nguồn thô qua frontmatter | $4.0$ |
| **Direct Link** | Liên kết trực tiếp qua cú pháp [[Wiki layer (LLM Wiki)|wikilinks]] | $3.0$ |
| **Adamic-Adar** | Chia sẻ láng giềng có trọng số theo bậc | $1.5$ |
| **Type Affinity** | Phần thưởng bổ sung cho cùng kiểu trang | $1.0$ |

## Phân tích Cụm và Tiêu chuẩn Trực quan hóa

Độ kết dính của các cụm thông tin được kiểm soát thông qua cơ chế Cohesion scoring. Các cụm có điểm kết dính thấp dưới ngưỡng 0.15 (`below 0.15`) sẽ được gắn nhãn cảnh báo. Những cụm thưa thớt (Sparse communities) có điểm kết dính dưới 0.15 và bao gồm từ 3 trang trở lên. Trong khi đó, các trang cô lập (Isolated pages) được xác định khi có bậc liên kết bằng 1 hoặc nhỏ hơn ($\le 1$).

Để trực quan hóa cấu trúc đồ thị, bảng màu bao gồm 12 màu khác nhau (`12-color palette`) được sử dụng nhằm tạo ra sự phân tách thị giác rõ ràng giữa các cụm tri thức.

## Tối ưu hóa Tìm kiếm và Quản lý Ngữ cảnh

Trong giai đoạn tìm kiếm từ vựng pha 1 (Phase 1 tokenized search), hệ thống tích hợp điểm thưởng khớp tiêu đề (Title match bonus) với giá trị 10 điểm (`10 score points`). Nhờ bật tính năng Vector search benchmark, hiệu suất thu hồi tổng thể ([[Retrieval & Search Performance Metrics]]) đã cải thiện đáng kể từ 58.2% lên 71.4%.

Trong pha 3 quản lý ngân sách (Phase 3 budget control), hệ thống cung cấp cửa sổ ngữ cảnh có thể cấu hình linh hoạt (Context window) dao động từ 4K đến 1M token (`ranging from 4K to 1M tokens`), đi kèm với thanh trượt điều chỉnh tương ứng (Context Window slider). Tỷ lệ phân bổ tài nguyên tuân theo cơ chế phân bổ tỷ lệ (Proportional allocation / Context window split) như sau:

| Thành phần Phân bổ | Tỷ lệ Phần trăm (%) |
| :--- | :--- |
| **Trang Wiki** | $60\%$ |
| **Lịch sử Trò chuyện** | $20\%$ |
| **Hệ thống (System Prompt)** | $15\%$ |
| **Chỉ mục (Index)** | $5\%$ |

Bên cạnh đó, giới hạn độ sâu lịch sử mặc định (Configurable history depth) được cấu hình là 10 tin nhắn (`limit for messages sent as context is 10`). Để đảm bảo tính tương thích đa nền tảng trên hơn 22 tệp (`across 22+ files`), cơ chế chuẩn hóa đường dẫn (Path normalization) thực hiện việc chuyển đổi các dấu gạch chéo ngược (`\`) thành dấu gạch chéo xuôi (`/`). Cuối cùng, hệ thống hỗ trợ cơ chế dự phòng ký tự Unicode (Unicode fallback) cung cấp hơn 100 ánh xạ ký hiệu (`100 plus symbol mappings`) cho ký hiệu nội dòng đơn giản nằm ngoài các khối toán học LaTeX.

## Liên quan
- [[Semantic Search]]
- [[Knowledge Graph]]
- [[Công cụ và Thực thi LLM Wiki]]
- [[Open-Source LLM Wiki Implementations and Guides]]
- [[Hệ thống Ngữ cảnh, Truy vấn và Tiện ích Mở rộng trong LLM Wiki]]