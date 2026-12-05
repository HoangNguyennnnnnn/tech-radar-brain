---
type: concept
tags:
- type/concept
sources:
- 2026-10-14_arxiv_240419756_KAN_Kolmogorov-Arnold_Networks
updated: '2026-12-06'
status: draft
source_count: 1
summary: "Tổng hợp bảng số liệu, kết quả thực nghiệm và so sánh hình thái giữa Minimal/Best KAN và MLP."
aliases: []
---

# Kolmogorov-Arnold Networks (KAN) — Bảng số liệu (nguồn) — 1. Các hàm đặc biệt (Special Functions) và Kiểm định hình thái

Phần mở rộng của [[Kolmogorov-Arnold Networks (KAN) — Bảng số liệu (nguồn)]].

*Type: data-reference*
*Summary 1 dòng: Tổng hợp toàn bộ các bảng số liệu, kết quả thực nghiệm, cấu trúc hình thái Minimal/Best KAN, MLP và các công thức liên quan trong nghiên cứu [[Kolmogorov-Arnold Networks (KAN)]].*
*Aliases đa ngữ: KAN Data Source, Kolmogorov-Arnold Networks Metrics.*


Các kết quả so sánh giữa KAN tối thiểu (Minimal KAN), KAN tốt nhất (Best KAN) và Multi-Layer Perceptrons (MLP) trên các hàm đặc biệt được ghi nhận qua các giá trị test RMSE sau:

- **Jacobian elliptic functions**: Minimal KAN shape là $[2,2,1]$ (test RMSE $7.29\times 10^{-3}$), Best KAN shape là $[2,3,2,1,1,1]$ (test RMSE ${\bf 1.33\times 10^{-4}}$), trong khi MLP test RMSE là $6.48\times 10^{-4}$.
- **Incomplete elliptic integral of the first kind**: Minimal KAN shape là $[2,2,1,1]$ (test RMSE $1.00\times 10^{-3}$), Best KAN shape là $[2,2,1,1,1]$ (test RMSE ${\bf 1.24\times 10^{-4}}$), MLP test RMSE là $5.52\times 10^{-4}$.
- **Incomplete elliptic integral of the second kind**: Minimal KAN shape là $[2,2,1,1]$ (test RMSE $8.36\times 10^{-5}$), Best KAN shape là $[2,2,1,1]$ (test RMSE ${\bf 8.26\times 10^{-5}}$), MLP test RMSE là $3.04\times 10^{-4}$.
- **Bessel function of the first kind**: Minimal KAN shape là $[2,2,1]$ (test RMSE $4.93\times 10^{-3}$), Best KAN shape là $[2,3,1,1,1]$ (test RMSE ${\bf 1.64\times 10^{-3}}$), MLP test RMSE là $5.52\times 10^{-3}$.
- **Bessel function of the second kind**: Minimal KAN shape là $[2,3,1]$ (test RMSE $1.89\times 10^{-3}$), Best KAN shape là $[2,2,2,1]$ (test RMSE ${\bf 1.49\times 10^{-5}}$), MLP test RMSE là $3.45\times 10^{-4}$.
- **Modified Bessel function of the second kind**: Minimal KAN shape là $[2,1,1]$ (test RMSE $4.89\times 10^{-3}$), Best KAN shape là $[2,2,1]$ (test RMSE ${\bf 2.52\times 10^{-5}}$), MLP test RMSE là $1.67\times 10^{-4}$.
- **Modified Bessel function of the first kind**: Minimal KAN shape là $[2,4,3,2,1,1]$ (test RMSE $9.28\times 10^{-3}$), Best KAN shape là $[2,4,3,2,1,1]$ (test RMSE ${\bf 9.28\times 10^{-3}}$), MLP test RMSE là $1.07\times 10^{-2}$.
- **Associated Legendre function $(m=0)$**: Minimal KAN shape là $[2,2,1]$ (test RMSE $5.25\times 10^{-5}$), Best KAN shape là $[2,2,1]$ (test RMSE ${\bf 5.25\times 10^{-5}}$), MLP test RMSE là $1.74\times 10^{-2}$.
- **Associated Legendre function $(m=1)$**: Minimal KAN shape là $[2,4,1]$ (test RMSE $6.90\times 10^{-4}$), Best KAN shape là $[2,4,1]$ (test RMSE ${\bf 6.90\times 10^{-4}}$), MLP test RMSE là $1.50\times 10^{-3}$.
- **Associated Legendre function $(m=2)$**: Minimal KAN shape là $[2,2,1]$ (test RMSE $4.88\times 10^{-3}$), Best KAN shape là $[2,3,2,1]$ (test RMSE ${\bf 2.26\times 10^{-4}}$), MLP test RMSE là $9.43\times 10^{-4}$.
- **spherical harmonics $(m=0,n=1)$**: Minimal KAN shape là $[2,1,1]$ (test RMSE $2.21\times 10^{-7}$), Best KAN shape là $[2,1,1]$ (test RMSE ${\bf 2.21\times 10^{-7}}$), MLP test RMSE là $1.25\times 10^{-6}$.
- **spherical harmonics $(m=1,n=1)$**: Minimal KAN shape là $[2,2,1]$ (test RMSE $7.86\times 10^{-4}$), Best KAN shape là $[2,3,2,1]$ (test RMSE ${\bf 1.22\times 10^{-4}}$), MLP test RMSE là $6.70\times 10^{-4}$.
- **spherical harmonics $(m=0,n=2)$**: Minimal KAN shape là $[2,1,1]$ (test RMSE $1.95\times 10^{-7}$), Best KAN shape là $[2,1,1]$ (test RMSE ${\bf 1.95\times 10^{-7}}$), MLP test RMSE là $2.85\times 10^{-6}$.
- **spherical harmonics $(m=1,n=2)$**: Minimal KAN shape là $[2,2,1]$ (test RMSE $4.70\times 10^{-4}$), Best KAN shape là $[2,2,1,1]$ (test RMSE ${\bf 1.50\times 10^{-5}}$), MLP test RMSE là $1.84\times 10^{-3}$.
- **spherical harmonics $(m=2,n=2)$**: Minimal KAN shape là $[2,2,1]$ (test RMSE $1.12\times 10^{-3}$), Best KAN shape là $[2,2,3,2,1]$ (test RMSE ${\bf 9.45\times 10^{-5}}$), MLP test RMSE là $6.21\times 10^{-4}$.

