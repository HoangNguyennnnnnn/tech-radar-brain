---
aliases:
- Platonic Representation Hypothesis
- PRH
- biểu diễn Platonic
source_count: 2
sources:
- 2026-12-18_arxiv_261039302_Proving_and_Improving_the_Plat
- 2026-12-18_arxiv_261116182_Same-State_Pairs_Make_One_JEPA
status: draft
summary: Giả thuyết (Huh et al., ICML 2024) rằng mô hình khác modality hội tụ về cùng
  biểu diễn thế giới khi lớn lên; bản định lý cho JEPA và phản biện của nó
tags:
- type/concept
type: concept
updated: '2026-12-18'
---

# Giả thuyết biểu diễn Platonic (PRH)

**Phát biểu** (Huh, Cheung, Wang, Isola — ICML 2024): biểu diễn của các mô hình học sâu, kể cả khác modality (thị giác, ngôn ngữ), ngày càng giống nhau khi mô hình và dữ liệu lớn lên — như cùng tiến về một "biểu diễn Platonic" của thế giới. Lập luận gốc dựa trên một learner tương phản lý tưởng có kernel hội tụ về pointwise mutual information của các sự kiện cùng xảy ra; benchmark gốc là WIT-1024 với mutual 10-NN.

Tiền thân: word [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] huấn luyện riêng trên các ngôn ngữ khác nhau liên hệ bằng một ánh xạ tuyến tính, thậm chí một phép xoay tìm được không cần cặp dịch nào — đủ để dịch từ rồi dịch câu không cần dữ liệu song song.

## Hai bài 2026 về trạng thái lý thuyết
| | Lập trường | Điểm chính |
|---|---|---|
| [[Định lý biểu diễn Platonic (Balestriero & LeCun)]] ([[Định lý biểu diễn Platonic (Balestriero & LeCun)|arXiv 2610.39302]]) | Biến PRH thành định lý cho JEPA | JEPA huấn luyện riêng, cặp dương nối cùng trạng thái thế giới → cùng biểu diễn tới một phép xoay; đòn bẩy là **chọn view dương**, không chỉ quy mô ([[Good-view và bad-view JEPA]]); 109M text JEPA vượt LLM tới 72B trên benchmark của PRH |
| [[Phản biện cặp cùng trạng thái cho định lý biểu diễn Platonic]] ([[Phản biện cặp cùng trạng thái cho định lý biểu diễn Platonic|arXiv 2611.16182]]) | Định lý rỗng trong chính mô hình lý tưởng của nó | Cặp cùng trạng thái làm kernel thành ma trận đơn vị → không có khe phổ, nghiệm không duy nhất; thí nghiệm nằm ngoài tiền đề; chỉ không gian con là xác định được, phép xoay là gauge |

## Đọc khách quan hai bài
- Hai bên **đồng ý** về thực nghiệm có kiểm soát: cùng dữ liệu và encoder, good view căn chỉnh tốt hơn bad view và next-token prediction.
- Hai bên **khác nhau** ở việc thứ tự đó có chứng minh "hội tụ tới một phép xoay" hay không. Phản biện cho rằng con số căn chỉnh cao qua phép xoay fit được có thể chỉ phản ánh chung không gian con.
- Các hướng liên quan khác được nhắc trong phản biện: near-identifiability, cấu trúc lattice ("From Plato to Aristotle"), hình học dịch chuyển, "structure over geometry", căn chỉnh nhiều chiều.

## Liên quan
- [[Định lý biểu diễn Platonic (Balestriero & LeCun)]] · [[Good-view và bad-view JEPA]] · [[Phản biện cặp cùng trạng thái cho định lý biểu diễn Platonic]]