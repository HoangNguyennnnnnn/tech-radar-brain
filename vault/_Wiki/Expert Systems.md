---
source_count: 3
sources:
- 00_Inbox/2026-06-21_Artificial_Intelligence_Breaking_Away_fr.md
- '[[2026-06-21_Artificial_Intelligence_Breaking_Away_fr|2026-06-21 Artificial Intelligence
  Breaking Away fr]]'
- '[[Knowledge_base|Knowledge base]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Expert Systems

**Expert Systems** (Hệ Chuyên Gia) là một nhánh của Trí tuệ Nhân tạo được thiết kế để mô phỏng khả năng ra quyết định của một chuyên gia con người trong một lĩnh vực cụ thể, rõ ràng [1][2]. Khác với học máy hiện đại thường dựa trên xác suất và dữ liệu khổng lồ, hệ chuyên gia mang tính chất tất định, hoạt động dựa trên luật (rule-based) bằng cách sử dụng tri thức được lưu trữ và lập luận logic để giải quyết các bài toán phức tạp [3][4][5].

## Các Thành phần Cốt lõi
Hệ chuyên gia thường bao gồm các module chính làm việc cùng nhau [6][7]:
* **[[Knowledge base|Cơ sở tri thức]] ([[Knowledge base]]):** Là "bộ não" của hệ thống, chứa các sự kiện đặc thù của lĩnh vực, các quy tắc (thường là "Nếu-Thì") và các kinh nghiệm thực tế (heuristics) [6][8][7]. 
* **Động cơ suy luận (Inference Engine):** Là bộ phận áp dụng các quy tắc logic vào [[Knowledge base|cơ sở tri thức]] để rút ra kết luận. Thường sử dụng **Suy luận tiến (forward chaining)** (từ sự kiện suy ra mục tiêu) hoặc **Suy luận lùi (backward chaining)** (từ mục tiêu lùi về tìm kiếm sự kiện hỗ trợ) [9][8].
* **Giao diện người dùng (User Interface):** Nơi tương tác để nhập dữ liệu và nhận kết quả [10][11][7].
* **Khả năng diễn giải (Explanation Facility):** Tính năng cho phép hệ thống giải thích lý do tại sao nó đưa ra kết luận hoặc đề xuất đó, giúp tăng cường độ tin cậy [12][7].

## Lịch sử
Hệ chuyên gia xuất hiện vào những năm **1970** tại các viện nghiên cứu như Đại học Stanford và cực thịnh trong những năm 1980 [3][7][13]. Một số hệ thống kinh điển:
* **MYCIN:** Dùng để chẩn đoán nhiễm khuẩn máu và đề xuất kháng sinh [6][12].
* **DENDRAL:** Hệ thống sơ khai dùng để xác định cấu trúc hóa học [12][14].

## Ưu điểm và Hạn chế

| Ưu điểm | Hạn chế |
| :--- | :--- |
| **Tính nhất quán:** Quyết định khách quan, không mệt mỏi hay bị cảm xúc chi phối [17][18]. | **Thiếu ý thức chung:** Không thể suy luận bên ngoài phạm vi được lập trình [19]. |
| **Khả năng tiếp cận:** Mang kiến thức chuyên môn cao đến với người không chuyên [6][2]. | **Bảo trì:** Yêu cầu cập nhật tốn thời gian và phải trích xuất lại tri thức liên tục [9][13]. |
| **Hiệu suất:** Xử lý truy vấn phức tạp nhanh hơn con người [18][20]. | **Cứng nhắc:** Thiếu linh hoạt trước các vấn đề nằm ngoài tập luật [13][19]. |

## Ứng dụng
Hệ chuyên gia được dùng phổ biến trong:
* **Y tế:** Lập kế hoạch điều trị và chẩn đoán y khoa [6][22].
* **Tài chính:** Đánh giá rủi ro, phê duyệt khoản vay [9][20].
* **Kỹ thuật/Sản xuất:** Xử lý sự cố, tối ưu hóa và thiết kế hệ thống [6][9].

---
**Nguồn tham khảo:**
- [1] [GeeksforGeeks](https://www.geeksforgeeks.org/)
- [2] [Acte.in](https://www.acte.in/)
- [3] [Stanford University](https://www.stanford.edu/)
- [5] [Wikipedia](https://en.wikipedia.org/wiki/Expert_system)
- [9] [EBSCO](https://www.ebsco.com/)
- [12] [TechVidvan](https://techvidvan.com/)
- [20] [Analytics Vidhya](https://www.analyticsvidhya.com/)

## Liên quan
- [[Symbolic Artificial Intelligence]]
- [[Học tăng cường]]
- [[Công nghệ Tạo sinh]]
- [[Multimodal AI]]
- [[An toàn AI]]
- [[Thị giác Máy tính]]
- [[AI Agent]]
- [[Enterprise AI]]
- [[Machine Learning]]
- [[Probabilistic Models]]


Expert Systems (Hệ chuyên gia) là các chương trình máy tính thuộc lĩnh vực [[Non-neural network artificial intelligence]] được thiết kế để mô phỏng khả năng ra quyết định và giải quyết vấn đề của một chuyên gia con người trong một lĩnh vực chuyên biệt.

== Đặc điểm và Cơ chế hoạt động ==
* Sử dụng hệ thống các quy luật dạng "nếu - thì" (if-then rules) do con người xây dựng để xác định cách máy tính phản hồi các đầu vào khác nhau.
* Dựa trên lập luận dựa trên luật (rule-based reasoning) và kỹ thuật biểu diễn tri thức (Knowledge Representation) để cung cấp các giải pháp chính xác và có thể giải thích được cho các bài toán phức tạp.
* Không sử dụng [[Kiến trúc Transformer]] hay mạng nơ-ron nhân tạo.

== Ứng dụng ==
Expert Systems được ứng dụng rộng rãi trong các lĩnh vực đòi hỏi độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]] và chuyên môn sâu như y tế, tài chính, và kỹ thuật.


- **Type**: Historical AI / System Architecture
- **Summary**: Hệ chuyên gia là các hệ thống dựa trên tri thức tiên phong sử dụng thuật ngữ cơ sở tri thức trong lĩnh vực trí tuệ nhân tạo biểu tượng.


type: concept
summary: Expert systems represent the earliest form of knowledge-based systems designed to emulate human expertise.