## 2. Tập dữ liệu Feynman và Các bài toán Vật lý
Nghiên cứu tập trung vào các bài toán trong tập dữ liệu $\text{Feynman\_no\_units}$ (thu thập từ các sách giáo khoa của Feynman) có ít nhất 2 biến vì các bài toán đơn biến là tầm thường đối với KANs. Cấu hình MLP chuẩn sử dụng độ rộng cố định 5, độ sâu trong $\{2,3,4,5,6\}$ và hàm kích hoạt chọn từ $\{{\rm Tanh},{\rm ReLU},{\rm SiLU}\}$. Nhìn chung, MLPs và KANs hoạt động tương đương nhau trên trung bình đối với các tập dữ liệu Feynman.

Các chỉ số chi tiết cho một số phương trình Feynman tiêu biểu:
- **Feynman Eq. I.6.2**: Human-constructed KAN shape $[2,2,1,1]$, Pruned KAN shape (nhỏ nhất đạt RMSE $< 10^{-2}$) $[2,2,1]$, Pruned KAN shape (loss thấp nhất) $[2,2,1,1]$, Human loss $7.66\times 10^{-5}$, Pruned loss ${\bf 2.86\times 10^{-5}}$, Unpruned loss $4.60\times 10^{-5}$, MLP loss $1.45\times 10^{-4}$.
- **Feynman Eq. I.6.2b**: Human-constructed KAN shape $[3,2,2,1,1]$, Pruned KAN shape (nhỏ nhất đạt RMSE $< 10^{-2}$) $[3,4,1]$, Pruned KAN shape (loss thấp nhất) $[3,2,2,1,1]$, Human loss $1.22\times 10^{-3}$, Pruned loss ${\bf 4.45\times 10^{-4}}$, Unpruned loss $1.25\times 10^{-3}$, MLP loss $7.40\times 10^{-4}$.
- **Feynman Eq. I.9.18**: Human-constructed KAN shape $[6,4,2,1,1]$, Pruned KAN shape (nhỏ nhất đạt RMSE $< 10^{-2}$) $[6,4,1,1]$, Pruned KAN shape (loss thấp nhất) $[6,4,1,1]$, Human loss ${\bf 1.48\times 10^{-3}}$, Pruned loss $8.62\times 10^{-3}$, Unpruned loss $6.56\times 10^{-3}$, MLP loss $1.59\times 10^{-3}$.
- **Feynman Eq. I.12.11**: Human-constructed KAN shape $[2,2,2,1]$, Pruned KAN shape (nhỏ nhất đạt RMSE $< 10^{-2}$) $[2,2,1]$, Pruned KAN shape (loss thấp nhất) $[2,2,1]$, Human loss $2.07\times 10^{-3}$, Pruned loss $1.39\times 10^{-3}$, Unpruned loss $9.13\times 10^{-4}$, MLP loss ${\bf 6.71\times 10^{-4}}$.

