---
type: concept
aliases:
- Card File System
source_count: 2
sources:
- Zettelkasten
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
status: draft
summary: Hệ thống quản lý tri thức cá nhân sử dụng các thẻ thông tin liên kết với
  nhau để phục vụ nghiên cứu và viết lách.
tags:
- type/concept
updated: '2026-12-06'
---

# Zettelkasten

Hệ thống ghi chép và [[Personal Knowledge Management|quản lý tri thức cá nhân]] sử dụng các thẻ thông tin vật lý hoặc điện tử để phục vụ nghiên cứu và viết lách.

Zettelkasten là một hệ thống ghi chép và [[Personal Knowledge Management|quản lý tri thức cá nhân]] ([[Personal Knowledge Management]]) được ứng dụng rộng rãi trong nghiên cứu, học tập và viết lách, có mối liên hệ mật thiết với các phương pháp tổ chức hiện đại như [[Personal Knowledge Management]] và Zettelkasten.

Phương pháp quản lý ghi chú nguyên tử (atomic note) tạo mạng lưới tri thức liên kết linh hoạt, là nguồn cảm hứng cho các hệ thống trí nhớ nhân tạo như [[A-MEM (Agentic Memory)]].

## Aliases / Tên gọi khác
- *Slip‑box* (tiếng Anh)  
- *Note‑box*  
- *Hộp ghi chú* (tiếng Việt)  
- *Phương pháp ghi chú nguyên tử*  

## Cấu trúc Thẻ và Lưu trữ Thông tin

Hệ thống này bao gồm một tập hợp các thẻ thông tin nhỏ được lưu trữ trên các dạng vật liệu gọi là Zetteln, các mảnh giấy nhỏ (paper slips), hoặc các thẻ cứng (cards). Mỗi thẻ trong Zettelkasten chứa đựng các ý tưởng hoặc tri thức cô đọng, phục vụ cho việc tổng hợp thông tin dài hạn tương tự các nguyên lý trong [[Long-Term Memory (AI)]] và các cấu trúc [[Knowledge base]].

## Cơ chế Liên kết và Siêu dữ liệu

Các Zetteln, mảnh giấy hay thẻ ghi chú này không tồn tại đơn lẻ mà có thể được liên kết chặt chẽ với nhau thông qua các tiêu đề chủ đề (subject headings) hoặc các siêu dữ liệu (metadata) khác như hệ thống số đánh dấu (numbers) và các thẻ nhãn (tags). Cách tiếp cận này tạo tiền đề cho việc xây dựng mạng lưới tri thức phi tập trung, tương tự cách [[Obsidian (software)]] hoặc các cấu trúc đồ thị trong [[Knowledge Graph]] hoạt động trong hệ sinh thái [[LLM Wiki Pattern by Andrej Karpathy]].

Zettelkasten, còn được gọi là *slip‑box* hoặc *note‑box*, là một phương pháp **ghi chú nguyên tử** trong đó mỗi ghi chú (hoặc “zettel”) được lưu trữ độc lập và có thể **liên kết** với các ghi chú khác thông qua các **đường dẫn (links)**. Kiến trúc này cho phép một **điểm tri thức** xuất hiện đồng thời trong nhiều “box” (hoặc “folder”) khác nhau, tạo ra một **mạng lưới phi tuyến** các ý tưởng có khả năng **tự động sinh ra mô tả ngữ cảnh** khi các liên kết được kích hoạt.

## Nguyên tắc cốt lõi (áp dụng trong A‑MEM)

1. **Ghi chú nguyên tử** – mỗi ký ức được mã hoá thành một “note” nhỏ, độc lập, có thể được truy xuất riêng rẽ.  
2. **Liên kết động** – các note được kết nối bằng các **đường dẫn (links)**, cho phép một ký ức hiện diện trong nhiều “box” đồng thời và tạo ra **ngữ cảnh liên quan** một cách tự động.  
3. **Lập chỉ mục và cập nhật liên kết** – hệ thống sử dụng các **cơ chế indexing** để nhanh chóng tìm ra các note liên quan, đồng thời **cập nhật các liên kết** khi kiến thức mới được thêm vào, duy trì một **mạng lưới tri thức liên tục mở rộng**.

Nhờ tính **động** và **linh hoạt** của Zettelkasten, các hệ thống trí nhớ nhân tạo đã có thể **mượn mô hình này** để xây dựng các **độ nhớ agentic**. Cụ thể, [[A-MEM (Agentic Memory)]] áp dụng ba nguyên tắc trên để **tự động tạo mô tả ngữ cảnh**, **đảm bảo các ký ức tồn tại đồng thời** trong nhiều “box”, và **nâng cao khả năng truy hồi (retrieval)** cũng như **tái sử dụng tri thức** trong các tác vụ LLM.

## Liên quan
- [[Tong-quan-ve-MCP-Second-Brain]]
- [[Knowledge Base và Hệ Chuyên gia]]
- [[LLM Wiki Pattern by Andrej Karpathy]]