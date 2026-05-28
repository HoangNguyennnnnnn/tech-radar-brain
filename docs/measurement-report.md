# Measurement Report — Second Brain

**Ngày chạy:** 2026-05-28  
**Vault:** 18 notes  
**Tóm tắt:** 5 đạt · 0 chưa đạt · 0 N/A

> **Lưu ý đọc số.** Nhóm **Cấu trúc** là proxy rẻ-deterministic (format, coverage, latency) — đo *cái dễ đo*, không phải chất lượng AI thật sự. Nhóm **Ngữ nghĩa** dùng LLM-as-judge để đo chất lượng output (chỉ chạy khi `sb measure --semantic`). Trên seed vault nhỏ, các con số mang tính tham khảo; chất lượng thật cần vault lớn + `--semantic` chạy nhiều lần.

## Cấu trúc (proxy metrics)

| Chỉ số | Giá trị | Target | Kết quả | Ghi chú |
|---|---|---|---|---|
| Tỷ lệ tái sử dụng kiến thức | **94.4%** | > 40% | ✅ | 17/18 note có wikilink nội bộ |
| Tốc độ tìm kiếm | **36 ms** | < 30 000 ms | ✅ | Avg 36 ms trên 3 truy vấn |
| Độ chính xác auto-tag | **97.5%** | > 80% | ✅ | 39/40 tag đúng namespace |
| PKG Coverage | **94.4%** | > 70% | ✅ | 17/18 note vault có trong Neo4j |
| Retrieval precision (top-5) | **92.3%** | > 60% | ✅ | 12/13 related notes nằm trong top-5 cosine |

## Ngữ nghĩa (LLM-as-judge)

_(không có chỉ số nào — chạy `sb measure --semantic` để bật.)_

## Chi tiết từng chỉ số

### Tỷ lệ tái sử dụng kiến thức  _(structural)_
- **Giá trị:** 94.4%
- **Target:** > 40%
- **Kết quả:** ✅ Đạt
- **Ghi chú:** 17/18 note có wikilink nội bộ

### Tốc độ tìm kiếm  _(structural)_
- **Giá trị:** 36 ms
- **Target:** < 30 000 ms
- **Kết quả:** ✅ Đạt
- **Ghi chú:** Avg 36 ms trên 3 truy vấn

### Độ chính xác auto-tag  _(structural)_
- **Giá trị:** 97.5%
- **Target:** > 80%
- **Kết quả:** ✅ Đạt
- **Ghi chú:** 39/40 tag đúng namespace

### PKG Coverage  _(structural)_
- **Giá trị:** 94.4%
- **Target:** > 70%
- **Kết quả:** ✅ Đạt
- **Ghi chú:** 17/18 note vault có trong Neo4j

### Retrieval precision (top-5)  _(structural)_
- **Giá trị:** 92.3%
- **Target:** > 60%
- **Kết quả:** ✅ Đạt
- **Ghi chú:** 12/13 related notes nằm trong top-5 cosine

---
*Tự động tạo bởi `scripts/measure.py` ngày 2026-05-28.*
