---
type: concept
aliases:
- ERCF
- Eye-ROI Context Fusion
- ERCF Method Paper (Full Specification)
summary: 'Kiến trúc gaze estimation ảnh đơn: backbone chung, ROI mắt đa mức, cross-attention
  điều kiện hoá theo ngữ cảnh khuôn mặt — trang tổng quan.'
tags:
- type/concept
sources:
- 2026-10-03_ERCF_Đặc_tả_phương_pháp_và_kế_hoạch_nghi
updated: '2026-10-03'
status: draft
source_count: 1
---

# ERCF (Eye-ROI Context Fusion)

**ERCF (Eye-ROI Context Fusion)** là kiến trúc ước lượng hướng nhìn từ ảnh khuôn mặt dùng **một backbone chung**: đọc ngữ cảnh toàn cục từ tầng sâu và đọc lại vùng mắt (ROI) trên các tầng sớm, rồi dùng ngữ cảnh khuôn mặt để điều kiện hoá việc tổng hợp đặc trưng mắt.

## Bộ trang này gồm gì

Đây là bản viết lại phương pháp ERCF ở mức đủ chi tiết, dễ hiểu và chặt chẽ để làm nền cho phần Method của paper và cho việc triển khai code, kèm kế hoạch nghiên cứu và cải tiến. Kế hoạch nghiên cứu ưu tiên những thí nghiệm xác định được ERCF cải thiện nhờ đâu, trước khi bổ sung module mới.

Nội dung được tách rõ thành ba loại:

- **Kiến trúc hiện tại:** những thành phần đã có trong draft ERCF.
- **Đặc tả đề xuất:** chi tiết cần bổ sung để phương pháp có thể triển khai và tái lập; phải đối chiếu với code trước khi đưa vào paper.
- **Cải tiến nghiên cứu:** các giả thuyết chưa được kiểm chứng, không được trình bày như kết quả đã đạt.

**Khuyến nghị chính:** giữ ERCF hiện tại làm baseline ổn định; ưu tiên cải tiến **hình học ROI và độ bền với sai lệch bbox**, trước khi thêm backbone lớn, nhiều tầng [[Attention Mechanism|attention]] hoặc cơ chế phức tạp.

**Mỗi ý chỉ nằm ở MỘT trang** — trang này giữ phần tổng quan; chi tiết ở các trang con:

| Phần | Trang |
|---|---|
| Backbone, đặc trưng đa mức, nhánh khuôn mặt (§5–6) | [[ERCF — Backbone đa mức và nhánh ngữ cảnh khuôn mặt]] |
| Xác định & chuẩn hoá bbox mắt (§7) | [[ERCF — Xác định và chuẩn hoá ROI mắt]] |
| ROIAlign đa mức, token mắt, positional encoding (§8–9) | [[ERCF — Trích xuất ROI đa mức và token mắt]] |
| Cross-attention có điều kiện (§10) | [[ERCF — Cross-attention điều kiện hoá theo khuôn mặt]] |
| Fusion, gaze head, loss, metric (§11.1–11.3, §12) | [[ERCF — Fusion, gaze head, hàm mất mát và metric]] |
| Huấn luyện & tiền xử lý (§13) | [[ERCF — Quy trình huấn luyện và tiền xử lý]] |
| Chẩn đoán, lộ trình, cấu hình ERCF-GR (§15, §26–27) | [[ERCF — Kế hoạch cải tiến và lộ trình]] |
| Cải tiến 1–4 (§16–19) | [[ERCF — Geometry-aware ROI tokens]] · [[ERCF — ROI jitter và huấn luyện bền vững]] · [[ERCF — Reliability-aware eye fusion]] · [[ERCF — Kiểm soát context conditioning]] |
| Hướng tạm hoãn (§20) | [[ERCF — Hướng nghiên cứu tạm hoãn]] |
| Thí nghiệm, protocol, phân tích lỗi, hiệu quả (§21–25) | [[ERCF — Thiết kế thí nghiệm và đánh giá]] |

## 1. Tổng quan và động cơ nghiên cứu

### 1.1. Bài toán

Ước lượng hướng nhìn từ ảnh là bài toán dự đoán hướng mà một người đang nhìn dựa trên thông tin thị giác của khuôn mặt.

Trong ERCF, đầu vào của mô hình gồm:

1. Một ảnh khuôn mặt.
2. Bounding box của mắt trái và mắt phải trên chính ảnh khuôn mặt đó.

Đầu ra là một vector hướng nhìn ba chiều.

Mục tiêu không phải tìm một điểm trên màn hình hay một vật thể trong cảnh, mà là dự đoán **hướng nhìn trong hệ tọa độ đã được quy định bởi dữ liệu**.

Đây là một phân biệt quan trọng: nếu ảnh và gaze label không cùng hệ tọa độ sau tiền xử lý, mô hình có thể được huấn luyện đúng về mặt code nhưng sai về mặt hình học.

### 1.2. Vì sao cần kết hợp khuôn mặt và mắt?

Thông tin khuôn mặt và thông tin mắt có vai trò bổ sung:

