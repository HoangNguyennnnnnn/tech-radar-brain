---
type: concept
summary: Bảng số liệu nguyên văn từ nguồn của Kolmogorov-Arnold Networks (KAN).
aliases: []
tags:
- type/concept
- type/source-tables
sources:
- 2026-10-14_arxiv_240419756_KAN_Kolmogorov-Arnold_Networks
updated: '2026-12-06'
status: draft
source_count: 1
---

# Kolmogorov-Arnold Networks (KAN) — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[Kolmogorov-Arnold Networks (KAN)]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

**Table 1: Special functions ### 3.3 Feynman datasets The setup in Section 3.1 is when we clearly know “true” KAN shapes. The setup in Section 3.2 is when we clearly do not know “true” KAN shapes. This part investigates a setup lying in the middle: Given the structure of the dataset, we may construct KANs by hand, but we are not sure if they are optimal. In this regime, it is interesting to compare **

| Name | scipy.special API | Minimal KAN shape test RMSE $ | Minimal KAN test RMSE | Best KAN shape | Best KAN test RMSE | MLP test RMSE |
|---|---|---|---|---|---|---|
| Jacobian elliptic functions | ${\rm ellipj}(x,y)$ | [2,2,1] | $7.29\times 10^{-3}$ | [2,3,2,1,1,1] | ${\bf 1.33\times 10^{-4}}$ | $6.48\times 10^{-4}$ |
| Incomplete elliptic integral of the first kind | ${\rm ellipkinc}(x,y)$ | [2,2,1,1] | $1.00\times 10^{-3}$ | [2,2,1,1,1] | ${\bf 1.24\times 10^{-4}}$ | $5.52\times 10^{-4}$ |
| Incomplete elliptic integral of the second kind | ${\rm ellipeinc}(x,y)$ | [2,2,1,1] | $8.36\times 10^{-5}$ | [2,2,1,1] | ${\bf 8.26\times 10^{-5}}$ | $3.04\times 10^{-4}$ |
| Bessel function of the first kind | ${\rm jv}(x,y)$ | [2,2,1] | $4.93\times 10^{-3}$ | [2,3,1,1,1] | ${\bf 1.64\times 10^{-3}}$ | $5.52\times 10^{-3}$ |
| Bessel function of the second kind | ${\rm yv}(x,y)$ | [2,3,1] | $1.89\times 10^{-3}$ | [2,2,2,1] | ${\bf 1.49\times 10^{-5}}$ | $3.45\times 10^{-4}$ |
| Modified Bessel function of the second kind | ${\rm kv}(x,y)$ | [2,1,1] | $4.89\times 10^{-3}$ | [2,2,1] | ${\bf 2.52\times 10^{-5}}$ | $1.67\times 10^{-4}$ |
| Modified Bessel function of the first kind | ${\rm iv}(x,y)$ | [2,4,3,2,1,1] | $9.28\times 10^{-3}$ | [2,4,3,2,1,1] | ${\bf 9.28\times 10^{-3}}$ | $1.07\times 10^{-2}$ |
| Associated Legendre function $(m=0)$ | ${\rm lpmv}(0,x,y)$ | [2,2,1] | $5.25\times 10^{-5}$ | [2,2,1] | ${\bf 5.25\times 10^{-5}}$ | $1.74\times 10^{-2}$ |
| Associated Legendre function $(m=1)$ | ${\rm lpmv}(1,x,y)$ | [2,4,1] | $6.90\times 10^{-4}$ | [2,4,1] | ${\bf 6.90\times 10^{-4}}$ | $1.50\times 10^{-3}$ |
| Associated Legendre function $(m=2)$ | ${\rm lpmv}(2,x,y)$ | [2,2,1] | $4.88\times 10^{-3}$ | [2,3,2,1] | ${\bf 2.26\times 10^{-4}}$ | $9.43\times 10^{-4}$ |
| spherical harmonics $(m=0,n=1)$ | ${\rm sph\_harm}(0,1,x,y)$ | [2,1,1] | $2.21\times 10^{-7}$ | [2,1,1] | ${\bf 2.21\times 10^{-7}}$ | $1.25\times 10^{-6}$ |
| spherical harmonics $(m=1,n=1)$ | ${\rm sph\_harm}(1,1,x,y)$ | [2,2,1] | $7.86\times 10^{-4}$ | [2,3,2,1] | ${\bf 1.22\times 10^{-4}}$ | $6.70\times 10^{-4}$ |
| spherical harmonics $(m=0,n=2)$ | ${\rm sph\_harm}(0,2,x,y)$ | [2,1,1] | $1.95\times 10^{-7}$ | [2,1,1] | ${\bf 1.95\times 10^{-7}}$ | $2.85\times 10^{-6}$ |
| spherical harmonics $(m=1,n=2)$ | ${\rm sph\_harm}(1,2,x,y)$ | [2,2,1] | $4.70\times 10^{-4}$ | [2,2,1,1] | ${\bf 1.50\times 10^{-5}}$ | $1.84\times 10^{-3}$ |
| spherical harmonics $(m=2,n=2)$ | ${\rm sph\_harm}(2,2,x,y)$ | [2,2,1] | $1.12\times 10^{-3}$ | [2,2,3,2,1] | ${\bf 9.45\times 10^{-5}}$ | $6.21\times 10^{-4}$ |