Bảng tổng hợp bổ sung cho các phương trình Feynman khác (định dạng: Mã số, Hình thái Human, Shape KAN không tỉa, Shape KAN có tỉa, Loss MLP, Loss KAN không tỉa, Loss KAN có tỉa, Loss Human):

| Mã Feynman | Human Shape | Unpruned Shape | Pruned Shape | MLP Loss | Unpruned Loss | Pruned Loss | Human KAN Loss |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **I.12.11** | $[2,2,2,1]$ | $[2,2,1]$ | $[2,2,1]$ | $2.07\times 10^{-3}$ | $1.39\times 10^{-3}$ | $9.13\times 10^{-4}$ | $6.71\times 10^{-4}$ |
| **I.13.12** | $[2,2,1]$ | $[2,2,1]$ | $[2,2,1]$ | $7.22\times 10^{-3}$ | $4.81\times 10^{-3}$ | $2.72\times 10^{-3}$ | $1.42\times 10^{-3}$ |
| **I.15.3x** | $[2,2,1,1]$ | $[2,1,1]$ | $[2,2,1,1,1]$ | $7.35\times 10^{-3}$ | $1.58\times 10^{-3}$ | $1.14\times 10^{-3}$ | $8.54\times 10^{-4}$ |
| **I.16.6** | $[2,2,2,2,2,1]$ | $[2,2,1]$ | $[2,2,1]$ | $1.06\times 10^{-3}$ | $1.19\times 10^{-3}$ | $1.53\times 10^{-3}$ | $6.20\times 10^{-4}$ |
| **I.18.4** | $[2,2,2,1,1]$ | $[2,2,1]$ | $[2,2,1]$ | $3.92\times 10^{-4}$ | $1.50\times 10^{-4}$ | $1.32\times 10^{-3}$ | $3.68\times 10^{-4}$ |
| **I.26.2** | $[2,2,2,1,1]$ | $[2,2,1]$ | $[2,2,2,1,1]$ | $1.22\times 10^{-1}$ | $7.90\times 10^{-4}$ | $8.63\times 10^{-4}$ | $1.24\times 10^{-3}$ |
| **I.27.6** | $[2,2,1,1]$ | $[2,1,1]$ | $[2,1,1]$ | $2.22\times 10^{-4}$ | $1.94\times 10^{-4}$ | $2.14\times 10^{-4}$ | $2.46\times 10^{-4}$ |
| **I.29.16** | $[3,2,2,3,2,1,1]$ | $[3,2,2,1]$ | $[3,2,3,1]$ | $2.36\times 10^{-1}$ | $3.99\times 10^{-3}$ | $3.20\times 10^{-3}$ | $4.64\times 10^{-3}$ |
| **I.30.3** | $[2,3,2,2,1,1]$ | $[2,4,3,1]$ | $[2,3,2,3,1,1]$ | $3.85\times 10^{-1}$ | $1.03\times 10^{-3}$ | $1.11\times 10^{-2}$ | $1.50\times 10^{-2}$ |
| **I.30.5** | $[2,1,1]$ | $[2,1,1]$ | $[2,1,1,1,1,1]$ | $2.23\times 10^{-4}$ | $3.49\times 10^{-5}$ | $6.92\times 10^{-5}$ | $9.45\times 10^{-5}$ |
| **I.37.4** | $[2,3,2,1]$ | $[2,2,1]$ | $[2,2,1]$ | $7.57\times 10^{-5}$ | $4.91\times 10^{-6}$ | $3.41\times 10^{-4}$ | $5.67\times 10^{-4}$ |
| **I.40.1** | $[2,1,1]$ | $[2,2,1]$ | $[2,2,1,1,1,2,1]$ | $3.45\times 10^{-3}$ | $5.01\times 10^{-4}$ | $3.12\times 10^{-4}$ | $3.99\times 10^{-4}$ |
| **I.44.4** | $[2,2,1]$ | $[2,2,1]$ | $[2,2,1]$ | $2.30\times 10^{-5}$ | $2.43\times 10^{-5}$ | $1.10\times 10^{-4}$ | $3.99\times 10^{-4}$ |
| **I.50.26** | $[2,2,3,1]$ | $[2,3,1]$ | $[2,3,2,1]$ | $1.52\times 10^{-4}$ | $5.82\times 10^{-4}$ | $4.90\times 10^{-4}$ | $1.53\times 10^{-3}$ |
| **II.2.42** | $[2,2,1]$ | $[2,2,1]$ | $[2,2,2,1]$ | $8.54\times 10^{-4}$ | $7.22\times 10^{-4}$ | $1.22\times 10^{-3}$ | $1.81\times 10^{-4}$ |
| **II.6.15a** | $[3,2,2,2,1]$ | $[3,2,1,1]$ | $[3,2,1,1]$ | $2.61\times 10^{-3}$ | $3.28\times 10^{-3}$ | $1.35\times 10^{-3}$ | $5.92\times 10^{-4}$ |
| **II.11.7** | $[3,3,3,2,2,1]$ | $[3,3,1,1]$ | $[3,3,1,1]$ | $7.10\times 10^{-3}$ | $8.52\times 10^{-3}$ | $5.03\times 10^{-3}$ | $5.92\times 10^{-4}$ |
| **II.11.27** | $[2,2,1,2,1]$ | $[2,1,1]$ | $[2,2,1]$ | $2.67\times 10^{-5}$ | $4.40\times 10^{-5}$ | $1.43\times 10^{-5}$ | $7.18\times 10^{-5}$ |
| **II.35.18** | $[2,1,1]$ | $[2,1,1]$ | $[2,1,1,1]$ | $4.13\times 10^{-4}$ | $1.58\times 10^{-4}$ | $7.71\times 10^{-5}$ | $7.92\times 10^{-5}$ |
| **II.36.38** | $[3,3,1]$ | $[3,2,1]$ | $[3,2,1]$ | $2.85\times 10^{-3}$ | $1.15\times 10^{-3}$ | $3.03\times 10^{-3}$ | $2.15\times 10^{-3}$ |
| **II.38.3** | $[2,1,1]$ | $[2,1,1]$ | $[2,2,1,1,1]$ | $1.47\times 10^{-4}$ | $8.78\times 10^{-5}$ | $6.43\times 10^{-4}$ | $5.26\times 10^{-4}$ |
| **III.9.52** | $[3,2,3,1,1]$ | $[3,3,2,1]$ | $[3,3,2,1,1,1]$ | $4.43\times 10^{-2}$ | $3.90\times 10^{-3}$ | $2.11\times 10^{-2}$ | $9.07\times 10^{-4}$ |
| **III.10.19** | $[2,1,1]$ | $[2,1,1]$ | $[2,1,2,1]$ | $2.54\times 10^{-3}$ | $1.18\times 10^{-3}$ | $8.16\times 10^{-4}$ | $1.67\times 10^{-4}$ |
| **III.17.37** | $[3,3,3,2,2,1]$ | $[3,3,1]$ | $[3,3,1]$ | $1.10\times 10^{-3}$ | $5.03\times 10^{-4}$ | $4.12\times 10^{-4}$ | $6.80\times 10^{-4}$ |

