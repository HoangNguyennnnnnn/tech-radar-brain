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
- Objective-Parallel CROWN
- Parallel CROWN
- Parallel α-CROWN
- Parallel alpha-CROWN
summary: "Chạy CROWN/α-CROWN trên nhiều GPU bằng cách chia các hàng mục tiêu chặn; α-CROWN thêm gradient checkpointing theo lượt và chia α + optimizer state"
---

# Objective-Parallel CROWN và Parallel α-CROWN

Hai thành phần của [[Distributed αβ-CROWN]] dùng để chạy **một** phép tính [[CROWN và α-CROWN (lan truyền chặn tuyến tính)|CROWN / α-CROWN]] trên nhiều GPU. Theo tác giả, đây là bản song song nhiều GPU đầu tiên của CROWN **chính xác** và của α-CROWN ([arXiv 2612.06067](https://arxiv.org/abs/2612.06067)).

## Vì sao không dùng cách song song hoá của LLM

Các kỹ thuật song song quen thuộc (như với LLM) chia phép tính xuôi/ngược của chính mạng. Nhưng nút thắt của CROWN là lan truyền **ma trận A**, theo một mẫu đệ quy đặc biệt. Nghiên cứu trước (Vorobyov & Ilyushin, 2026) mang tensor parallelism sang CROWN nhưng chỉ song song được một bản CROWN **không chính xác, yếu hơn**, và khả năng mở rộng hạn chế.

## Objective-Parallel CROWN

**Ý chính:** mỗi hàng ma trận A (một mục tiêu chặn) lan truyền độc lập với các hàng khác, nên chia các hàng cho nhiều GPU.

- $G$ GPU chia $m$ mục tiêu thành $G$ phần, mỗi GPU nhận $m/G$ hàng và lan truyền riêng. Sau bước concretize, kết quả được gom bằng **AllGather**.
- **Trọng số mạng được nhân bản trên mọi GPU**, vì chúng không phải nút thắt bộ nhớ: ma trận A mới chiếm phần lớn, mỗi ma trận có $B\times m$ hàng.
- **Giao tiếp rất ít:** chỉ gửi ma trận A ban đầu và chặn cuối cùng, không gửi các ma trận A trung gian. Các lượt tính chặn trung gian bắt đầu từ ma trận đơn vị nên không cần gửi ma trận ban đầu. Chặn trung gian sau AllGather có sẵn trên mọi GPU cho lượt sau dùng.
- **Chia khúc (chunk):** mỗi GPU lan truyền các mục tiêu của mình theo từng khúc $k$, và ma trận A chỉ tồn tại tạm thời (bị thay sau khi lan truyền xong một bước).
- Kết quả trùng CROWN một GPU, chỉ sai khác do sai số dấu phẩy động.

**Bộ nhớ đỉnh mỗi GPU:**

$$M_{\text{CROWN}}=M_{\text{net}}+M_{\text{bounds}}+\max_{s}M_{s}(k)$$

$M_{\text{net}}$ (trọng số) và $M_{\text{bounds}}$ (chặn trung gian) được nhân bản; $M_s(k)$ là bộ nhớ đỉnh của một khúc trong lượt $s$. **Không số hạng nào phụ thuộc số GPU $G$**: thêm GPU làm mỗi GPU có ít khúc hơn, nên nhanh hơn nhưng không giảm đỉnh bộ nhớ. Kích thước khúc $k$ mới quyết định đỉnh.

## Parallel α-CROWN

α-CROWN khó hơn vì hai lý do:

1. Tham số $\alpha$ cần gradient, nên ma trận A tạm thời phải được giữ lại cho lượt tính ngược.
2. Ma trận A của **mọi** lượt phải sống cùng lúc, không phải từng lượt một như CROWN. Số lượt bằng số lớp phi tuyến, nên bộ nhớ trở nên quá lớn.

**Giải pháp:**

- **Chia $\alpha$:** $\alpha$ riêng của từng mục tiêu được cắt theo GPU, kèm gradient và optimizer state. $\alpha$ dùng chung (cho cả một lượt trung gian hay một kênh tích chập) được nhân bản, và gradient của nó được cộng bằng **All-Reduce**.
- **Gradient checkpointing theo từng lượt:** chỉ lưu chặn tại các điểm checkpoint và giữ đồ thị vi phân của **một** lượt tại một thời điểm. Đi từ loss, vi phân lượt cuối, rồi đi ngược qua các lượt trước. Tại mỗi checkpoint: cộng mọi gradient đến, All-Reduce giữa các GPU, tính lại và vi phân lượt đó theo từng khúc, rồi giải phóng đồ thị. Ý tưởng lấy từ gradient checkpointing (Chen et al., 2016) và tensor rematerialization (Jain et al., 2020). Cái giá: mỗi vòng lặp tính lại mỗi lượt trung gian một lần.

**Bộ nhớ đỉnh mỗi GPU:**

$$M_{\alpha\text{-CROWN}}=M_{\text{net}}+M_{\text{bounds}}+M_{\alpha}^{\text{dup}}+\frac{M_{\alpha}^{\text{sliced}}}{G}+\max_{s}M^{\alpha}_{s}(k)$$

Chỉ số hạng $\alpha$ bị cắt giảm khi thêm GPU; phần còn lại do mạng và kích thước khúc $k$ quyết định. Gradient trùng với α-CROWN một GPU, chỉ khác thứ tự cộng dấu phẩy động. Ngoài phần giao tiếp của Parallel CROWN, mỗi vòng chỉ All-Reduce gradient của $\alpha$ nhân bản và gradient tích luỹ tại biên; ma trận A không bao giờ được gửi qua mạng.

**Thực nghiệm xác nhận công thức:** trên VGGNet, mỗi lần gấp đôi số GPU, bộ nhớ $\alpha$ mỗi GPU giảm 40–48%, còn phần đỉnh khác chỉ đổi tối đa 2.9 GiB. Phép tối ưu biến chặn dưới âm ban đầu thành chứng nhận dương sau 11–20 lần cập nhật tham số, và chặn dưới tăng ở mọi lần cập nhật. Bảng kết quả đầy đủ nằm ở [[Distributed αβ-CROWN]].

## Liên quan

- [[CROWN và α-CROWN (lan truyền chặn tuyến tính)]]
- [[Distributed αβ-CROWN]]
- [[Scalable Branch-and-Bound (D3L)]]
- [[Kiểm chứng mạng nơ-ron]]