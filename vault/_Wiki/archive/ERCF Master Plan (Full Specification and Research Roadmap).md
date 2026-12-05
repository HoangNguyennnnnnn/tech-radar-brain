---
type: note
source_count: 0
sources: []
status: archived
tags:
- type/note
updated: '2026-10-03'
summary: "Bản phương pháp ERCF (Eye-ROI Context Fusion) chi tiết cho bài toán gaze estimation, kèm kế hoạch nghiên cứu và cải tiến."
---

# ERCF Master Plan (Full Specification and Research Roadmap)

Mình sẽ viết lại thành một bản phương pháp có thể dùng làm nền cho paper và triển khai code, đồng thời tách rõ kiến trúc hiện tại với các cải tiến đề xuất. Phần kế hoạch nghiên cứu sẽ ưu tiên những thí nghiệm xác định được ERCF cải thiện nhờ đâu, trước khi bổ sung module mới.

Dưới đây là bản viết lại ERCF theo hướng **chi tiết, dễ hiểu, đủ chặt chẽ để làm nền cho phần Method của paper**, kèm kế hoạch nghiên cứu và cải tiến.

Mình tách rõ ba loại nội dung:

- **Kiến trúc hiện tại:** những thành phần đã có trong draft bạn gửi.
- **Đặc tả đề xuất:** chi tiết cần bổ sung để phương pháp có thể triển khai và tái lập; phải đối chiếu với code trước khi đưa vào paper.
- **Cải tiến nghiên cứu:** các giả thuyết chưa được kiểm chứng, không được trình bày như kết quả đã đạt.

**Khuyến nghị chính:** giữ ERCF hiện tại làm baseline ổn định; ưu tiên cải tiến **hình học ROI và độ bền với sai lệch bbox**, trước khi thêm backbone lớn, nhiều tầng [[Attention Mechanism|attention]] hoặc cơ chế phức tạp.

---

# PHẦN I — VIẾT LẠI PHƯƠNG PHÁP ERCF

# ERCF: Eye-ROI Context Fusion for Gaze Estimation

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

---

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

---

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

---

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

---

## 5. Backbone chung và đặc trưng nhiều mức

### 5.1. Cấu hình hiện tại

Theo draft, ERCF sử dụng backbone residual 18 lớp và lấy ba feature maps:

$$
F_1\in\mathbb{R}^{64\times56\times56},
$$

$$
F_2\in\mathbb{R}^{128\times28\times28},
$$

$$
F_4\in\mathbb{R}^{512\times7\times7}.
$$

| Feature map | Stride danh nghĩa | Vai trò trong ERCF |
|---|---:|---|
| $F_1$ | $4$ | Đặc trưng cục bộ có độ phân giải không gian cao hơn |
| $F_2$ | $8$ | Đặc trưng cục bộ với ngữ cảnh rộng hơn |
| $F_4$ | $32$ | Biểu diễn ngữ nghĩa và ngữ cảnh toàn cục |

Kích thước này phải được kiểm tra bằng một forward pass thực tế, vì thay đổi stem, stride hoặc padding sẽ làm thay đổi mapping tọa độ.

### 5.2. Vì sao lấy mắt từ hai mức?

Hai mức có sự đánh đổi:

- $F_1$ giữ nhiều vị trí không gian hơn nhưng biểu diễn còn tương đối sơ cấp.
- $F_2$ có receptive field rộng hơn nhưng ít vị trí không gian hơn.

ERCF kết hợp cả hai để tạo biểu diễn mắt vừa có cấu trúc cục bộ vừa có ngữ cảnh.

Đây là **giả thuyết thiết kế**, không phải kết luận có sẵn. Cần đối chứng giữa:

- chỉ $F_1$;
- chỉ $F_2$;
- kết hợp $F_1+F_2$.

### 5.3. Backbone chung tiết kiệm gì?

ERCF tránh chạy các encoder ảnh mắt độc lập.

Tuy nhiên, nó vẫn có chi phí bổ sung từ:

- lưu feature maps tầng sớm;
- ROI extraction;
- projection;
- attention;
- định vị mắt.

Vì vậy, hiệu quả tính toán cần đo bằng latency và bộ nhớ thực tế, không chỉ số parameters.

---

## 6. Nhánh biểu diễn khuôn mặt toàn cục

### 6.1. Mục tiêu

Nhánh global tạo một vector ngữ cảnh:

$$
h\in\mathbb{R}^{512}.
$$

Vector này có thể chứa nhiều loại thông tin liên quan tới ảnh khuôn mặt. Không nên mặc định nó chỉ biểu diễn head pose.

### 6.2. Channel–spatial attention gate

Theo kiến trúc hiện tại, feature map tầng sâu được tái trọng số theo hai chiều: kênh và không gian.

Một đặc tả đầy đủ cho channel gate là:

$$
a_c=
\sigma\left(
\operatorname{MLP}(\operatorname{AvgPool}_{xy}(F_4))
+
\operatorname{MLP}(\operatorname{MaxPool}_{xy}(F_4))
\right).
$$

Sau đó:

$$
F_c=a_c\odot F_4.
$$

Spatial gate:

$$
a_s=
\sigma\left(
\operatorname{Conv}_{7\times7}
\left[
\operatorname{Mean}_{c}(F_c),
\operatorname{Max}_{c}(F_c)
\right]
\right).
$$

Đầu ra:

