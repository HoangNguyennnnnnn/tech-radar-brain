---
aliases:
- Experimental Setup & LoRA Optimization for Context Compilation
source_count: 4
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
- '[[2026-07-23_260221221_LatentContextCompilation]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2]]'
status: draft
summary: Chi tiết cấu hình phần cứng, siêu tham số huấn luyện LoRA và các biến thể
  điều tiết trong quá trình biên dịch ngữ cảnh.
tags:
- type/concept
type: concept
updated: '2026-07-26'
---

# Cấu hình Thực nghiệm và Tối ưu hóa LoRA trong Nén Ngữ cảnh

Chi tiết cấu hình phần cứng, siêu tham số huấn luyện LoRA và các biến thể điều tiết trong quá trình biên dịch ngữ cảnh.

## Liên quan
- [[Prompt engineering]]
- [[RepLiQA Benchmark và Cấu hình Thực nghiệm Hệ thống]]
- [[Llama 3.1 8B]]
- [[LoRA (Low-Rank Adaptation)]]
- [[Đánh giá Điểm chuẩn và Trường hợp Sử dụng của Nén Ngữ cảnh]]
- [[Thông số Thực nghiệm và Môi trường Huấn luyện Latent Context Compilation]]

## Cập nhật [2026-07-26]

## Cập nhật từ truy vấn (Reactive CEGAR)

> Câu hỏi: 今日のメモによると、私は今日何を試しましたか？その感想はどうでしたか？

**Fact đã pin:**
- **Cơ chế hoạt động của CoVe:** Trang wiki hiện tại chưa mô tả 4 bước cụ thể của quy trình Chain-of-Verification (Generate Baseline Response, Plan Verifications, Execute Verifications, Generate Final Verified Response).
- **Các biến thể thực thi (Execution Variants):** Trang wiki thiếu thông tin về các biến thể thực thi của bước Execute Verifications như Joint, 2-Step, Factored và Factor+Revise, vốn là các đóng góp quan trọng để giảm thiểu sự lặp lại ảo giác.
- **Kết quả thực nghiệm:** Trang wiki thiếu các kết quả định lượng chính từ bài báo (như việc CoVe cải thiện FACTSCORE từ 55.9 lên 71.4 trong tác vụ tạo tiểu sử) và sự so sánh hiệu quả giữa các phương pháp CoVe với các baseline như ChatGPT hay PerplexityAI.

[[Latent Context Compilation]]: Distilling Long Context into Compact Portable
Memory
Zeju Li 1 2 Yizhou Zhou † 2 Qiang Xu † 1
Abstract
Efficient long-context LLM deployment is stalled
by a dichotomy between [[Amortized Compression]],
which struggles with out-of-distribution gener-
alization, and Test-Time Training, which incurs
prohibitive [[Synthetic Data]] costs and requires mod-
ifying model weights, creating stateful param-
eters that complicate concurrent serving. We
proposeLatent Context Compilation, a frame-
work that fundamentally shifts context process-
ing from adaptation to compilation. By utiliz-
ing a [[Disposable LoRA module]] as a compiler,
we distill long contexts into compactbuffer to-
kens—stateless, portable memory artifacts that are
plug-and-play compatible with frozen base mod-
els. Crucially, we introduce a self-aligned opti-
mization strategy that eliminates the need for syn-
thetic context-relevant QA pairs. By regularizing
[[Context Reconstruction Task]] with context-agnostic
random queries, we force compressed tokens to
reside within the model’s existing instruction-
following manifold. Experiments with Llama-3.1-
8B demonstrate that Latent Context Compilation
preserves fine-grained details and reasoning ca-
pabilities where prior methods falter, effectively
decoupling memory density from model parame-
ters even at a 16×compression ratio.
1. Introduction
While LLMs now support million-token windows, the
quadratic cost of attention and prohibitive [[KV Cache]] foot-
prints create a “[[Context Bottleneck]]” that renders scalable
deployment cost-prohibitive. Consequently, High-Fidelity
Context Compression has become imperative to reduce in-
put length without compromising semantic integrity.
†Corresponding Author 1The Chinese University of
Hong Kong 2Bytedance. Correspondence to: Zeju
Li <zjli24@cse.cuhk.edu.hk>, Yizhou Zhou <zhouy-
izhou@bytedance.com>, Qiang Xu<qxu@cse.cuhk.edu.hk>.
Preprint. February 26, 2026.
Current approaches generally fall into two paradigms, each
facing a fundamental trade-off. The first, Amortized Com-
pression (or General Context Compression), learns a fixed
policy to compress inputs. Methods like [[LLMLingua]] (Pan
et al., 2024), 500xCompressor (Li et al., 2025), and ICAE
(Ge et al., 2023) are efficient but suffer from a general-
ization gap: a compressor trained on a pre-defined corpus
inevitably struggles to capture the fine-grained nuances of
out-of-distribution (OOD) contexts at test time. They of-
ten sacrifice detail for brevity, making them unsuitable for
precision-critical tasks.
To bridge this gap, recent research has pivoted towards
Instance-Specific Optimization, leveraging the emerging
paradigm of “Test-Time Compute” to adapt models dy-
namically. This landscape is generally divided into two
streams, yet neither fully resolves the efficiency-deployment
dilemma.
• [[Test-Time Adaptation (TTA)]](Hu et al., 2025; Niu et al.,
2024), optimizes the model to align with the test data
distribution. While effective for mitigating domain
shifts, TTA primarily targets prediction robustness
rather than dimensionality reduction; the raw context
is still required as input, leaving the prohibitive com-
putational overhead unresolved.
• [[Test-Time Training (TTT)]](Wang et al., 2024; Cao et al.,
2025; Muhtar et al., 2024), attempts to address this
by “memorizing” specific context content directly into
model parameters. However, this introduces signifi-
cantarchitectural friction. By encoding memory into
weights, these methods transform the LLM from a
stateless engine into a stateful entity. While these
weights are technically swappable, managing concur-
rent requests with different parameter states precludes
standard KV-caching optimizations and complicates
high-throughput serving. Furthermore, this parameter
coupling risks degrading general reasoning capabilities
due to overfitting on the specific context.
In this paper, we proposeLatent Context Compilation,
a novel framework that fundamentally shifts context pro-
cessi