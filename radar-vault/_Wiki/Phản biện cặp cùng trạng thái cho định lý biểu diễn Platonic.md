---
aliases:
- Same-State Pairs Make One JEPA Proof of the Platonic Representation Hypothesis Vacuous
- arXiv 2611.16182
- gauge ledger
source_count: 1
sources:
- 2026-12-18_arxiv_261116182_Same-State_Pairs_Make_One_JEPA
status: draft
summary: 'Xin Li (arXiv 2611.16182): với cặp dương cùng trạng thái, kernel thành ma
  trận đơn vị nên định lý Platonic của Balestriero–LeCun rỗng; phép xoay chỉ là gauge'
tags:
- type/concept
type: concept
updated: '2026-12-18'
---

# Phản biện cặp cùng trạng thái cho định lý biểu diễn Platonic

Bài *"Same-State Pairs Make One JEPA Proof of the Platonic Representation Hypothesis Vacuous — A Correction and a Gauge Ledger"* — Xin Li (Shenzhen University of Advanced Technology), arXiv 2611.16182, 2026-11-12. Bình luận trực tiếp bản v1 của [[Định lý biểu diễn Platonic (Balestriero & LeCun)]]. Tác giả ghi có dùng trợ lý viết AI.

## Lập luận chính
- Trong mô hình lý tưởng của bài gốc, mỗi view **xác định** trạng thái thế giới (hiển thị đơn ánh). Khi đó "hai quan sát của một cảnh" là hai lần hiển thị của **cùng một trạng thái** (z = z′), nên kernel thế giới do cặp dương sinh ra là **ma trận đơn vị**.
- Với mục tiêu làm trắng cứng (hard-whitening) ở mức quần thể, số hạng dự đoán khi đó bằng 0 cho *mọi* hàm trạng thái đã căn giữa và làm trắng → mọi hàm như vậy đều là nghiệm tối ưu toàn cục; không có khe phổ.
- Hệ quả: khi d_z − 1 ≥ 2k (d_z = số trạng thái), hai nghiệm tối ưu có thể có phần dư sau phép xoay tốt nhất bằng **2k — mức tệ nhất có thể**. Ví dụ |Z| = 60, k = 8: tập nghiệm là đa tạp Stiefel 436 chiều, trong khi một quỹ đạo xoay chỉ 28 chiều; với k = 3 tính số cho phần dư 6,0000/6. Nên tiền đề "duy nhất tới phép xoay" **không thể thoả** khi k < d_z − 1 → định lý rỗng nội dung ở đó.
- Các thí nghiệm của bài gốc nằm **ngoài** tiền đề: caption chỉ thấy một phần ảnh (không đơn ánh), và bài gốc tự nói không thí nghiệm nào đáp ứng đúng giả thiết.

## Kết quả nào còn đứng
| Kết quả bài gốc | Trạng thái theo phản biện |
|---|---|
| Định lý 1 (chung biểu diễn tới một phép xoay) | tiền đề rỗng trong giới hạn cùng trạng thái; thí nghiệm rời tiền đề đơn ánh |
| Định lý 2 (cận theo độ khác kernel) | cần khe phổ — không có khi 1 ≤ k < d_z − 1 |
| Định lý 3 (nhiễu tốn căn chỉnh, cận dưới không cần khe) | **còn đứng**, nhưng ở ρ = 1 cận bằng 0 nên không chứng nhận được căn chỉnh của good view |
| Định lý 4, Mệnh đề 3(i) | cần khe; tầm thường ở k = d_z − 1 |
| Mệnh đề 2 (k cặp xác định phép xoay) | được tinh chỉnh (trường hợp hạng thiếu, phản xạ ở r = k − 1, chi phí nhiễu) |

## Điều gì mới thật sự xác định được
- Thứ xác định được là một **không gian con** (không gian riêng top-k của toán tử ghép cặp T_s — một đối tượng CCA, trị riêng là bình phương tương quan chính tắc), **không phải một hệ trục**. Phép xoay trong PRH là "gauge" của phép phân tích, không phải toạ độ khôi phục được của thế giới.
- Cần cố định hai gauge: liên tục (O(k), cần cặp đồng bộ — r = k cặp thì Procrustes xác định duy nhất; sai số O(σ√(k/m)) theo số cặp m) và rời rạc (hoán vị). Đồ thị ghép cặp có c thành phần liên thông thì vẫn dư O(k)^c — dữ liệu ghép cặp chỉ cố định khung *tương đối*, không bao giờ khung toàn cục.
- Nhiễu đồng nhất đã biết không giúp phá đối xứng; nhiễu dị phương sai đã biết hoặc ràng buộc không bất biến với phép xoay (như nón PSD) có thể giúp.

## Kết luận của phản biện
Định lý không áp dụng được cho thí nghiệm không có nghĩa thí nghiệm sai: thí nghiệm vẫn là bằng chứng cho **thứ tự chất lượng view** có kiểm soát (good > bad > next-token), nhưng không chứng minh hội tụ tới một phép xoay. Một con số căn chỉnh cao qua phép xoay fit được có thể chỉ phản ánh hai encoder chung một không gian con.

## Liên quan
- [[Định lý biểu diễn Platonic (Balestriero & LeCun)]] · [[Good-view và bad-view JEPA]] · [[Giả thuyết biểu diễn Platonic (PRH)]]
- Nguồn: [arXiv 2611.16182](https://arxiv.org/abs/2611.16182)