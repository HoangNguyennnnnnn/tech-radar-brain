---
confidence: high
created: 2026-06-19
dataset: wikipedia
ingested_at: '2026-07-24'
ingested_hash: 89dc461a762b42adf5c17397cf444374b2504c74
source: https://en.wikipedia.org/wiki/Transformer_(deep_learning)
status: review
tags:
- domain/knowledge
- type/concept
type: concept
wiki_status: ingested
---

# Transformer (deep learning)

In deep learning, the transformer is a family of artificial neural network architectures based on the multi-head attention mechanism, in which text is converted to numerical representations called tokens, and each token is converted into a vector via lookup from a word embedding table. At each layer, each token is then contextualized within the scope of the context window with other (unmasked) tokens via a parallel multi-head attention mechanism, allowing the signal for key tokens to be amplified and less important tokens to be diminished. Because self-attention alone is permutation-invariant, transformers inject positional information, typically through positional encodings or learned positional embeddings, so token order can affect the output.