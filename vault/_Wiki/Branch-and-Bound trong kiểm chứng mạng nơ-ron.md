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
- BaB
- Branch-and-bound (NNV)
- Nhánh và cận (kiểm chứng)
summary: "Chia miền đầu vào/kích hoạt thành miền nhỏ hơn cho chặn chặt hơn, tạo cây tìm kiếm tới khi mọi miền được chứng nhận hoặc tìm thấy phản ví dụ"
---

# Branch-and-Bound trong kiểm chứng mạng nơ-ron

**Branch-and-bound (BaB)** giải những tính chất mà một lần tính chặn (ví dụ bằng [[CROWN và α-CROWN (lan truyền chặn tuyến tính)|CROWN]]) còn bỏ ngỏ. Nó chia miền đầu vào hoặc miền kích hoạt thành các **miền (domain)** nhỏ hơn, nơi chặn chặt hơn. BaB là thành phần giúp [[Kiểm chứng mạng nơ-ron|kiểm chứng]] đạt tính đầy đủ (completeness) trên bài toán khó ([arXiv 2612.06067](https://arxiv.org/abs/2612.06067)).

> [!tip] Ví von (không từ nguồn)
> Muốn chứng minh cả cánh đồng không có mìn mà máy dò báo "không chắc", ta chia cánh đồng thành ô nhỏ và dò lại từng ô. Ô nào sạch thì gạch, ô nào vẫn "không chắc" thì chia tiếp.

## Cách chạy

Mỗi lần chia thêm một ràng buộc đầu vào hoặc kích hoạt, nên các miền tạo thành **cây tìm kiếm** có gốc là $\mathcal{X}$. Một worker BaB chạy theo từng bước:

1. Lấy một lô miền chưa giải quyết.
2. Chia chúng, rồi tính chặn cho tất cả miền con trong **một lô GPU**.
3. Miền con nào thỏa tính chất (ví dụ chặn dưới không âm) thì **cắt tỉa**; còn lại đưa vào **frontier**, tập các miền chưa giải quyết.
4. Thứ tự duyệt quyết định bước sau lấy miền nào.

Kiểm chứng thành công khi frontier rỗng; một phản ví dụ hợp lệ thì bác bỏ tính chất. αβ-CROWN bản tuần tự lấy miền theo thứ tự LIFO (miền mới nhất trước).

## Hai kiểu chia

- **Input split:** chia miền đầu vào. Mỗi miền chỉ nặng khoảng 88 B (ví dụ khi kiểm chứng bộ điều khiển Lyapunov).
- **Activation split:** chia theo trạng thái kích hoạt của nơ-ron. Mỗi miền mang theo chặn, độ dốc và lịch sử chia, tổng từ 19 KB đến 1.45 MB.

## Vì sao khó chạy trên nhiều GPU

Bài báo nêu ba đặc tính của loại tải này:

1. **Không đoán trước được:** cây chỉ lộ ra lúc chạy, các nhánh đóng ở độ sâu khác nhau. Một miền có thể xong sau một lần chia, miền khác mở ra cả cây con hàng nghìn miền, và hiếm khi phân biệt được trước.
2. **Frontier co giãn:** số miền sẵn sàng để tính thay đổi liên tục theo thời gian.
3. **Dữ liệu nặng:** mỗi miền mang chặn và ràng buộc chia, nên phải chuyển nhiều dữ liệu giữa frontier và GPU.

Hệ quả là mất cân bằng tải giữa các worker. Theo bài báo, việc mở rộng BaB cho kiểm chứng mạng nơ-ron trên hệ phân tán nhiều GPU trước đó chưa được nghiên cứu. Lời giải của họ: [[Scalable Branch-and-Bound (D3L)]].

## Liên quan

- [[Kiểm chứng mạng nơ-ron]]
- [[CROWN và α-CROWN (lan truyền chặn tuyến tính)]]
- [[Scalable Branch-and-Bound (D3L)]]
- [[Distributed αβ-CROWN]]