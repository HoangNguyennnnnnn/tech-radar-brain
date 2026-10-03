---
type: entity
aliases:
- memcached
- In praise of memcached blog post
source_count: 1
sources:
- 2026-06-23_In_praise_of_memcached
status: draft
tags:
- type/entity
updated: '2026-10-04'
summary: Memcached là hệ thống cache đối tượng trong bộ nhớ, phân tán, mã nguồn mở;
  không lưu xuống đĩa và không có clustering tích hợp, nên vận hành đơn giản hơn Redis
  khi chỉ cần một cache.
---

# Memcached

**Memcached** là hệ thống cache đối tượng trong bộ nhớ (distributed memory object caching system) miễn phí, mã nguồn mở, hiệu năng cao, tổng quát nhưng nhắm tới việc tăng tốc ứng dụng web động bằng cách giảm tải cho database. Trang này tóm tắt bài [In praise of memcached](https://jchri.st/blog/in-praise-of-memcached/) (jc's blog, 2/6/2026) — lập luận của một người làm vận hành vì sao chọn memcached thay vì Redis khi chỉ cần một cache.

## Vấn đề với Redis khi dùng làm cache

- `cache.set("key", "value")` là abstraction rất dễ dùng — dễ hơn `INSERT INTO table VALUES ('key', 'value')` — nên dần dần mọi người coi **RE**mote **DI**ctionary **S**erver như một thứ luôn có mặt, lưu dữ liệu bền vững, tức là một **database**.
- Đội vận hành không biết điều này, nên hệ thống cảnh báo cũng không biết — vì ai cũng giả định cache là thứ dễ mất (volatile).
- Người ta chỉ phát hiện khi đụng vào Redis: nâng cấp, chuyển node, hay hỏng ổ đĩa. Lúc đó thường đã quá muộn: Redis đã quấn chặt vào ứng dụng, không gỡ ra được, và phải chăm nó như "thú cưng".
- Tác giả nhấn mạnh: vấn đề không phải Redis thiếu persistence, mà là Redis được đưa vào stack **như một cache** và được vận hành với giả định mọi người dùng nó như cache.

## Vì sao memcached dễ vận hành hơn

- **Sập server không làm sập ứng dụng:** thư viện client thường bỏ qua lỗi kết nối — một lệnh `get` đơn giản sẽ trả giá trị mặc định (hoặc `None`) nếu server không chạy.
- **"Clustering" nằm ở phía client:** memcached không có clustering tích hợp. Muốn "cluster", ta cấu hình thư viện client với nhiều URL; client chọn instance đích bằng cách **băm khoá** (hashing the key). Khi phát hiện một instance chết, client gỡ node đó khỏi bộ băm, và sau một thời gian tự thử kết nối lại để dùng lại node đó.
- **Không lưu xuống đĩa:** nên không có bài toán persistence, và có thể lập lịch chạy như một workload stateless ở bất cứ đâu.
- **Nhẹ:** có thể chạy hàng chục instance với cache ~64 MB mỗi cái mà gần như không tốn overhead.
- Framework như Django hỗ trợ cache dạng cắm-rút (pluggable), đổi backend cache dễ dàng.

Không điều nào ở trên là không làm được với Redis — chỉ là kiến trúc memcached nghiêng hẳn về các hướng này, nên về mặt vận hành đơn giản hơn nhiều.

## Lời khuyên kèm theo

Nhiều vấn đề "database chậm quá" thực ra bắt đầu từ "query chậm" hoặc "thiếu index" — trước khi thêm cache, hãy giúp lập trình viên tối ưu truy vấn.

## Liên quan
- [[Redis]]
- [[Embedding Cache]]