**Table 1: Special functions ### 3.3 Feynman datasets The setup in Section 3.1 is when we clearly know “true” KAN shapes. The setup in Section 3.2 is when we clearly do not know “true” KAN shapes. This part investigates a setup lying in the middle: Given the structure of the dataset, we may construct KANs by hand, but we are not sure if they are optimal. In this regime, it is interesting to compare **

| Feynman Eq. | Original Formula | Dimensionless formula | Variables | Human-constructed KAN shape | Pruned KAN shape (smallest shape that achieves RMSE < $10^{-2}$ ) | Pruned KAN shape (lowest loss) | Human-constructed KAN loss (lowest test RMSE) | Pruned KAN loss (lowest test RMSE) | Unpruned KAN loss (lowest test RMSE) | MLP loss (lowest test RMSE) |
|---|---|---|---|---|---|---|---|---|---|---|
| I.6.2 | ${\rm exp}(-\frac{\theta^{2}}{2\sigma^{2}})/\sqrt{2\pi\sigma^{2}}$ | ${\rm exp}(-\frac{\theta^{2}}{2\sigma^{2}})/\sqrt{2\pi\sigma^{2}}$ | $\theta,\sigma$ | [2,2,1,1] | [2,2,1] | [2,2,1,1] | $7.66\times 10^{-5}$ | ${\bf 2.86\times 10^{-5}}$ | $4.60\times 10^{-5}$ | $1.45\times 10^{-4}$ |
| I.6.2b | ${\rm exp}(-\frac{(\theta-\theta_{1})^{2}}{2\sigma^{2}})/\sqrt{2\pi\sigma^{2}}$ | ${\rm exp}(-\frac{(\theta-\theta_{1})^{2}}{2\sigma^{2}})/\sqrt{2\pi\sigma^{2}}$ | $\theta,\theta_{1},\sigma$ | [3,2,2,1,1] | [3,4,1] | [3,2,2,1,1] | $1.22\times 10^{-3}$ | ${\bf 4.45\times 10^{-4}}$ | $1.25\times 10^{-3}$ | $7.40\times 10^{-4}$ |
| I.9.18 | $\frac{Gm_{1}m_{2}}{(x_{2}-x_{1})^{2}+(y_{2}-y_{1})^{2}+(z_{2}-z_{1})^{2}}$ | $\frac{a}{(b-1)^{2}+(c-d)^{2}+(e-f)^{2}}$ | $a,b,c,d,e,f$ | [6,4,2,1,1] | [6,4,1,1] | [6,4,1,1] | ${\bf 1.48\times 10^{-3}}$ | $8.62\times 10^{-3}$ | $6.56\times 10^{-3}$ | $1.59\times 10^{-3}$ |
| I.12.11 | $q(E_{f}+Bv{\rm sin}\theta)$ | $1+a{\rm sin}\theta$ | $a,\theta$ | [2,2,2,1] | [2,2,1] | [2,2,1] | $2.07\times 10^{-3}$ | $1.39\times 10^{-3}$ | $9.13\times 10^{-4}$ | ${\bf 6.71\times 10^{-4}}$ |
| I.13.12 | $Gm_{1}m_{2}(\frac{1}{r_{2}}-\frac{1}{r_{1}})$ | $a(\frac{1}{b}-1)$ | $a,b$ | [2,2,1] | [2,2,1] | [2,2,1] | $7.22\times 10^{-3}$ | $4.81\times 10^{-3}$ | $2.72\times 10^{-3}$ | ${\bf 1.42\times 10^{-3}}$ |
| I.15.3x | $\frac{x-ut}{\sqrt{1-(\frac{u}{c})^{2}}}$ | $\frac{1-a}{\sqrt{1-b^{2}}}$ | $a,b$ | [2,2,1,1] | [2,1,1] | [2,2,1,1,1] | $7.35\times 10^{-3}$ | $1.58\times 10^{-3}$ | $1.14\times 10^{-3}$ | ${\bf 8.54\times 10^{-4}}$ |
| I.16.6 | $\frac{u+v}{1+\frac{uv}{c^{2}}}$ | $\frac{a+b}{1+ab}$ | $a,b$ | [2,2,2,2,2,1] | [2,2,1] | [2,2,1] | $1.06\times 10^{-3}$ | $1.19\times 10^{-3}$ | $1.53\times 10^{-3}$ | ${\bf 6.20\times 10^{-4}}$ |
| I.18.4 | $\frac{m_{1}r_{1}+m_{2}r_{2}}{m_{1}+m_{2}}$ | $\frac{1+ab}{1+a}$ | $a,b$ | [2,2,2,1,1] | [2,2,1] | [2,2,1] | $3.92\times 10^{-4}$ | ${\bf 1.50\times 10^{-4}}$ | $1.32\times 10^{-3}$ | $3.68\times 10^{-4}$ |
| I.26.2 | ${\rm arcsin}(n{\rm sin}\theta_{2})$ | ${\rm arcsin}(n{\rm sin}\theta_{2})$ | $n,\theta_{2}$ | [2,2,2,1,1] | [2,2,1] | [2,2,2,1,1] | $1.22\times 10^{-1}$ | ${\bf 7.90\times 10^{-4}}$ | $8.63\times 10^{-4}$ | $1.24\times 10^{-3}$ |
| I.27.6 | $\frac{1}{\frac{1}{d_{1}}+\frac{n}{d_{2}}}$ | $\frac{1}{1+ab}$ | $a,b$ | [2,2,1,1] | [2,1,1] | [2,1,1] | $2.22\times 10^{-4}$ | ${\bf 1.94\times 10^{-4}}$ | $2.14\times 10^{-4}$ | $2.46\times 10^{-4}$ |
| I.29.16 | $\sqrt{x_{1}^{2}+x_{2}^{2}-2x_{1}x_{2}{\rm cos}(\theta_{1}-\theta_{2})}$ | $\sqrt{1+a^{2}-2a{\rm cos}(\theta_{1}-\theta_{2})}$ | $a,\theta_{1},\theta_{2}$ | [3,2,2,3,2,1,1] | [3,2,2,1] | [3,2,3,1] | $2.36\times 10^{-1}$ | $3.99\times 10^{-3}$ | ${\bf 3.20\times 10^{-3}}$ | $4.64\times 10^{-3}$ |
| I.30.3 | $I_{*,0}\frac{{\rm sin}^{2}(\frac{n\theta}{2})}{{\rm sin}^{2}(\frac{\theta}{2})}$ | $\frac{{\rm sin}^{2}(\frac{n\theta}{2})}{{\rm sin}^{2}(\frac{\theta}{2})}$ | $n,\theta$ | [2,3,2,2,1,1] | [2,4,3,1] | [2,3,2,3,1,1] | $3.85\times 10^{-1}$ | ${\bf 1.03\times 10^{-3}}$ | $1.11\times 10^{-2}$ | $1.50\times 10^{-2}$ |
| I.30.5 | ${\rm arcsin}(\frac{\lambda}{nd})$ | ${\rm arcsin}(\frac{a}{n})$ | $a,n$ | [2,1,1] | [2,1,1] | [2,1,1,1,1,1] | $2.23\times 10^{-4}$ | ${\bf 3.49\times 10^{-5}}$ | $6.92\times 10^{-5}$ | $9.45\times 10^{-5}$ |
| I.37.4 | $I_{*}=I_{1}+I_{2}+2\sqrt{I_{1}I_{2}}{\rm cos}\delta$ | $1+a+2\sqrt{a}{\rm cos}\delta$ | $a,\delta$ | [2,3,2,1] | [2,2,1] | [2,2,1] | $7.57\times 10^{-5}$ | ${\bf 4.91\times 10^{-6}}$ | $3.41\times 10^{-4}$ | $5.67\times 10^{-4}$ |
| I.40.1 | $n_{0}{\rm exp}(-\frac{mgx}{k_{b}T})$ | $n_{0}e^{-a}$ | $n_{0},a$ | [2,1,1] | [2,2,1] | [2,2,1,1,1,2,1] | $3.45\times 10^{-3}$ | $5.01\times 10^{-4}$ | ${\bf 3.12\times 10^{-4}}$ | $3.99\times 10^{-4}$ |
| I.44.4 | $nk_{b}T{\rm ln}(\frac{V_{2}}{V_{1}})$ | $n{\rm ln}a$ | $n,a$ | [2,2,1] | [2,2,1] | [2,2,1] | ${\bf 2.30\times 10^{-5}}$ | $2.43\times 10^{-5}$ | $1.10\times 10^{-4}$ | $3.99\times 10^{-4}$ |
| I.50.26 | $x_{1}({\rm cos}(\omega t)+\alpha{\rm cos}^{2}(wt))$ | ${\rm cos}a+\alpha{\rm cos}^{2}a$ | $a,\alpha$ | [2,2,3,1] | [2,3,1] | [2,3,2,1] | ${\bf 1.52\times 10^{-4}}$ | $5.82\times 10^{-4}$ | $4.90\times 10^{-4}$ | $1.53\times 10^{-3}$ |
| II.2.42 | $\frac{k(T_{2}-T_{1})A}{d}$ | $(a-1)b$ | $a,b$ | [2,2,1] | [2,2,1] | [2,2,2,1] | $8.54\times 10^{-4}$ | $7.22\times 10^{-4}$ | $1.22\times 10^{-3}$ | ${\bf 1.81\times 10^{-4}}$ |
| II.6.15a | $\frac{3}{4\pi\epsilon}\frac{p_{d}z}{r^{5}}\sqrt{x^{2}+y^{2}}$ | $\frac{1}{4\pi}c\sqrt{a^{2}+b^{2}}$ | $a,b,c$ | [3,2,2,2,1] | [3,2,1,1] | [3,2,1,1] | $2.61\times 10^{-3}$ | $3.28\times 10^{-3}$ | $1.35\times 10^{-3}$ | ${\bf 5.92\times 10^{-4}}$ |
| II.11.7 | $n_{0}(1+\frac{p_{d}E_{f}{\rm cos}\theta}{k_{b}T})$ | $n_{0}(1+a{\rm cos}\theta)$ | $n_{0},a,\theta$ | [3,3,3,2,2,1] | [3,3,1,1] | [3,3,1,1] | $7.10\times 10^{-3}$ | $8.52\times 10^{-3}$ | $5.03\times 10^{-3}$ | ${\bf 5.92\times 10^{-4}}$ |
| II.11.27 | $\frac{n\alpha}{1-\frac{n\alpha}{3}}\epsilon E_{f}$ | $\frac{n\alpha}{1-\frac{n\alpha}{3}}$ | $n,\alpha$ | [2,2,1,2,1] | [2,1,1] | [2,2,1] | $2.67\times 10^{-5}$ | $4.40\times 10^{-5}$ | ${\bf 1.43\times 10^{-5}}$ | $7.18\times 10^{-5}$ |
| II.35.18 | $\frac{n_{0}}{{\rm exp}(\frac{\mu_{m}B}{k_{b}T})+{\rm exp}(-\frac{\mu_{m}B}{k_{b}T})}$ | $\frac{n_{0}}{{\rm exp}(a)+{\rm exp}(-a)}$ | $n_{0},a$ | [2,1,1] | [2,1,1] | [2,1,1,1] | $4.13\times 10^{-4}$ | $1.58\times 10^{-4}$ | ${\bf 7.71\times 10^{-5}}$ | $7.92\times 10^{-5}$ |
| II.36.38 | $\frac{\mu_{m}B}{k_{b}T}+\frac{\mu_{m}\alpha M}{\epsilon c^{2}k_{b}T}$ | $a+\alpha b$ | $a,\alpha,b$ | [3,3,1] | [3,2,1] | [3,2,1] | $2.85\times 10^{-3}$ | ${\bf 1.15\times 10^{-3}}$ | $3.03\times 10^{-3}$ | $2.15\times 10^{-3}$ |
| II.38.3 | $\frac{YAx}{d}$ | $\frac{a}{b}$ | $a,b$ | [2,1,1] | [2,1,1] | [2,2,1,1,1] | $1.47\times 10^{-4}$ | ${\bf 8.78\times 10^{-5}}$ | $6.43\times 10^{-4}$ | $5.26\times 10^{-4}$ |
| III.9.52 | $\frac{p_{d}E_{f}}{h}\frac{{\rm sin}^{2}((\omega-\omega_{0})t/2)}{((\omega-\omega_{0})t/2)^{2}}$ | $a\frac{{\rm sin}^{2}(\frac{b-c}{2})}{(\frac{b-c}{2})^{2}}$ | $a,b,c$ | [3,2,3,1,1] | [3,3,2,1] | [3,3,2,1,1,1] | $4.43\times 10^{-2}$ | $3.90\times 10^{-3}$ | $2.11\times 10^{-2}$ | ${\bf 9.07\times 10^{-4}}$ |
| III.10.19 | $\mu_{m}\sqrt{B_{x}^{2}+B_{y}^{2}+B_{z}^{2}}$ | $\sqrt{1+a^{2}+b^{2}}$ | $a,b$ | [2,1,1] | [2,1,1] | [2,1,2,1] | $2.54\times 10^{-3}$ | $1.18\times 10^{-3}$ | $8.16\times 10^{-4}$ | ${\bf 1.67\times 10^{-4}}$ |
| III.17.37 | $\beta(1+\alpha{\rm cos}\theta)$ | $\beta(1+\alpha{\rm cos}\theta)$ | $\alpha,\beta,\theta$ | [3,3,3,2,2,1] | [3,3,1] | [3,3,1] | $1.10\times 10^{-3}$ | $5.03\times 10^{-4}$ | ${\bf 4.12\times 10^{-4}}$ | $6.80\times 10^{-4}$ |

