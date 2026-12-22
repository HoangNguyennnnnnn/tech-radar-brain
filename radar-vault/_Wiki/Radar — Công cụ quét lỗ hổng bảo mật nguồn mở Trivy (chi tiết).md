---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-17
---

# Công cụ quét lỗ hổng bảo mật nguồn mở Trivy — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ quét lỗ hổng bảo mật nguồn mở Trivy]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

[[Radar — Công cụ quét lỗ hổng bảo mật nguồn mở Trivy|Trivy]] là giải pháp kiểm tra an ninh mạng mã nguồn mở hàng đầu trong hệ sinh thái [[Radar — Công cụ quét lỗ hổng bảo mật nguồn mở Trivy|DevSecOps]]. Công cụ cho phép quét đa dạng đối tượng bao gồm: Container Image, hệ thống tệp cục bộ, Git repository từ xa, máy ảo và cụm máy chủ Kubernetes.

Về năng lực phát hiện, [[Radar — Công cụ quét lỗ hổng bảo mật nguồn mở Trivy|Trivy]] phân tích các gói phần mềm hệ điều hành và phụ thuộc để xuất danh mục [[Radar — Công cụ quét lỗ hổng bảo mật nguồn mở Trivy|SBOM]], đối chiếu các [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]] bảo mật theo mã CVE, rà soát lỗi cấu hình trong các tệp Infrastructure as Code (IaC), cũng như truy tìm các token hay password vô tình nộp lên git. Người dùng có thể dễ dàng cài đặt [[Radar — Công cụ quét lỗ hổng bảo mật nguồn mở Trivy|Trivy]] qua Homebrew, [[Radar — Công cụ phát triển & Hạ tầng phần mềm|Docker]] image hoặc tệp nhị phân tải trực tiếp.

---

## Nguồn (1)
- [[2026-12-17_radar_aquasecuritytrivy|aquasecurity/trivy]] · [link](https://github.com/aquasecurity/trivy)