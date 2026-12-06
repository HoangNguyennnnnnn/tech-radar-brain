---
type: concept
tags:
- type/concept
sources:
- 2026-12-06_arxiv_261206067_Scaling_Neural_Network_Verific
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Scalable BaB
- D3L
- Disaggregated Distributed Domain List
summary: Chạy branch-and-bound kiểm chứng trên nhiều GPU với một frontier toàn cục
  (D3L tách điều phối khỏi dữ liệu), batch động và pipeline bất đồng bộ
---

# Scalable Branch-and-Bound (D3L)

**Scalable BaB** là thành phần của [[Distributed αβ-CROWN]] dùng để chạy [[Branch-and-Bound trong kiểm chứng mạng nơ-ron|branch-and-bound]] trên một hệ phân tán nhiều GPU, nhiều máy. Mỗi worker bên trong vẫn gọi CROWN để giải một lô miền ([arXiv 2612.06067](https://arxiv.org/abs/2612.06067)).

## Vấn đề của các cách đơn giản

- **Song song ngây thơ (embarrassingly parallel):** mỗi worker có danh sách miền riêng. Worker nào có cây con đóng sớm sẽ hết việc trong khi worker khác còn ôm nhiều miền, dẫn đến mất cân bằng tải.
- **Work sharing** (chuyển việc từ worker bận sang worker rảnh) cũng mở rộng kém. Vấn đề không phải thời gian rảnh mà là **phân mảnh**: frontier vẫn bị chia thành nhiều danh sách, mỗi worker chỉ gom batch từ danh sách của mình. Các danh sách lệch dần, vài danh sách giữ phần lớn miền, còn hầu hết worker có ít hơn một batch đầy. Worker vẫn bận nhưng chạy batch nhỏ, trả chi phí cố định của mỗi lần tính chặn thường xuyên hơn, và càng nhiều worker càng tệ.

**Lời giải:** giữ **một frontier toàn cục**, để mọi miền con vừa công bố đều có thể được bất kỳ worker nào nhận tiếp. Batch chỉ nhỏ khi cả frontier nhỏ. Miền được lấy theo thứ tự LIFO như αβ-CROWN tuần tự.

## 1. D3L (Disaggregated Distributed Domain List)

Tách làm hai mặt phẳng:

- **Control plane:** một controller duy nhất sắp xếp frontier bằng một ngăn xếp các **block descriptor** (địa chỉ một khối miền + số miền chưa ai nhận). Controller chỉ cần 8–9 B siêu dữ liệu cho mỗi miền.
- **Data plane:** các Ray object store trên máy của worker. Miền của mỗi batch thành một khối bất biến nằm trên máy đã sinh ra nó, và worker lấy khối trực tiếp, không qua controller.

**Vì sao tách:** controller phải xử lý tuần tự mọi lần nhận/đẩy, trong khi dữ liệu của một miền activation-split nặng từ 19 KB đến 1.45 MB. Nếu controller chở cả dữ liệu thì các lần truyền của worker sẽ xếp hàng chờ nhau khi thêm worker.

**Một vòng của worker, 6 bước:**

1. Worker xin controller tối đa $c$ miền.
2. Controller giữ chỗ (nguyên tử) phần chưa nhận của khối trên cùng, lấn sang khối cũ hơn nếu cần, rồi giảm bộ đếm.
3. Controller trả địa chỉ từng khối kèm khoảng hàng đã giữ.
4. Worker lấy các khối (cục bộ hoặc từ máy khác), cắt phần của mình và tính chặn cho batch.
5. Worker ghi các miền con chưa giải quyết thành một khối bất biến mới trong object store của mình.
6. Worker gửi địa chỉ và kích thước khối cho controller; controller đẩy descriptor lên đỉnh ngăn xếp.

Worker nhận về rỗng thì báo rảnh. Tìm kiếm kết thúc khi ngăn xếp không còn miền chưa nhận và mọi worker đều rảnh.

## 2. Kích thước batch động

Frontier toàn cục hết phân mảnh, nhưng khi frontier hẹp (đầu/cuối tìm kiếm, hay khi hầu hết miền con bị cắt tỉa), vài lần nhận lớn có thể lấy hết trong khi worker khác ngồi chờ. Controller vì vậy giới hạn $c$ và điều chỉnh theo báo rảnh. Mỗi lần nhận, nó cập nhật tỉ lệ rảnh trung bình

$$\bar{s}\leftarrow(1-1/P)\bar{s}+s/P$$

với $s$ là phần trong $P$ worker đang rảnh. Sau mỗi $P$ lần nhận:

- nếu $\bar{s}>0.10$ thì $c\leftarrow\max(64,\lfloor 0.8c\rfloor)$;
- nếu $\bar{s}<0.02$ và còn ít nhất $c$ miền chờ thì $c\leftarrow\min(c_{\max},\lfloor 1.25c\rfloor+1)$.

Chỉ số "đói việc" (starvation) dùng để đo là phần thời gian GPU được cấp mà không làm việc: $S=1-W/(G\,T_{\mathrm{loop}})$, với $G$ là số GPU, $T_{\mathrm{loop}}$ là vòng tìm kiếm dài nhất của một worker, $W$ là tổng thời gian làm việc.

## 3. Pipeline bất đồng bộ

Một vòng BaB có ba giai đoạn: tiền xử lý (nhận batch, lấy khối), giải (chạy αβ-CROWN), hậu xử lý (cắt tỉa, công bố phần còn lại). Chỉ giai đoạn giải dùng GPU. Pipeline cho mỗi worker giải batch này trong khi tiền xử lý batch sau và hậu xử lý batch trước, trên ba thread trong **free-threaded Python** (để các giai đoạn CPU không giữ khoá trình thông dịch mà giai đoạn giải cần để khởi chạy kernel GPU).

## Kết quả các thí nghiệm tách thành phần (ablation)

**Batch động** (8 GPU B200, 9 bài toán): nhanh hơn ở 8/9 trường hợp, 0.99×–3.11×. Ví dụ ViT 1: đói việc $S$ giảm từ 76.3% xuống 27.8%, thời gian từ 875.02 s xuống 281.31 s (3.11×), trong khi cả hai cấu hình đều duyệt khoảng 2.58 triệu miền.

**Danh sách cục bộ + work sharing so với D3L** (bộ điều khiển 2D-quadrotor, B200, sức chứa batch đầy 120,000 miền):

| GPU | Thời gian BaB (cục bộ / D3L) | Số lần gọi batch (cục bộ / D3L) | Batch thiếu đầy (cục bộ / D3L) |
|:--:|---|---|---|
| 8 | 7,022.5 s / 6,904.3 s | 30,840 / 26,814 | 19.72% / 0.70% |
| 32 | 1,934.0 s / 1,767.7 s | 41,598 / 27,017 | 49.75% / 2.70% |

Cả hai cấu hình đều duyệt 3.205 tỷ miền ở 32 GPU.

**Activation split, cả hai cùng dùng giới hạn động** (số lần danh sách cục bộ chậm hơn D3L, trung bình nhân):

| GPU (máy) | CIFAR-100 | TinyImageNet | ViT | Tất cả | Cục bộ chậm hơn | Số lần gọi batch |
|---|:--:|:--:|:--:|:--:|:--:|:--:|
| L40S 9 (1) | 0.96× | 1.08× | 1.36× | 1.12× | 6/9 | 1.82× |
| L40S 18 (2) | 1.10× | 1.27× | 1.28× | 1.21× | 8/9 | 1.91× |
| L40S 27 (3) | 1.48× | 1.14× | 1.69× | 1.42× | 18/18 | 1.97× |
| B200 8 (1) | 0.98× | 0.91× | 1.22× | 1.03× | 4/9 | 2.13× |
| B200 24 (3) | 1.11× | 1.10× | 1.19× | 1.13× | 23/26 | 1.93× |

Trên một máy hai cách gần ngang nhau; càng nhiều máy thì danh sách cục bộ càng tụt lại, và luôn gọi batch khoảng gấp đôi vì mỗi worker chỉ gom được từ mảnh frontier của mình.

**Ngoại lệ:** với input split (bộ điều khiển Lyapunov), miền chỉ 88 B nên danh sách cục bộ + work sharing chỉ chậm hơn D3L trong vòng 1.09×.

**Pipeline bất đồng bộ** (8 GPU B200): giảm thời gian BaB 1.15× (trung bình nhân; 1.02–1.26×), nhanh hơn trên cả 9 bài đã thử. Giai đoạn giải chậm đi 5% do tranh chấp, nên lợi ích chủ yếu đến từ việc chồng lấn: tốc độ xử lý miền tăng 1.12×, số miền phải duyệt giảm 1.025×.

## Liên quan
- [[CROWN và α-CROWN (lan truyền chặn tuyến tính)]]
- [[Branch-and-Bound trong kiểm chứng mạng nơ-ron]]
- [[Distributed αβ-CROWN]]
- [[Objective-Parallel CROWN và Parallel α-CROWN]]