- **Khuôn mặt:** cung cấp ngữ cảnh về tư thế đầu, cấu trúc mặt, điều kiện chiếu sáng và trạng thái quan sát.
- **Vùng mắt:** cung cấp tín hiệu cục bộ liên quan tới vị trí tương đối của mống mắt, hình dạng mí mắt và trạng thái mở hoặc che khuất của mắt.

Chỉ sử dụng một vector toàn cục từ tầng cuối của backbone có thể làm giảm khả năng khai thác tín hiệu cục bộ ở mắt.

Ngược lại, chỉ sử dụng ảnh mắt có thể thiếu ngữ cảnh để diễn giải tín hiệu đó.

Ví dụ: một cấu hình hình ảnh mắt tương tự có thể xuất hiện dưới các tư thế đầu khác nhau, nhưng tương ứng với những hướng nhìn trong hệ tọa độ camera khác nhau.

### 1.3. Ý tưởng cốt lõi của ERCF

ERCF sử dụng **một backbone chung**, nhưng khai thác đầu ra của backbone theo hai đường:

- **Đường toàn cục:** tổng hợp đặc trưng tầng sâu thành biểu diễn khuôn mặt.
- **Đường cục bộ:** lấy đặc trưng ROI mắt từ các tầng có độ phân giải không gian cao hơn.

Sau đó, biểu diễn khuôn mặt được dùng để điều kiện hóa quá trình tổng hợp đặc trưng mắt.

Có thể hiểu đơn giản:

> Backbone phân tích khuôn mặt một lần. ERCF đọc lại vùng mắt trên các feature maps đã tạo ra, rồi dùng ngữ cảnh khuôn mặt để quyết định cách tổng hợp thông tin mắt.

**Giới hạn cần nói rõ:** ERCF không tái tạo chi tiết ảnh mắt đã mất khi resize ảnh. Nó khai thác các đặc trưng cục bộ còn được giữ trong những tầng sớm của backbone.

## 2. Định vị đóng góp trong tài liệu liên quan

Không nên định vị ERCF chỉ bằng câu “lần đầu dùng một backbone và ROI mắt”.