$$
\widetilde F_4=a_s\odot F_c.
$$

Trong đó:

- $\sigma$ là sigmoid.
- $\odot$ là phép nhân theo phần tử với broadcasting.
- Hai phép pooling trong channel gate dùng chung MLP nếu triển khai theo đặc tả này.

**Cần đối chiếu code:** nếu hiện tại chỉ dùng average pooling, hãy mô tả đó là biến thể channel gate, không tự động coi là cấu hình chuẩn.

### 6.3. Global pooling

Biểu diễn khuôn mặt:

$$
h=\operatorname{GAP}(\widetilde F_4).
$$

Vai trò của gate là cho phép mô hình học tái trọng số các đặc trưng. Nó không đảm bảo loại bỏ hoàn toàn background hay đặc trưng không liên quan.

---

## 7. Xác định và chuẩn hóa ROI mắt

## 7.1. Bbox phải nằm trên ảnh nào?

Bounding box cần tương ứng với **ảnh thực sự được đưa vào backbone**.

Nếu bbox ban đầu được xác định trên ảnh khác, phải chuyển tọa độ qua cùng chuỗi biến đổi hình học:

1. Crop khuôn mặt.
2. Resize.
3. Padding nếu có.
4. Flip nếu có.
5. Các phép biến đổi hình học khác.

Ví dụ, với crop bắt đầu tại $(x_0,y_0)$ và resize độc lập theo hai trục:

$$
x'=s_x(x-x_0),
\qquad
y'=s_y(y-y_0).
$$

Nếu có padding, cộng thêm độ dịch tương ứng.

**Không dùng công thức resize đơn giản cho dữ liệu đã trải qua phép warp phối cảnh hoặc chuẩn hóa hình học phức tạp.** Khi đó cần sử dụng đúng phép biến đổi đã tạo ra ảnh.

## 7.2. Hai chế độ cung cấp bbox

### Chế độ A — Khôi phục ROI có hỗ trợ từ dataset

Nếu dataset cung cấp ảnh mắt crop tương ứng với ảnh nguồn, template matching có thể được dùng để tìm lại vị trí crop.

Quy trình đề xuất:

1. Xác định đúng ảnh nguồn và crop tương ứng.
2. Kiểm tra crop có bị resize, flip hoặc warp không.
3. Khớp template trong không gian ảnh phù hợp.
4. Đánh giá độ tin cậy của phép khớp.
5. Chuyển bbox sang hệ tọa độ ảnh đầu vào ERCF.
6. Lưu bbox để dùng nhất quán trong thí nghiệm.

Đây là **quy trình chuẩn bị dữ liệu**, không mặc nhiên là giải pháp định vị mắt cho ảnh mới.

### Chế độ B — ROI có thể sử dụng khi triển khai

Với ảnh mới, bbox phải được tạo bằng một phương pháp có thể chạy tại inference, chẳng hạn:

- landmark khuôn mặt;
- detector vùng mắt;
- mô hình định vị tích hợp.

Khi xây bbox từ landmarks:

1. Lấy phạm vi các điểm quanh mắt.
2. Mở rộng bbox bằng margin.
3. Kiểm tra kích thước tối thiểu.
4. Xác định cách xử lý bbox vượt biên.
5. Ghi nhận trạng thái mắt không nhìn thấy hoặc định vị thất bại.

Margin là hyperparameter cần chọn trên validation, không trên test.

## 7.3. Không dùng “định vị chính xác 100%” nếu chưa định nghĩa

Nếu báo cáo độ chính xác định vị, cần nêu rõ:

- reference bbox;
- số mẫu;
- tiêu chí thành công;
- IoU hoặc sai số tọa độ;
- tỷ lệ định vị thất bại.

Việc tìm đúng vị trí một patch không đồng nghĩa với bbox mắt đúng tuyệt đối về ngữ nghĩa.

---

## 8. Trích xuất ROI mắt đa mức

### 8.1. ROI extraction

Với mỗi mắt $j$, ERCF trích xuất:

$$
R_j^{(1)}
=
\operatorname{ROIAlign}
\left(F_1,b_j;12,20,\frac14\right),
$$

$$
R_j^{(2)}
=
\operatorname{ROIAlign}
\left(F_2,b_j;12,20,\frac18\right).
$$

Trong ký hiệu trên:

- $(12,20)$ là kích thước đầu ra.
- $\frac14$ và $\frac18$ là spatial scale danh nghĩa.
- Bbox đầu vào đang ở hệ tọa độ ảnh $224\times224$.

Đầu ra:

$$
R_j^{(1)}\in\mathbb{R}^{64\times12\times20},
$$

$$
R_j^{(2)}\in\mathbb{R}^{128\times12\times20}.
$$

### 8.2. Ý nghĩa thực tế

ROIAlign lấy mẫu feature map tại các vị trí tương ứng với bbox và nội suy để tạo lưới kích thước cố định.

Do đó:

> Lưới $12\times20$ là số vị trí biểu diễn đầu ra, không phải bằng chứng rằng mắt có $240$ quan sát độc lập về chi tiết ảnh.

Nếu ROI nguồn rất nhỏ trên feature map, nhiều vị trí đầu ra sẽ dựa trên các điểm nguồn gần nhau.

### 8.3. Hợp nhất hai mức

Ghép theo chiều kênh:

$$
R_j=
\operatorname{Concat}_{c}
\left(R_j^{(1)},R_j^{(2)}\right).
$$

