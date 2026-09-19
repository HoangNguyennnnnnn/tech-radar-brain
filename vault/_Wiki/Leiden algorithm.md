---
aliases:
- Leiden
- Thuật toán Leiden
source_count: 3
sources:
- '[[Leiden_algorithm|Wikipedia: Leiden algorithm]]'
- 00_Inbox\Leiden_algorithm.md
- '[[Leiden_algorithm|Leiden algorithm]]'
status: review
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Thuật toán phát hiện cộng đồng cải tiến từ Louvain, giúp khắc phục các vấn đề về cấu trúc rời rạc và giới hạn độ phân giải trong mạng lưới."
---

# Leiden algorithm

Thuật toán Leiden là một cải tiến của Louvain algorithm do Traag et al. phát triển tại Đại học Leiden nhằm khắc phục các điểm yếu về cấu trúc cộng đồng rời rạc và giới hạn độ phân giải.

## Phương pháp và Cải tiến cốt lõi

Thuật toán Leiden là một phương pháp phát hiện cộng đồng ([[Community Detection (GraphRAG)]]) được phát triển bởi Traag et al. tại Đại học Leiden. Phương pháp này ra đời như một sự cải tiến trực tiếp và sửa đổi từ [[Louvain community detection|phương pháp Louvain]], vốn được sử dụng rộng rãi để tối ưu hóa độ mô-đun hóa (modularity) khi trích xuất các cộng đồng từ các cấu trúc mạng lưới [[NetworkX]].

Mặc dù có chung mục tiêu cố gắng tối ưu hóa modularity trong việc trích xuất cộng đồng từ các mạng lưới lớn tương tự như Louvain method, thuật toán Leiden khắc phục triệt để các vấn đề cốt lõi vốn tồn tại trong Louvain algorithm. Cụ thể, các vấn đề được giải quyết bao gồm hiện tượng hình thành các cộng đồng kết nối kém (poorly connected communities) và hiện tượng giới hạn độ phân giải (resolution limit) của độ mô-đun hóa, đảm bảo tính liên thông chặt chẽ hơn trong mỗi cụm được phân chia trước khi tích hợp vào hệ thống [[Graph database]] hoặc [[Microsoft GraphRAG]].