## 3. Bài toán Dự đoán Signature của Knot (Đường thắt)
So sánh giữa các mô hình MLP và các biến thể KAN trong bài toán dự đoán signature của knot:
- **Deepmind’s MLP**: Kiến trúc 4 layer, width-300, có khoảng $3\times 10^{5}$ tham số, đạt độ chính xác test $78.0\%$. 
- **Prof. Shi Lab**: Một MLP với chỉ 60 tham số có thể đạt độ chính xác $80\%$.
- **Formula A (Human (DM))**: Test acc $83.1\%$, $r^{2}$ với Signature $0.946$, $r^{2}$ với DM formula $1$.
- **Formula B ([3,1] KAN)**: Test acc $62.6\%$, $r^{2}$ với Signature $0.837$, $r^{2}$ với DM formula $0.897$.
- **Formula C ([3,1,1] KAN)**: Test acc $71.9\%$, $r^{2}$ với Signature $0.871$, $r^{2}$ với DM formula $0.934$.
- **Formula D ([3,2,1] KAN)**: Test acc $84.0\%$, $r^{2}$ with Signature $0.947$, $r^{2}$ with DM formula $0.997$.
- **Formula E ([3,2,1] KAN + Pade approx)**: Test acc $82.8\%$, $r^{2}$ with Signature $0.946$, $r^{2}$ with DM formula $0.997$.
- **Formula F ([3,1] KAN / [3,1] KAN)**: Test acc $77.8\%$, $r^{2}$ with Signature $0.925$, $r^{2}$ with DM formula $0.977$.