**Table 4: Symbolic formulas of signature as a function of meridinal translation $\mu$ (real $\mu_{r}$ , imag $\mu_{i}$ ) and longitudinal translation $\lambda$ . In [ 45 ] , formula A was discovered by human scientists inspired by neural network attribution results. Formulas B-F are auto-discovered by KANs. KANs can trade-off between simplicity and accuracy (B, C, D). By adding more inductive biase**

| Id | Formula | Discovered by | test acc | $r^{2}$ with Signature | $r^{2}$ with DM formula |
|---|---|---|---|---|---|
| A | $\frac{\lambda\mu_{r}}{(\mu_{r}^{2}+\mu_{i}^{2})}$ | Human (DM) | 83.1% | 0.946 | 1 |
| B | $-0.02{\rm sin}(4.98\mu_{i}+0.85)+0.08\|4.02\mu_{r}+6.28\|-0.52-0.04e^{-0.88(1-0.45\lambda)^{2}}$ | $[3,1]$ KAN | 62.6% | 0.837 | 0.897 |
| C | $0.17{\rm tan}(-1.51+0.1e^{-1.43(1-0.4\mu_{i})^{2}+0.09e^{-0.06(1-0.21\lambda)^{2}}}+1.32e^{-3.18(1-0.43\mu_{r})^{2}})$ | $[3,1,1]$ KAN | 71.9% | 0.871 | 0.934 |
| D | $-0.09+1.04{\rm exp}(-9.59(-0.62{\rm sin}(0.61\mu_{r}+7.26))-0.32{\rm tan}(0.03\lambda-6.59)+1-0.11e^{-1.77(0.31-\mu_{i})^{2})^{2}}-1.09e^{-7.6(0.65(1-0.01\lambda)^{3}}+0.27{\rm atan}(0.53\mu_{i}-0.6)+0.09+{\rm exp}(-2.58(1-0.36\mu_{r})^{2}))$ | $[3,2,1]$ KAN | 84.0% | 0.947 | 0.997 |
| E | $\frac{4.76\lambda\mu_{r}}{3.09\mu_{i}+6.05\mu_{r}^{2}+3.54\mu_{i}^{2}}$ | [3,2,1] KAN + Pade approx | $82.8\%$ | 0.946 | 0.997 |
| F | $\frac{2.94-2.92(1-0.10\mu_{r})^{2}}{0.32(0.18-\mu_{r})^{2}+5.36(1-0.04\lambda)^{2}+0.50}$ | $[3,1]$ KAN/ $[3,1]$ KAN | 77.8% | 0.925 | 0.977 |