Khi đó:

$$
R_j\in\mathbb{R}^{192\times12\times20}.
$$

Chiếu về chiều đặc trưng chung:

$$
E_j=
\phi\left(
\operatorname{GN}
\left(
\operatorname{Conv}_{1\times1}(R_j)
\right)
\right).
$$

Với:

$$
E_j\in\mathbb{R}^{128\times12\times20}.
$$

Theo draft, projection và GroupNorm đã có; activation $\phi$ cần xác nhận từ code. Nếu chưa có activation, không tự thêm vào phần mô tả kiến trúc hiện tại.

### 8.4. Chia sẻ trọng số giữa hai mắt

**Đặc tả đề xuất:** dùng chung ROI projection và attention parameters cho hai mắt, nhưng giữ embedding hoặc query riêng để phân biệt mắt trái/phải.

Lợi ích:

- hạn chế tăng parameters;
- tận dụng cấu trúc tương đồng của hai mắt;
- vẫn giữ khả năng biểu diễn bất đối xứng.

Nếu code hiện tại dùng hai module riêng, phải báo cáo đúng và đưa weight sharing vào ablation.

---

## 9. Biểu diễn token mắt

### 9.1. Flatten không gian

Mỗi ROI mắt được chuyển thành chuỗi token:

$$
T_j=\operatorname{Flatten}_{xy}(E_j)
\in\mathbb{R}^{240\times128}.
$$

Mỗi token tương ứng với một vị trí trên lưới ROI.

### 9.2. Positional encoding

Đặc tả cơ bản:

$$
U_j=T_j+P.
$$

Trong đó:

$$
P\in\mathbb{R}^{240\times128}.
$$

Cần ghi rõ positional encoding là:

- học được;
- cố định;
- hay xây dựng từ tọa độ hai chiều.

Không nên dùng tên chung “positional encoding” mà bỏ qua cách tạo.

**Giới hạn của cấu hình cơ bản:** positional encoding này biểu diễn vị trí trong ROI, chưa chắc biểu diễn vị trí tuyệt đối của mắt trên khuôn mặt.

Đây là một hướng cải tiến quan trọng ở phần sau.

---

## 10. Cross-attention được điều kiện hóa theo khuôn mặt

### 10.1. Cách hiểu trực quan

ROI mắt chứa nhiều vị trí đặc trưng. Thay vì lấy trung bình tất cả vị trí, ERCF học một cách tổng hợp có trọng số.

Context khuôn mặt giúp thay đổi cách tổng hợp đó giữa các ảnh.

Nói đơn giản:

> Mô hình không chỉ hỏi “trong ROI mắt có gì?”, mà còn hỏi “với ngữ cảnh khuôn mặt này, phần nào trong ROI hữu ích cho dự đoán gaze?”.

### 10.2. Tạo query

Draft chưa xác định đầy đủ phép conditioning. Một đặc tả đơn giản, phù hợp để triển khai là:

$$
q_j=
\operatorname{LN}
\left(
q_j^{\mathrm{learn}}+W_hh
\right),
$$

với:

$$
q_j^{\mathrm{learn}}\in\mathbb{R}^{128},
\qquad
W_h\in\mathbb{R}^{128\times512}.
$$

Đây là **đặc tả đề xuất**, không khẳng định code hiện tại đã dùng đúng công thức này.

Nếu conditioning đang được thực hiện bằng concatenation rồi MLP, phần Method phải mô tả phép đó thay vì công thức trên.

### 10.3. Query, key và value

Với một attention head:

$$
Q_j=q_jW_Q,
$$

$$
K_j=U_jW_K,
$$

$$
V_j=U_jW_V.
$$

Trọng số attention:

$$
A_j=
\operatorname{softmax}
\left(
\frac{Q_jK_j^\top}{\sqrt{d_k}}
\right).
$$

Vector tổng hợp:

$$
z_j=A_jV_j.
$$

Với một query, attention thực hiện **pooling có điều kiện trên các token mắt**.

Nếu dùng nhiều head, các đầu ra được ghép và chiếu qua output projection.

### 10.4. Những thông số phải khai báo

Để tái lập, cần ghi:

- số attention heads;
- chiều key/query mỗi head;
- attention dropout;
- có hay không residual connection;
- vị trí LayerNorm;
- có hay không feed-forward block sau attention.

Không nên thêm residual hoặc feed-forward block vào bản mô tả hiện tại nếu code chưa có.

### 10.5. Vì sao cần đối chứng query không điều kiện?

Đối chứng:

$$
q_j=q_j^{\mathrm{learn}}
$$

cho biết attention pooling tự nó có lợi ích hay không.

So sánh với:

$$
q_j=q_j^{\mathrm{learn}}+W_hh
$$

cho biết context conditioning có đóng góp riêng hay không.

Đây là thí nghiệm trọng tâm của ERCF.

---

## 11. Fusion và hồi quy hướng nhìn

### 11.1. Ghép biểu diễn

Sau attention, có hai vector mắt:

$$
z_L,z_R\in\mathbb{R}^{128}.
$$

Ghép với biểu diễn khuôn mặt:

$$
x=
\operatorname{Concat}(z_L,z_R,h)
\in\mathbb{R}^{768}.
$$

### 11.2. Gaze head

Cấu hình hiện tại dùng MLP hai lớp, activation GELU và dropout cố định $0.1$.

Có thể mô tả:

$$
u=
W_2
\operatorname{Dropout}_{0.1}
\left(
\operatorname{GELU}(W_1x+b_1)
\right)
+b_2.
$$

Trong đó:

$$
u\in\mathbb{R}^{3}.
$$

Chiều hidden của MLP phải lấy từ code.

### 11.3. Chuẩn hóa đầu ra

Thực hiện trong FP32:

$$
\hat g=
\frac{u}
{\max(\|u\|_2,\epsilon)}.
$$

Với $\epsilon$ nhỏ để tránh chia cho zero.

Vector có norm lớn hơn $\epsilon$ sẽ được chuẩn hóa về unit vector. Nếu đầu ra gần zero, cần kiểm tra và ghi nhận thay vì mặc định phép chuẩn hóa luôn tạo một hướng hợp lệ.

### 11.4. Bảng kích thước toàn bộ mô hình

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

---

## 12. Hàm mất mát và metric

Draft chưa nêu rõ loss hiện tại. Vì vậy, phần này là **đề xuất nghiên cứu**, không phải mô tả kết quả đã triển khai.

### 12.1. Loss đề xuất để khởi đầu

Một lựa chọn đơn giản là [[Cosine similarity|cosine]] loss:

$$
\mathcal L_{\mathrm{gaze}}
=
\frac1N
\sum_{i=1}^{N}
\left(
1-\hat g_i^\top g_i
\right).
$$

Giả định cả dự đoán và nhãn đã được chuẩn hóa.

Ưu điểm:

- trực tiếp tối ưu sự tương đồng hướng;
- không cần đạo hàm qua hàm $\arccos$;
- triển khai đơn giản.

Hạn chế: cosine loss không có cùng trọng số theo góc với angular loss. Khi sai số rất nhỏ, hành vi gradient khác nhau.

**Không đổi loss và kiến trúc cùng lúc trong ablation.** Trước tiên tái lập cấu hình hiện tại, sau đó mới so sánh loss.

### 12.2. Angular error để đánh giá

$$
e_i=
\frac{180}{\pi}
\arccos
\left(
\operatorname{clip}
\left(
\hat g_i^\top g_i,-1,1
\right)
\right).
$$

Ở evaluation, clipping về $[-1,1]$ xử lý sai số số học. Có thể dùng float64 cho bước tính metric.

Nên báo cáo:

- angular error trung bình;
- median;
- phân vị cao, chẳng hạn P90;
- angular error từng đối tượng.

Mean phản ánh hiệu năng tổng thể; P90 cho biết mức độ nghiêm trọng của những mẫu khó.

---

## 13. Quy trình huấn luyện và tiền xử lý

### 13.1. Nguyên tắc bắt buộc

Ảnh, bbox và gaze label phải được biến đổi nhất quán.

#### Photometric augmentation

Thay đổi độ sáng, tương phản hoặc màu không làm thay đổi bbox và gaze label.

#### Geometric augmentation

Crop, resize, flip hoặc warp cần xử lý hình học tương ứng.

Với horizontal flip trong hệ tọa độ camera có trục ngang là $x$, phép phản xạ thường yêu cầu:

$$
(g_x,g_y,g_z)\mapsto(-g_x,g_y,g_z).
$$

Nhưng phải kiểm tra quy ước cụ thể của dataset, đồng thời cập nhật bbox và hoán đổi nhãn mắt nếu cần.

**Không áp dụng geometric augmentation theo thói quen của classification.** Đặc biệt, phép xoay ảnh không được coi là label-preserving một cách mặc định.

### 13.2. BatchNorm trong backbone

GroupNorm ở ROI projection không xử lý toàn bộ vấn đề batch nhỏ nếu backbone vẫn chứa BatchNorm.

Cần chọn và ghi rõ:

- cập nhật BatchNorm bình thường;
- cố định running statistics;
- hay thay đổi normalization.

Ưu tiên giữ backbone như hiện tại để tái lập, sau đó thực hiện một ablation riêng nếu batch nhỏ gây bất ổn.

### 13.3. Mixed precision

Có thể dùng mixed precision cho backbone và các module phù hợp.

Nên tính:

- chuẩn hóa gaze;
- dot product cho loss;
- metric góc;

trong độ chính xác phù hợp để giảm lỗi số học.

### 13.4. Thông tin phải lưu cho mỗi run

- danh sách subject train/validation/test;
- seed;
- phiên bản bbox;
- cấu hình attention;
- optimizer và learning-rate schedule;
- preprocessing;
- checkpoint selection;
- parameters và latency;
- predictions của từng mẫu.

Việc lưu prediction từng mẫu rất quan trọng: nó cho phép phân tích sai số sau này mà không phải chạy lại toàn bộ thí nghiệm.

---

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

---

# PHẦN II — KẾ HOẠCH NGHIÊN CỨU VÀ CẢI TIẾN

## 15. Chẩn đoán: ERCF nên cải tiến ở đâu trước?

Mình chọn ba vấn đề ưu tiên:

1. **ROI mắt có thể sai hoặc không có ở inference.**
2. **ROI được đưa về lưới chuẩn nhưng mất thông tin vị trí tuyệt đối và kích thước trên mặt.**
3. **Context có thể trở thành shortcut khiến mô hình dựa quá nhiều vào tư thế đầu.**

Những vấn đề này liên quan trực tiếp tới câu chuyện khoa học của ERCF. Giải quyết chúng có giá trị hơn việc thêm một module lớn chỉ để giảm sai số trên một split.

