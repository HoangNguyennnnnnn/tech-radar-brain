---
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/dev
- case
type: guide
updated: '2026-07-24'
---

> [[Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách)]] · trước: [[Case 1 — ADD (khái niệm mới)]] · sau: [[Case 3 — Re-ingest (ghi đè trang của nguồn)]]

## Tình huống
Xảy ra khi một **nguồn tri thức KHÁC** (URL hoặc file mới) cung cấp thông tin về một khái niệm đã có trang trong Wiki. Mục tiêu là tích luỹ thông tin (enrichment), tuyệt đối KHÔNG được ghi đè làm mất fact cũ.

## Cơ chế phát hiện
Hệ thống sử dụng hàm `resolve_action` để xác định:
1.  `action`: `"update"` (Tiêu đề trang đã tồn tại trong cơ sở dữ liệu).
2.  `src_link`: Kiểm tra link của nguồn đang nạp. Nếu `src_link` **chưa** nằm trong danh sách `sources` của trang hiện tại $\implies$ Xác định đây là nguồn bổ sung (Merge).

## Quy trình xử lý — `merge_page()`
Đây là một primitive (thao tác cơ bản) an toàn trong `wiki.py`:
- **Hợp nhất nguồn:** Thực hiện phép toán Union trên tập hợp `sources`: $sources_{new} = sources_{old} \cup \{src\_link\}$.
- **Cập nhật định lượng:** Tăng biến `source_count` lên $+1$.
- **Tích hợp nội dung:** 
    - Giữ nguyên toàn bộ thân bài cũ.
    - Tích hợp thông tin mới vào các mục tương ứng hoặc thêm vào cuối trang. 
    - *Lưu ý:* Agent thực hiện `wiki_save` có nhiệm vụ dọn dẹp, gộp các đoạn trùng nghĩa và xóa các tiêu đề tạm như "## Cập nhật [ngày]" để đảm bảo tính liền mạch.

## Ví dụ kỹ thuật (GraphRAG)
Giả sử trang [[GraphRAG]] đã có sẵn:
- **Fact cũ:** "Ra mắt năm 2024 bởi Microsoft".
- **Nguồn mới nạp:** "Ứng dụng mạnh trong QA doanh nghiệp".
- **Kết quả sau Merge:**
    - Cả hai fact trên đều tồn tại.
    - `source_count`: 2.
    - Trạng thái: `merged`.

## Thành phần hệ thống
- **Hàm thực thi:** `wiki.merge_page` nằm trong file `wiki.py`.
- **MCP Tool:** `wiki_update`.
- **Logic điều hướng:** Nhánh "nguồn khác" trong quy trình `_write_pages_evolving`.

## Phân biệt với các Case khác
- Khác [[Case 3 — Re-ingest (ghi đè trang của nguồn)]]: Case 3 là cùng một nguồn nạp lại (cần ghi đè bản cũ).
- Khác [[Case 6 — Supersede (claim cũ sai)]]: Case 6 dùng để sửa lỗi sai hoặc thay thế thông tin đã lỗi thời, không phải chỉ bổ sung fact.