**Table 5: Symbolic formulas for two systems GAAM and MAAM, ground truth ones and KAN-discovered ones. Here the “order parameter” to be learned is $g(\alpha,E,\lambda,\phi)=\alpha E+2(\lambda-1)$ and mobility edge corresponds to $g=0$ . Let us again assume that Alice wants to figure out the mobility edge but only has access to IPR or fractal dimension data, so she decides to use KAN to help her with**

| System | Origin | Mobility Edge Formula | Accuracy |
|---|---|---|---|
| GAAM | Theory | $\alpha E+2\lambda-2=0$ | 99.2% |
| GAAM | KAN auto | $\cancel{1.52E^{2}}+21.06\alpha E+\cancel{0.66E}+\cancel{3.55\alpha^{2}}+\cancel{0.91\alpha}+45.13\lambda-54.45=0$ | 99.0% |
| MAAM | Theory | $E+{\rm exp}(p)-\lambda{\rm cosh}p=0$ | 98.6% |
| MAAM | KAN auto | $13.99{\rm sin}(0.28{\rm sin}(0.87\lambda+2.22)-0.84{\rm arctan}(0.58E-0.26)+0.85{\rm arctan}(0.94p+0.13)-8.14)-16.74+43.08{\rm exp}(-0.93(0.06(0.13-p)^{2}-0.27{\rm tanh}(0.65E+0.25)+0.63{\rm arctan}(0.54\lambda-0.62)+1)^{2})=0$ | 97.1% |
| MAAM | KAN man (step 2) + auto | $4.19(0.28{\rm sin}(0.97\lambda+2.17)-0.77{\rm arctan}(0.83E-0.19)+{\rm arctan}(0.97p+0.15)-0.35)^{2}-28.93+39.27{\rm exp}(-0.6(0.28{\rm cosh}^{2}(0.49p-0.16)-0.34{\rm arctan}(0.65E+0.51)+0.83{\rm arctan}(0.54\lambda-0.62)+1)^{2})=0$ | 97.7% |
| MAAM | KAN man (step 3) + auto | $-4.63E-10.25(-0.94{\rm sin}(0.97\lambda-6.81)+{\rm tanh}(0.8p-0.45)+0.09)^{2}+11.78{\rm sin}(0.76p-1.41)+22.49{\rm arctan}(1.08\lambda-1.32)+31.72=0$ | 97.7% |
| MAAM | KAN man (step 4A) | $6.92E-6.23(-0.92\lambda-1)^{2}+2572.45(-0.05\lambda+0.95{\rm cosh}(0.11p+0.4)-1)^{2}-12.96{\rm cosh}^{2}(0.53p+0.16)+19.89=0$ | 96.6% |
| MAAM | KAN man (step 4B) | $7.25E-8.81(-0.83\lambda-1)^{2}-4.08(-p-0.04)^{2}+12.71(-0.71\lambda+(0.3p+1)^{2}-0.86)^{2}+10.29=0$ | 95.4% |