---

## 16. Cải tiến ưu tiên 1 — Geometry-aware ROI tokens

### 16.1. Vấn đề

Hai ROI có thể trông giống nhau sau khi đưa về lưới $12\times20$, dù chúng:

- nằm ở vị trí khác nhau trên khuôn mặt;
- có kích thước khác nhau;
- bị cắt hoặc che khuất khác nhau.

Positional encoding bên trong ROI chưa biểu diễn đầy đủ những khác biệt đó.

### 16.2. Giải pháp đề xuất

Với mỗi token, bổ sung thông tin vị trí:

- tọa độ tương đối trong ROI;
- tọa độ tuyệt đối chuẩn hóa trên ảnh mặt;
- kích thước ROI;
- danh tính mắt trái/phải.

Với vị trí đại diện $(\xi_t,\eta_t)$ trong ROI, tọa độ ảnh có thể biểu diễn:

$$
x_t=x_1+\xi_t(x_2-x_1),
$$

$$
y_t=y_1+\eta_t(y_2-y_1).
$$

Tọa độ chuẩn hóa:

$$
\bar x_t=\frac{x_t}{W},
\qquad
\bar y_t=\frac{y_t}{H}.
$$

Vector hình học:

$$
p_t=
\left[
\xi_t,\eta_t,
\bar x_t,\bar y_t,
\frac{w_b}{W},
\frac{h_b}{H}
\right].
$$

Token cải tiến:

$$
U_{j,t}
=
T_{j,t}
+
P_t^{\mathrm{local}}
+
\operatorname{MLP}_{\mathrm{geo}}(p_t)
+
e_j^{\mathrm{eye}}.
$$

Đây là positional representation, không phải khẳng định mỗi ROIAlign token chỉ lấy mẫu tại một điểm. Nếu ROIAlign dùng nhiều mẫu trong mỗi bin, tọa độ đại diện cần được định nghĩa nhất quán.

### 16.3. Vì sao nên thử trước?

- Chi phí nhỏ.
- Không cần encoder mới.
- Liên quan trực tiếp tới lập luận spatial correspondence.
- Có thể ablate rõ ràng.

### 16.4. Thí nghiệm

| Cấu hình | Mục đích |
|---|---|
| Không positional encoding | Kiểm tra mô hình phụ thuộc vị trí tới đâu |
| Chỉ vị trí trong ROI | Baseline vị trí cục bộ |
| Thêm bbox geometry | Kiểm tra vai trò kích thước và vị trí ROI |
| Thêm tọa độ từng token trên mặt | Kiểm tra biểu diễn hình học chi tiết |

**Tiêu chí giữ:** cải thiện trên validation subject-independent và không làm giảm độ bền khi bbox có nhiễu.

---

## 17. Cải tiến ưu tiên 2 — ROI jitter và robustness training

### 17.1. Vấn đề

Nếu chỉ huấn luyện bằng bbox khôi phục rất chính xác, mô hình có thể nhạy với bbox từ landmark hoặc detector.

### 17.2. Giải pháp

Trong training, làm nhiễu bbox có kiểm soát:

$$
c_x'=c_x+\delta_xw_b,
$$

$$
c_y'=c_y+\delta_yh_b,
$$

$$
w_b'=w_b\exp(\delta_w),
\qquad
h_b'=h_b\exp(\delta_h).
$$

Các biến nhiễu được lấy mẫu quanh zero.

Không nên bắt đầu bằng nhiễu quá mạnh. Biên độ nên:

- phản ánh sai lệch bbox thực tế nếu đo được;
- hoặc được chọn trên validation theo một vài mức rõ ràng.

### 17.3. Mục tiêu

Mô hình học rằng vùng mắt không luôn được cắt hoàn hảo, nhưng vẫn phải khai thác tín hiệu hữu ích.

### 17.4. Đối chứng

- Không jitter.
- Jitter dịch tâm.
- Jitter thay đổi scale.
- Jitter kết hợp.
- Trộn bbox chuẩn với bbox từ landmark, nếu có.

### 17.5. Evaluation

Giữ nguyên checkpoint và đánh giá dưới các mức nhiễu cố định.

Ví dụ, kiểm tra dịch tâm bằng $5\%$, $10\%$, $20\%$ chiều rộng hoặc chiều cao ROI. Đây là **các mức stress test đề xuất**, không phải sai lệch đã quan sát trong dữ liệu.

**Tiêu chí giữ:** giảm mức suy giảm khi ROI sai mà không đánh đổi quá nhiều độ chính xác với bbox sạch.

---

## 18. Cải tiến ưu tiên 3 — Reliability-aware eye fusion

### 18.1. Vấn đề

Hai mắt không luôn cung cấp thông tin chất lượng như nhau:

- một mắt có thể bị che;
- bị cắt khỏi ảnh;
- bị phản chiếu kính;
- hoặc định vị không tốt.

Ghép hai vector mắt cố định yêu cầu gaze head tự xử lý mọi tình huống.

### 18.2. Giải pháp đề xuất

Học một gate cho từng mắt:

$$
r_j=
\sigma
\left(
\operatorname{MLP}_{\mathrm{rel}}
\left[
z_j,h,\psi(b_j),c_j
\right]
\right).
$$

Trong đó:

- $\psi(b_j)$ biểu diễn hình học bbox;
- $c_j$ là tín hiệu chất lượng định vị, nếu có;
- $r_j\in[0,1]$ là gate học được.

Fusion:

$$
x=
\operatorname{Concat}
\left(
r_Lz_L,r_Rz_R,h,r_L,r_R
\right).
$$

Nếu detector không cung cấp confidence, bỏ $c_j$ thay vì tạo một giá trị giả.

### 18.3. Giới hạn

Gate học từ gaze loss không tự động trở thành “xác suất mắt đáng tin”.

Không nên gọi đây là confidence đã được hiệu chỉnh nếu chưa có evaluation tương ứng.

Gate cũng có nguy cơ học bỏ qua mắt để dựa vào global feature.

### 18.4. Thí nghiệm kiểm chứng

- Không gate.
- Gate dựa trên feature.
- Gate có thêm thông tin bbox.
- Kiểm tra một mắt bị che hoặc ROI bị nhiễu.
- Kiểm tra phân bố gate để phát hiện trường hợp một nhánh bị tắt gần như hoàn toàn.

Cơ chế reliability fusion có tiền lệ liên quan: [MCGaze](https://www.alphaxiv.org/abs/2310.18131) dự đoán trọng số cho các gaze predictions từ đầu, mặt và mắt trước khi fusion. ERCF cần phân biệt rõ gate đặc trưng mắt của mình với cơ chế đó. [Confidence Fusion](https://www.alphaxiv.org/abs/2310.18131v3?page=3)

---

## 19. Cải tiến ưu tiên 4 — Kiểm soát context conditioning

### 19.1. Vấn đề shortcut

Context là cần thiết, nhưng quá nhiều context có thể khiến mô hình suy gaze từ tư thế đầu thay vì đọc mắt.

Một giới hạn tương tự được ghi nhận trong [MCGaze](https://www.alphaxiv.org/abs/2310.18131): các trường hợp hướng mắt và hướng đầu xung đột mạnh là một nhóm failure case. [Failure Cases](https://www.alphaxiv.org/abs/2310.18131v3?page=4)

### 19.2. Cải tiến đơn giản: gated conditioning

Thay vì luôn cộng toàn bộ context:

$$
q_j=
\operatorname{LN}
\left(
q_j^{\mathrm{learn}}
+
\alpha_j(h)\odot W_hh
\right).
$$

Gate có thể là scalar hoặc vector:

$$
\alpha_j(h)=\sigma(\operatorname{MLP}_{\alpha}(h)).
$$

Mục tiêu: cho phép mô hình điều chỉnh mức độ ảnh hưởng của context.

### 19.3. Phân tích quan trọng hơn module mới

Cần kiểm tra:

- cùng khoảng head pose nhưng gaze khác nhau;
- head pose và gaze lệch nhau lớn;
- ROI mắt bị thay đổi trong khi global context giữ nguyên.

Việc tráo context giữa hai mẫu có thể dùng làm diagnostic, nhưng tạo cặp feature không tự nhiên. Nó không phải bằng chứng nhân quả hoàn chỉnh.

### 19.4. Head-pose auxiliary supervision

Chỉ nên thử khi có nhãn pose phù hợp.

Có thể thêm một head phụ:

$$
\hat p=f_{\mathrm{pose}}(h).
$$

Loss tổng:

$$
\mathcal L
=
\mathcal L_{\mathrm{gaze}}
+
\lambda_{\mathrm{pose}}\mathcal L_{\mathrm{pose}}.
$$

Tuy nhiên, đây không phải ưu tiên đầu tiên: pose supervision có thể giúp tổ chức context, nhưng cũng có thể tăng shortcut nếu fusion không được kiểm soát.

---

## 20. Các hướng nghiên cứu tiếp theo, nhưng chưa nên làm ngay

### 20.1. Multi-query pooling

Thay một query bằng một vài query cho mỗi mắt.

Mục tiêu: tạo nhiều vector tổng hợp, thay vì ép toàn bộ ROI vào một vector duy nhất.

Nhưng nhiều query có thể học cùng một kiểu attention. Chỉ giữ nếu có lợi ích thực nghiệm rõ.

### 20.2. Tương tác giữa hai mắt

Sau khi có $z_L$, $z_R$ và một context token, dùng một attention block nhỏ trên ba token.

Ưu điểm: tạo tương tác trực tiếp giữa hai mắt với chi phí thấp.

Đối chứng bắt buộc: MLP fusion có số parameters gần tương đương.

### 20.3. Điều chỉnh bbox có học

Dự đoán correction nhỏ từ bbox ban đầu:

$$
\Delta b_j=f_{\mathrm{refine}}(h,z_j).
$$

Đây là hướng rủi ro hơn vì:

- ROI có thể trôi sang vùng không phải mắt;
- gaze loss không đủ để bảo đảm bbox đúng;
- gradient theo tọa độ phụ thuộc implementation của ROI sampling.

Nếu nghiên cứu hướng này, nên có supervision định vị hoặc ràng buộc correction; phải kiểm tra khả năng truyền gradient của toán tử thực tế.

### 20.4. Tăng thông tin ảnh đầu vào

Nếu ROI mắt trên ảnh mặt quá nhỏ, không có positional encoding hay attention nào khôi phục được thông tin ảnh đã mất.

Một thí nghiệm chẩn đoán là tăng độ phân giải ảnh mặt và so sánh với baseline global-only ở cùng độ phân giải.

Hướng này có thể tăng chi phí mạnh, nên cần đo latency và memory.

### 20.5. Temporal extension

Chỉ nên mở rộng sang video sau khi phiên bản ảnh đơn được xác lập.

Đây là một bài toán nghiên cứu khác, có rủi ro làm mờ đóng góp hiện tại.

**Mình chưa ưu tiên backbone lớn, module ngôn ngữ hoặc cơ chế chuyên gia.** Chúng làm tăng số biến thí nghiệm trước khi nguyên nhân cải thiện của ERCF được xác định.

---

# PHẦN III — THIẾT KẾ THÍ NGHIỆM

## 21. Bộ ablation cốt lõi

Nên đặt mã cấu hình cố định:

| Mã | Cấu hình | Câu hỏi |
|---|---|---|
| B0 | Global-only | Baseline khuôn mặt |
| B1 | Global + ROI mean pooling | ROI có hữu ích không? |
| B2 | Global + ROI attention không conditioning | Attention pooling có hữu ích không? |
| B3 | Global + ROI attention có conditioning | Context có đóng góp riêng không? |
| B4 | B3 + channel–spatial gate | Global gate có cần không? |

Sau đó, với cấu hình fusion đã chọn:

| Nhóm | Các biến thể |
|---|---|
| Feature levels | $F_1$, $F_2$, $F_1+F_2$ |
| ROI resolution | Một vài kích thước nhỏ, vừa và cấu hình hiện tại |
| Geometry | Không thêm, bbox geometry, token geometry |
| ROI robustness | Không jitter, có jitter |
| Reliability | Không gate, có gate |

**Nguyên tắc:** không thay loss, backbone, bbox source và attention cùng lúc.

Nếu B1 gần bằng B3, đó là kết quả có giá trị: mô hình đơn giản hơn có thể là lựa chọn tốt hơn.

---

## 22. Protocol đánh giá subject-independent

Với bộ dữ liệu gồm $15$ đối tượng như được mô tả trong [DMAGaze](https://www.alphaxiv.org/abs/2504.11160), kế hoạch đề xuất là đánh giá leave-one-subject-out trên toàn bộ các đối tượng. [Dataset Setup](https://www.alphaxiv.org/abs/2504.11160v1?page=6)

Mỗi outer fold:

1. Giữ một người làm test.
2. Chỉ dùng những người còn lại để chọn cấu hình và checkpoint.
3. Không dùng kết quả test của outer fold để quyết định thay đổi mô hình.

Nếu cần chọn hyperparameters cho từng fold, sử dụng inner subject-level validation.

Nếu retrain trên toàn bộ outer-training subjects, số epoch hoặc stopping rule phải được xác định từ inner validation trước khi xem outer test.

**Fold 0 đã dùng để phát triển nên được xem là dữ liệu phát triển, không phải bằng chứng test độc lập cho cấu hình cuối.**

### Hai cách tổng hợp cần phân biệt

Mean theo mẫu:

$$
E_{\mathrm{micro}}
=
\frac{\sum_s n_sE_s}{\sum_s n_s}.
$$

Mean theo đối tượng:

$$
E_{\mathrm{macro}}
=
\frac1S\sum_{s=1}^{S}E_s.
$$

Trong đó:

- $E_s$ là sai số trung bình của người $s$;
- $n_s$ là số mẫu của người đó.

Dùng đúng cách tổng hợp của protocol khi so sánh với paper khác; có thể báo cáo thêm cách còn lại.

---

## 23. Kiểm chứng độ ổn định

Với các cấu hình quan trọng:

- chạy nhiều seed nếu ngân sách cho phép;
- so sánh trên cùng splits;
- báo cáo chênh lệch từng người;
- phân biệt biến thiên giữa seed và biến thiên giữa đối tượng.

Không bootstrap các frame như thể tất cả độc lập khi nhiều frame đến từ cùng người hoặc cùng session.

Đơn vị phân tích ưu tiên là subject.

Tiêu chí quyết định không nên chỉ là “mean giảm một chút”, mà còn gồm:

- cải thiện có nhất quán không;
- có làm một số người khó tệ hơn nhiều không;
- có còn hiệu quả khi dùng bbox triển khai được không.

---

## 24. Phân tích lỗi

Các nhóm nên phân tích nếu dữ liệu hoặc annotation hỗ trợ:

- head pose nhỏ/lớn;
- gaze lệch mạnh so với hướng đầu;
- ROI mắt nhỏ/lớn;
- ảnh mờ;
- kính và phản chiếu;
- một mắt không nhìn thấy;
- bbox sát biên;
- ánh sáng khó.

Mỗi nhóm báo cáo:

- số mẫu;
- mean angular error;
- P90;
- chênh lệch so với baseline.

Không gán nhãn “occlusion”, “glasses” hoặc “illumination” bằng phỏng đoán rồi trình bày như annotation chuẩn. Nếu tự chú giải một tập con, cần nêu quy trình.

---

## 25. Đánh giá hiệu quả tính toán

Đo hai chế độ:

### Model-only

Ảnh mặt và bbox đã có sẵn.

### End-to-end

Bao gồm bước cung cấp ROI từ ảnh đầu vào thực tế.

Báo cáo:

- tổng parameters;
- latency ở batch size $1$;
- throughput;
- peak memory;
- thiết bị;
- precision;
- kích thước ảnh;
- có warm-up và đồng bộ thiết bị khi đo hay không.

Số khoảng 11.7M trong draft chỉ nên giữ sau khi đếm toàn bộ mô hình, không chỉ backbone.

---

# PHẦN IV — LỘ TRÌNH THỰC HIỆN

## 26. Kế hoạch theo giai đoạn

Thời gian dưới đây là khung công việc; thời gian chạy phụ thuộc phần cứng và số folds.

| Giai đoạn | Công việc | Sản phẩm cần có |
|---|---|---|
| 1. Audit | Kiểm tra tọa độ, bbox, gaze convention, flip, metric | Bộ sanity tests và visualization |
| 2. Tái lập | Chạy cấu hình ERCF hiện tại và global-only | Baseline ổn định, config được khóa |
| 3. Xác định cơ chế | Mean pooling, attention, conditioning, feature levels | Bảng ablation cốt lõi |
| 4. Cải tiến ít rủi ro | Geometry encoding và ROI jitter | Hai đóng góp được kiểm chứng riêng |
| 5. Robustness | Bbox triển khai, stress tests, reliability gate | Phân tích giới hạn và độ bền |
| 6. Đánh giá cuối | Protocol đầy đủ, nhiều seed cho cấu hình chính, latency | Kết quả benchmark và efficiency |
| 7. Viết paper | Method, related work, ablation, limitations | Bản thảo có thể bảo vệ được |

### Quy tắc dừng

- Nếu ROI không giúp: kiểm tra mapping tọa độ và feature quality trước khi thêm attention.
- Nếu conditioning không giúp: không cố giữ nó chỉ vì tên phương pháp.
- Nếu geometry không giúp: loại bỏ để giữ mô hình gọn.
- Nếu jitter giúp bbox nhiễu nhưng làm bbox sạch tệ hơn: trình bày trade-off, không chọn một mặt kết quả.
- Nếu gate luôn tắt mắt: kiểm tra shortcut, không diễn giải đó là “confidence tốt”.

---

## 27. Cấu hình cải tiến mình khuyên thử đầu tiên

Đặt tên nội bộ **ERCF-GR**, với “GR” là geometry và robustness; đây chưa phải tên một phương pháp đã được xác nhận.

### Giữ nguyên

- Backbone chung.
- ROI từ $F_1$ và $F_2$.
- Projection về $128$ chiều.
- Một query mỗi mắt.
- Gaze head hiện tại.

### Thêm theo từng bước

1. Bbox geometry embedding.
2. Token geometry embedding nếu bước đầu có ích.
3. ROI jitter.
4. Chỉ sau đó mới thử reliability gate.

### Chưa thêm

- Nhiều tầng attention.
- Encoder mắt mới.
- Backbone lớn hơn.
- Bbox refinement không supervision.
- Temporal module.

**Lý do chọn:** cấu hình này trực tiếp kiểm tra liệu ERCF có thể giữ biểu diễn hình học tốt hơn và chịu được ROI thực tế, trong khi vẫn giữ lợi thế backbone chung.

---

# PHẦN V — ĐOẠN TÓM TẮT CÓ THỂ DÙNG TRONG PAPER

> **ERCF là một kiến trúc ước lượng hướng nhìn sử dụng backbone khuôn mặt chung để khai thác đồng thời ngữ cảnh toàn cục và đặc trưng mắt cục bộ. Từ ảnh khuôn mặt đầu vào, mô hình trích xuất các feature maps ở nhiều mức. Đặc trưng tầng sâu được tái trọng số và tổng hợp thành biểu diễn ngữ cảnh khuôn mặt, trong khi ROI mắt được lấy mẫu từ các tầng có độ phân giải không gian cao hơn. Các ROI đa mức được hợp nhất và chuyển thành token mắt. Một cơ chế cross-attention, với query được điều kiện hóa bởi ngữ cảnh khuôn mặt, tổng hợp các token này thành biểu diễn riêng cho từng mắt. Cuối cùng, biểu diễn hai mắt và khuôn mặt được kết hợp để hồi quy vector hướng nhìn ba chiều. Phương pháp được thiết kế nhằm khai thác tín hiệu cục bộ của mắt mà không cần bộ mã hóa ảnh mắt độc lập.**

Khi có đủ kết quả, đoạn sau mới được bổ sung:

> **Các thí nghiệm đánh giá vai trò của ROI đa mức, context conditioning và chất lượng định vị mắt, đồng thời phân tích sự đánh đổi giữa độ chính xác, độ bền và chi phí suy luận.**

## Kết luận lựa chọn

**Mình sẽ phát triển ERCF theo hướng “geometry-aware, ROI-robust context fusion”, không theo hướng thêm nhiều module để đuổi một con số trên Fold 0.**

Một bài báo mạnh cần trả lời được ba câu:

1. **Đọc lại ROI mắt từ backbone chung giúp gì?**
2. **Context conditioning giúp thêm bao nhiêu so với pooling đơn giản?**
3. **Lợi ích đó có còn tồn tại với bbox thực tế và người chưa thấy trong training không?**

Nếu trả lời được cả ba bằng protocol đầy đủ và ablation rõ ràng, ERCF sẽ có câu chuyện nghiên cứu thuyết phục hơn nhiều so với tuyên bố “single-stream và vượt SOTA” đơn thuần.

## Liên quan
- [[ERCF Experimental Design]]
- [[ERCF Method Paper (Full Specification)]]
- [[ERCF Research Roadmap]]