Một công trình liên quan trực tiếp là [MCGaze](https://www.alphaxiv.org/abs/2310.18131): phương pháp này đã trích xuất đặc trưng từ backbone chung, sử dụng ROIAlign trên các proposal vùng đầu–mặt–mắt và cập nhật các query để dự đoán gaze. Tuy nhiên, đây là kiến trúc dành cho video, có tương tác không gian–thời gian và cơ chế định vị vùng lặp. [ROI Features](https://www.alphaxiv.org/abs/2310.18131v3?page=2)

Ngoài ra, [DMAGaze](https://www.alphaxiv.org/abs/2504.11160) sử dụng encoder mặt và encoder mắt, kết hợp đặc trưng khuôn mặt, đặc trưng mắt cục bộ và đặc trưng head pose. [Feature Fusion](https://www.alphaxiv.org/abs/2504.11160v1?page=4)

Vì vậy, hướng định vị phù hợp hơn của ERCF là:

> **Một kiến trúc gaze estimation cho ảnh đơn, tái sử dụng ROI mắt đa mức từ backbone khuôn mặt chung và tổng hợp các ROI bằng attention được điều kiện hóa theo ngữ cảnh khuôn mặt.**

Các đóng góp cần kiểm chứng gồm:

1. **Lợi ích của ROI mắt đa mức** so với chỉ dùng biểu diễn toàn cục.
2. **Lợi ích riêng của context conditioning** so với attention pooling không điều kiện.
3. **Độ bền của phương pháp khi ROI không hoàn hảo**, đặc biệt với bbox có thể cung cấp trong triển khai thực tế.

Đây là những câu hỏi nghiên cứu cụ thể, có thể trả lời bằng thí nghiệm.

## 3. Định nghĩa đầu vào, đầu ra và ký hiệu

Với một mẫu dữ liệu, ảnh khuôn mặt được biểu diễn bởi:

$$
I\in\mathbb{R}^{3\times H\times W}.
$$

Cấu hình hiện tại dùng:

$$
H=W=224.
$$

Bounding box của hai mắt:

$$
b_j=(x_1^j,y_1^j,x_2^j,y_2^j),
\qquad j\in\{L,R\}.
$$

Trong đó:

- $L$ và $R$ là mắt trái và mắt phải **theo một quy ước cố định**.
- Tọa độ bbox được biểu diễn trong hệ tọa độ của ảnh đầu vào backbone.
- Bbox phải thỏa mãn $x_2^j>x_1^j$ và $y_2^j>y_1^j$.

Nhãn hướng nhìn:

$$
g\in\mathbb{R}^{3},
\qquad \|g\|_2=1.
$$

Mô hình dự đoán:

$$
\hat g=f_\theta(I,b_L,b_R).
$$

**Lưu ý:** quy ước mắt trái/phải theo người hay theo ảnh không quan trọng bằng việc sử dụng nhất quán trong toàn bộ pipeline, kể cả khi horizontal flip.

## 4. Pipeline tổng thể

```mermaid
flowchart LR
    A["Ảnh mặt"] --> B["Backbone chung"]
    B --> C["Đặc trưng tầng sâu"]
    C --> D["Channel–spatial gate"]
    D --> E["Global pooling"]
    E --> H["Context khuôn mặt"]

    B --> F["Đặc trưng tầng sớm"]
    R["BBox hai mắt"] --> G["ROIAlign đa mức"]
    F --> G
    G --> P["Chiếu kênh và chuẩn hóa"]
    P --> T["Token mắt và vị trí"]

    H --> Q["Query có điều kiện"]
    Q --> X["Cross-attention"]
    T --> X

    X --> Y["Fusion mặt–mắt"]
    H --> Y
    Y --> Z["Gaze head"]
    Z --> N["Chuẩn hóa vector"]
```

Pipeline gồm năm bước:

1. Trích xuất feature maps từ backbone chung.
2. Xây dựng biểu diễn khuôn mặt toàn cục.
3. Trích xuất và hợp nhất ROI mắt từ nhiều mức.
4. Tổng hợp token mắt bằng attention có điều kiện.
5. Hồi quy và chuẩn hóa vector hướng nhìn.

## Bảng kích thước toàn bộ mô hình

Bỏ qua chiều batch:

| Biểu diễn | Kích thước |
|---|---|
| Ảnh đầu vào | $3\times224\times224$ |
| $F_1$ | $64\times56\times56$ |
| $F_2$ | $128\times28\times28$ |
| $F_4$ | $512\times7\times7$ |
| Global context $h$ | $512$ |
| ROI ghép hai mức, mỗi mắt | $192\times12\times20$ |
| ROI sau projection, mỗi mắt | $128\times12\times20$ |
| Token mỗi mắt | $240\times128$ |
| Query mỗi mắt | $1\times128$ |
| Vector mắt sau attention | $128$ |
| Fusion vector | $768$ |
| Gaze trước normalization | $3$ |
| Gaze đầu ra | $3$ |

## 14. Những kết luận hiện tại có thể và chưa thể đưa vào paper

### Có thể mô tả như thiết kế

- Một backbone chung.
- ROI mắt đa mức.
- Context-conditioned attention.
- Fusion biểu diễn mặt–mắt.
- Chuẩn hóa vector đầu ra.

### Chưa nên trình bày như kết luận khoa học

- ROIAlign khôi phục chi tiết mắt bị mất.
- Global context chỉ biểu diễn head pose.
- Bbox heuristic chắc chắn gây overfitting.
- Backbone nhẹ chắc chắn mất khả năng nhận biết hình học mắt.
- Template matching định vị mắt đúng tuyệt đối.
- Kết quả một Fold chứng minh vượt benchmark.

Các phát biểu đó cần được thu hẹp hoặc kiểm chứng.

## Đoạn tóm tắt có thể dùng trong paper

> **ERCF là một kiến trúc ước lượng hướng nhìn sử dụng backbone khuôn mặt chung để khai thác đồng thời ngữ cảnh toàn cục và đặc trưng mắt cục bộ. Từ ảnh khuôn mặt đầu vào, mô hình trích xuất các feature maps ở nhiều mức. Đặc trưng tầng sâu được tái trọng số và tổng hợp thành biểu diễn ngữ cảnh khuôn mặt, trong khi ROI mắt được lấy mẫu từ các tầng có độ phân giải không gian cao hơn. Các ROI đa mức được hợp nhất và chuyển thành token mắt. Một cơ chế cross-attention, với query được điều kiện hóa bởi ngữ cảnh khuôn mặt, tổng hợp các token này thành biểu diễn riêng cho từng mắt. Cuối cùng, biểu diễn hai mắt và khuôn mặt được kết hợp để hồi quy vector hướng nhìn ba chiều. Phương pháp được thiết kế nhằm khai thác tín hiệu cục bộ của mắt mà không cần bộ mã hóa ảnh mắt độc lập.**

Khi có đủ kết quả, đoạn sau mới được bổ sung:

> **Các thí nghiệm đánh giá vai trò của ROI đa mức, context conditioning và chất lượng định vị mắt, đồng thời phân tích sự đánh đổi giữa độ chính xác, độ bền và chi phí suy luận.**

## Hướng phát triển được chọn

**Hướng phát triển được chọn: “geometry-aware, ROI-robust context fusion” — không theo hướng thêm nhiều module để đuổi một con số trên Fold 0.**

Một bài báo mạnh cần trả lời được ba câu:

1. **Đọc lại ROI mắt từ backbone chung giúp gì?**
2. **Context conditioning giúp thêm bao nhiêu so với pooling đơn giản?**
3. **Lợi ích đó có còn tồn tại với bbox thực tế và người chưa thấy trong training không?**

Nếu trả lời được cả ba bằng protocol đầy đủ và ablation rõ ràng, ERCF sẽ có câu chuyện nghiên cứu thuyết phục hơn nhiều so với tuyên bố “single-stream và vượt SOTA” đơn thuần.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), phần mở đầu, §1–4, §11.4, §14, Phần V.

## Liên quan
- [[ERCF Master Plan (Full Specification and Research Roadmap)]]