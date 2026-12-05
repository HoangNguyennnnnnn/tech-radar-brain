---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- CodeAct (+ BM25)
- CodeAct with BM25
- CodeAct (+ sub-calls)
summary: "CodeAct là tác nhân thực thi mã trong vòng lặp ReAct, cung cấp trực tiếp prompt của người dùng cho Large Language Model."
---

# CodeAct

CodeAct là một tác nhân có thể thực thi mã trong vòng lặp ReAct nhưng không đẩy prompt của người dùng vào môi trường mã mà cung cấp trực tiếp cho [[Large Language Model|LM]].

## Tổng quan về Kiến trúc và Vận hành

CodeAct là một tác nhân (agent) có khả năng thực thi mã trong vòng lặp ReAct truyền thống, tuy nhiên nó không đẩy prompt của người dùng vào môi trường mã mà cung cấp trực tiếp cho [[Large Language Model|LM]]. 

Khi được tích hợp với công cụ tìm kiếm, cụ thể là **CodeAct with [[Thuật toán — BM25|BM25]]**, hệ thống cho phép thực thi mã Python và tìm kiếm thông tin trong tài liệu thông qua truy xuất BM25. Quy trình hoạt động của CodeAct tuân theo định dạng mỗi bước gồm `THINK` để lập luận và `ACT` để thực hiện hành động (thực thi mã hoặc `SEARCH`).

Để đánh giá năng lực của các hệ thống, các nghiên cứu cũng xem xét các baseline mới bao gồm **ReAct w/ [[GPT-5]] + BM25** (đây là biến thể của CodeAct nhưng không có môi trường code) và **GPT-5 + pre-query BM25**.

## Hiệu suất Thực nghiệm và Chi phí API

Dưới đây là bảng so sánh kết quả hiệu suất và chi phí API trung bình của các biến thể CodeAct trên các benchmark khác nhau như [[LongBench-v2 CodeQA|CodeQA]], [[BrowseComp-Plus|BrowseComp+ (1K)]], [[OOLONG]], và [[OOLONG|OOLONG-Pairs]]:

| Biến thể CodeAct | Benchmark | Kết quả điểm số | Chi phí API trung bình (USD) |
| :--- | :--- | :--- | :--- |
| CodeAct (+ BM25) | CodeQA | 22.0* | $0.06 \pm 0.08$ |
| CodeAct (+ BM25) | BrowseComp+ (1K) | 51.0 | $0.71 \pm 1.20$ |
| CodeAct (+ BM25) | OOLONG | 38.0 | $0.61 \pm 1.06$ |
| CodeAct (+ BM25) | OOLONG-Pairs | 24.7 | $0.75 \pm 0.43$ |
| CodeAct (+ sub-calls) | OOLONG-Pairs | 28.4 | $1.11 \pm 0.62$ |