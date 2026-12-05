---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
updated: '2026-12-06'
status: draft
source_count: 1
summary: "Chi tiết về các họ tác vụ, hệ thống kỹ năng và cơ chế quản lý Tool Buffer trong luồng xử lý ARC-AGI Stream."
aliases: []
---

# ARC-AGI Stream Task Families and Tool Buffer

Chi tiết về các họ tác vụ (task families), hệ thống kỹ năng (skills), và cơ chế quản lý Tool Buffer/Memory trong luồng xử lý [[ARC-AGI Stream]].

## Task Families và Logic Lựa chọn

Trong hệ thống [[ARC-AGI Stream]], các tác vụ được phân loại thành các family dựa trên cơ chế lựa chọn đối tượng:

| Family | Loại (Type) | Mô tả logic lựa chọn |
| :--- | :--- | :--- |
| `detect_largest_objects_select` | Intrinsic (size extremum) | Chọn đối tượng lớn nhất theo số lượng cell; nếu bằng nhau thì chọn tất cả. |
| `detect_key_marker_rule` | Global conditional cue | Lựa chọn toàn cục kiểu all-or-none dựa trên màu của cell góc trên bên trái. |
| `group_by_shape_then_select` | Cross-object relation | Chọn các đối tượng thuộc nhóm có tần suất hình dạng cao nhất (shape-frequency mode group). |
| `detect_inside_frame_relation` | Spatial containment | Chọn các đối tượng nằm hoàn toàn bên trong một khung rỗng (hollow frame). |
| `compose_horizontal` | Cross-grid structure | Xử lý cấu trúc hai panel bằng cách lấy sub-scene bên trái hoặc bên phải của đầu vào. |

## ARC Palette và Hệ thống Kỹ năng (Skills)

Hệ thống màu ARC quy định màu $0$ (đen) đại diện cho nền, trong khi các màu từ $1$ đến $9$ đại diện cho các pixel của đối tượng. Để thao tác trên các đối tượng này, hệ thống sử dụng các skill sau:

*   **Thao tác cơ bản:**
    *   `keep`: Giữ nguyên các đối tượng được chọn và xóa các đối tượng không được chọn thành nền.
    *   `recolor`: Tô lại mỗi đối tượng được chọn bằng một màu mới duy nhất.
    *   `hollow`: Xóa phần bên trong của mỗi đối tượng được chọn, chỉ giữ lại viền ngoài.
*   **Thao tác hình học và vị trí:**
    *   `border`: Vẽ một viền dày một cell xung quanh mỗi đối tượng được chọn.
    *   `translate`: Dịch chuyển mỗi đối tượng được chọn theo một offset cố định.
    *   `flip_horizontal`: Lật gương mỗi đối tượng được chọn bên trong bounding box của nó.
    *   `mark_center`: Đánh dấu cell trọng tâm (centroid) của mỗi đối tượng được chọn bằng một màu marker.

## Cấu trúc Tool Buffer và Hệ thống Solver

Hệ thống vận hành thông qua việc kết hợp nhiều thành phần bộ đệm trong một lần gọi (single call) để tạo ra Solver prompt.

### Tool Buffer và Helpers
Tool Buffer cung cấp các hàm helper được định nghĩa theo từng skill, dùng để tạo mã giải bài (solver code) ground-truth và hỗ trợ LLM solver trong quá trình inference. Các hàm này được inlined vào Tool Buffer block (mục B.1 và B.7), bao gồm:
`apply_border`, `apply_flip_horizontal`, `apply_hollow`, `apply_mark_center`, `apply_op_per_object`, `apply_recolor`, `apply_translate`, và `extract_objects`.

### Quản lý Bộ đệm (Buffers)
*   **History Buffer:** Lưu trữ các task-specific trajectories của các tác vụ trước đó để làm tham chiếu pattern. Có dung lượng (capacity) là $50$, hoạt động theo cơ chế FIFO; mỗi entry chứa một cặp IO cùng mã giải bài.
*   **Strategy Memory:** Có dung lượng không giới hạn (unbounded).
*   **Solver Prompt:** Được phát hành một lần cho mỗi task, bao gồm: 10 ví dụ IO, bộ nhớ chiến lược hiện có, các chữ ký helper của tool-buffer và bộ đệm lịch sử gần đây.

## Cơ chế Consolidation và Quản lý Chiến lược

Sau khi phản hồi của solver được chấm là đạt (passing), Consolidator decision prompt sẽ được kích hoạt.

### Hành động của Consolidator
Consolidator có ba hành động chính:
1.  **Keep**: Giữ nguyên history và memory.
2.  **Remove**: Loại bỏ các entry trong history thông qua `fn_indices`.
3.  **Strategy extraction**: Trích xuất entry memory chiến lược từ history được chọn, tiêu thụ (consume) các entry đó từ history để chuyển vào strategy memory.

### Quy trình Trích xuất Chiến lược (Strategy Extraction)
Khi thực hiện "Strategy extraction", Consolidator extraction prompt sử dụng strategy buffer hiện tại và $K$ tác vụ đầu vào (mỗi tác vụ gồm mô tả, 5 cặp IO mẫu và mã giải tham chiếu) để tạo ra một strategy buffer thay thế dưới dạng JSON list với ba loại entry:

*   **Retain unchanged**: Giữ nguyên entry cũ.
*   **New**: Yêu cầu có trường `when_to_use`, `solve_strategy` và ít nhất một chỉ số `from_functions` trỏ đến $K$ tác vụ đầu vào.
*   **Merge**: Yêu cầu có trường `when_to_use`, `solve_strategy` và ít nhất một trong hai trường `from_existing` hoặc `from_functions` không được để trống.

**Đặc điểm của các trường dữ liệu:**
*   `when_to_use`: Mô tả các mẫu hình thị giác/tác vụ (visual/task patterns) như kích thước đầu ra, chuyển động đối tượng, thay đổi màu sắc để kích hoạt memory.
*   `solve_strategy`: Cung cấp chiến lược giải bài chi tiết từng bước, được tổng quát hóa thành quy trình trừu tượng.
*   **Quy tắc nội dung (Content rules):** Thay thế màu sắc cụ thể bằng vai trò ngữ nghĩa (semantic roles) và tọa độ cụ thể bằng các quan hệ tái sử dụng (ví dụ: top-left, center, inside).

Tại mỗi compress step, consolidator trả về strategy memory được viết lại. Một **strategy lineage** được định nghĩa là chuỗi truy vết ngược các con trỏ `from_existing` qua các snapshot cho đến khi gặp loại `kind = new`.

## Thực nghiệm trên GPT-5.4

Trong thực nghiệm ARC-AGI, mô hình [[GPT-5]].4 đóng vai trò vừa là solver vừa là consolidator, chạy trên pool 200 task thuộc sáu gia đình. Kết quả ghi nhận hiện tượng **Single-family playbook collapse**: sau 10 lượt (tương đương 190 bước) với 19 task thuộc sáu gia đình, bộ nhớ của GPT-5.4 bị nén sụp đổ, chỉ còn duy nhất một entry bao gồm `inside-frame` kết hợp với `hollow strategy`.