## 4. Lý thuyết GAAM và MAAM (Mobility Edge Formulas)
Danh sách công thức đường biên di động (Mobility Edge Formula) và độ chính xác tương ứng:

- **GAAM Theory**: 
  Formula: $\alpha E+2\lambda-2=0$ | Accuracy: $99.2\%$
- **GAAM KAN auto**: 
  Formula: $\cancel{1.52E^{2}}+21.06\alpha E+\cancel{0.66E}+\cancel{3.55\alpha^{2}}+\cancel{0.91\alpha}+45.13\lambda-54.45=0$ | Accuracy: $99.0\%$
- **MAAM Theory**: 
  Formula: $E+{\rm exp}(p)-\lambda{\rm cosh}p=0$ | Accuracy: $98.6\%$
- **MAAM KAN auto**: 
  Formula: $13.99{\rm sin}(0.28{\rm sin}(0.87\lambda+2.22)-0.84{\rm arctan}(0.58E-0.26)+0.85{\rm arctan}(0.94p+0.13)-8.14)-16.74+43.08{\rm exp}(-0.93(0.06(0.13-p)^{2}-0.27{\rm tanh}(0.65E+0.25)+0.63{\rm arctan}(0.54\lambda-0.62)+1)^{2})=0$ | Accuracy: $97.1\%$
- **MAAM KAN man (step 2) + auto**: 
  Formula: $4.19(0.28{\rm sin}(0.97\lambda+2.17)-0.77{\rm arctan}(0.83E-0.19)+{\rm arctan}(0.97p+0.15)-0.35)^{2}-28.93+39.27{\rm exp}(-0.6(0.28{\rm cosh}^{2}(0.49p-0.16)-0.34{\rm arctan}(0.65E+0.51)+0.83{\rm arctan}(0.54\lambda-0.62)+1)^{2})=0$ | Accuracy: $97.7\%$
- **MAAM KAN man (step 3) + auto**: 
  Formula: $-4.63E-10.25(-0.94{\rm sin}(0.97\lambda-6.81)+{\rm tanh}(0.8p-0.45)+0.09)^{2}+11.78{\rm sin}(0.76p-1.41)+22.49{\rm arctan}(1.08\lambda-1.32)+31.72=0$ | Accuracy: $97.7\%$
- **MAAM KAN man (step 4A)**: 
  Formula: $6.92E-6.23(-0.92\lambda-1)^{2}+2572.45(-0.05\lambda+0.95{\rm cosh}(0.11p+0.4)-1)^{2}-12.96{\rm cosh}^{2}(0.53p+0.16)+19.89=0$ | Accuracy: $96.6\%$
- **MAAM KAN man (step 4B)**: 
  Formula: $7.25E-8.81(-0.83\lambda-1)^{2}-4.08(-p-0.04)^{2}+12.71(-0.71\lambda+(0.3p+1)^{2}-0.86)^{2}+10.29=0$ | Accuracy: $95.4\%$

## 5. Tham chiếu Trực quan hóa & Hình ảnh
Các biểu đồ và cấu trúc được minh họa trong tài liệu nguồn bao gồm:
- **Figure D.1**: Hiển thị đường biên Pareto của KANs và MLPs cho các bộ dữ liệu Feynman.
- **Figures D.2 và D.3**: Trực quan hóa các KAN tối thiểu (điều kiện test RMSE $< 10^{-2}$) và các KAN tốt nhất (độ lỗi RMSE kiểm tra thấp nhất) cho mỗi nhiệm vụ phù hợp phương trình Feynman.
- **Figures F.1 và F.2**: Trực quan hóa các KAN tối thiểu (điều kiện test RMSE $< 10^{-2}$) và các KAN tốt nhất (độ lỗi RMSE kiểm tra thấp nhất) cho mỗi nhiệm vụ phù hợp hàm đặc biệt.

## Liên quan
- [[Multi-Layer Perceptrons (MLP)]]
- [[pykan]]
- [[Learnable Activation Networks]]
- [[KAN Simplification and Interpretability]]