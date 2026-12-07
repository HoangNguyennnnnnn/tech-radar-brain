---
type: web-capture
source_url: https://arxiv.org/abs/2309.15217
captured: 2026-09-18
tags:
- type/web-capture
- domain/ai
- domain/rag
- domain/evaluation
title: 'Ragas: Automated Evaluation of Retrieval Augmented Generation'
authors: Shahul Es, Jithin James, Luis Espinosa-Anke, Steven Schockaert
arxiv_id: '2309.15217'
created: '2026-09-18'
status: draft
confidence: high
wiki_status: ingested
ingested_at: '2026-09-19'
ingested_hash: a927d3b57474d302a09a78b2d103b573b6f17c17
---

# Ragas: Automated Evaluation of Retrieval Augmented Generation

**Authors:** Shahul Es, Jithin James, Luis Espinosa-Anke, Steven Schockaert
**arXiv:** 2309.15217 · **License:** CC BY 4.0
**GitHub:** https://github.com/explodinggradients/ragas

---

## Abstract

We introduce Ragas (Retrieval Augmented Generation Assessment), a framework for reference-free evaluation of Retrieval Augmented Generation (RAG) pipelines. RAG systems are composed of a retrieval and an LLM based generation module, and provide LLMs with knowledge from a reference textual database, which enables them to act as a natural language layer between a user and textual databases, reducing the risk of hallucinations. Evaluating RAG architectures is, however, challenging because there are several dimensions to consider: the ability of the retrieval system to identify relevant and focused context passages, the ability of the LLM to exploit such passages in a faithful way, or the quality of the generation itself. With Ragas, we put forward a suite of metrics which can be used to evaluate these different dimensions without having to rely on ground truth human annotations. We posit that such a framework can crucially contribute to faster evaluation cycles of RAG architectures, which is especially important given the fast adoption of LLMs.

---

## 1. Introduction

Language Models (LMs) capture a vast amount of knowledge about the world, which allows them to answer questions without accessing any external sources. This idea of LMs as repositories of knowledge emerged shortly after the introduction of BERT (Devlin et al., 2019) and became more firmly established with the introduction of ever larger LMs (Roberts et al., 2020). While the most recent Large Language Models (LLMs) capture enough knowledge to rival human performance across a wide variety of question answering benchmarks (Bubeck et al., 2023), the idea of using LLMs as knowledge bases still has two fundamental limitations:

1. **Temporal limitation**: LLMs are not able to answer questions about events that have happened after they were trained.
2. **Long-tail knowledge**: Even the largest models struggle to memorise knowledge that is only rarely mentioned in the training corpus (Kandpal et al., 2022; Mallen et al., 2023).

The standard solution to these issues is to rely on Retrieval Augmented Generation (RAG) (Lee et al., 2019; Lewis et al., 2020; Guu et al., 2020). Answering a question then essentially involves retrieving relevant passages from a corpus and feeding these passages, along with the original question, to the LM.

While initial approaches relied on specialised LMs for retrieval-augmented language modelling (Khandelwal et al., 2020; Borgeaud et al., 2022), recent work has suggested that simply adding retrieved documents to the input of a standard LM can also work well (Khattab et al., 2022; Ram et al., 2023; Shi et al., 2023), thus making it possible to use retrieval-augmented strategies in combination with LLMs that are only available through APIs.

While the usefulness of retrieval-augmented strategies is clear, their implementation requires a significant amount of tuning, as the overall performance will be affected by the retrieval model, the considered corpus, the LM, or the prompt formulation, among others. Automated evaluation of retrieval-augmented systems is thus paramount.

In practice, RAG systems are often evaluated in terms of the language modelling task itself, i.e. by measuring perplexity on some reference corpus. However, such evaluations are not always predictive of downstream performance (Wang et al., 2023c). Moreover, this evaluation strategy relies on the LM probabilities, which are not accessible for some closed models (e.g. ChatGPT and GPT-4).

Ragas is available at https://github.com/explodinggradients/ragas. The framework provides an integration with both llama-index and Langchain, the most widely used frameworks for building RAG solutions, thus enabling developers to easily integrate Ragas into their standard workflow.

---

## 2. Related Work

### 2.1 Estimating Faithfulness Using LLMs

The problem of detecting hallucinations in LLM generated responses has been extensively studied (Ji et al., 2023). Several authors have suggested the idea of predicting factuality using a few-shot prompting strategy (Zhang et al., 2023). Recent analyses, however, suggest that existing models struggle with detecting hallucination when using standard prompting strategies (Li et al., 2023; Azaria and Mitchell, 2023). Other approaches rely on linking the generated responses to facts from an external knowledge base (Min et al., 2023), but this is not always possible.

Yet another strategy is to inspect the probabilities assigned to individual tokens, where we would expect the model to be less confident in hallucinated answers than in factual ones. For instance:

- **BARTScore** (Yuan et al., 2021): Estimates factuality by looking at the conditional probability of the generated text given the input.
- **Kadavath et al. (2022)**: Uses the observation that LLMs provide well-calibrated probabilities when answering multiple-choice questions — essentially converts validating answers into a true/false multiple-choice task.
- **Azaria and Mitchell (2023)**: Proposes training a supervised classifier on the weights from one of the hidden layers of the LLM, to predict whether a given statement is true or not. While performing well, the need to access hidden states makes it unsuitable for API-based systems.
- **SelfCheckGPT** (Manakul et al., 2023): For models without token probabilities (e.g. ChatGPT, GPT-4), samples multiple answers. Core idea: factual answers are more stable — different samples will be semantically similar, whereas hallucinated answers diverge.

### 2.2 Automated Evaluation of Text Generation Systems

LLMs have also been leveraged to automatically evaluate other aspects of generated text fragments, beyond factuality:

- **GPTScore** (Fu et al., 2023): Uses a prompt specifying the considered aspect (e.g. fluency) and scores passages based on the average probability of generated tokens.
- **Direct scoring**: Asks ChatGPT to evaluate a particular aspect by providing a score between 0 and 100, or by providing a rating on a 5-star scale (Wang et al., 2023a). Strong results but sensitive to prompt design.
- **Pairwise ranking**: Uses an LLM to select the best answer among candidates (Wang et al., 2023b), but the order of presentation can influence results.

In terms of reference-based approaches:
- **BERTScore** (Zhang et al., 2020): Uses contextualised embeddings from pre-trained BERT to compare similarity between generated and reference answers.
- **MoverScore** (Zhao et al., 2019): Similar approach using contextualised embeddings.
- **BARTScore** (Yuan et al., 2021): Uses reference answers to compute precision (probability of generating the answer given the reference) and recall (probability of generating the reference given the answer).

---

## 3. Evaluation Strategies

We consider a standard RAG setting, where given a question q, the system first retrieves some context c(q) and then uses the retrieved context to generate an answer a_s(q). We focus on metrics that are fully self-contained and **reference-free**. We focus on three quality aspects:

1. **Faithfulness**: The answer should be grounded in the given context (avoid hallucinations, ensure retrieved context acts as justification).
2. **Answer Relevance**: The generated answer should address the actual question provided.
3. **Context Relevance**: The retrieved context should be focused, containing as little irrelevant information as possible.

All prompts are evaluated using the **gpt-3.5-turbo-16k** model via OpenAI API.

### 3.1 Faithfulness

The answer a_s(q) is faithful to the context c(q) if the claims made in the answer can be inferred from the context.

**Method (2 steps):**

**Step 1 — Statement extraction:** Use LLM to decompose the answer into a set of statements S(a_s(q)):
> "Given a question and answer, create one or more statements from each sentence in the given answer."

**Step 2 — Verification:** For each statement s_i in S, determine if s_i can be inferred from c(q) using verification function v(s_i, c(q)):
> "Consider the given context and following statements, then determine whether they are supported by the information present in the context. Provide a brief explanation for each statement before arriving at the verdict (Yes/No)."

**Score:** F = |V| / |S|
- |V| = number of supported statements
- |S| = total number of statements

### 3.2 Answer Relevance

The answer a_s(q) is relevant if it directly addresses the question in an appropriate way. Assessment does **not** consider factuality but penalises incomplete or redundant answers.

**Method:**
1. For the given answer a_s(q), prompt LLM to generate n potential questions q_i:
   > "Generate a question for the given answer."
2. Obtain embeddings for all questions using **text-embedding-ada-002** model.
3. Calculate similarity sim(q, q_i) with original question q as cosine between embeddings.
4. Answer relevance score AR = mean of sim(q, q_i) for all generated questions.

### 3.3 Context Relevance

Context c(q) is relevant to the extent it exclusively contains information needed to answer the question. Penalises inclusion of redundant information.

**Method:**
1. Given question q and context c(q), LLM extracts subset of sentences S_ext from c(q) crucial to answer q:
   > "Please extract relevant sentences from the provided context that can potentially help answer the following question. If no relevant sentences are found, or if you believe the question cannot be answered from the given context, return the phrase 'Insufficient Information'."
2. Context relevance score = |S_ext| / |total sentences in c(q)|

---

## 4. The WikiEval Dataset

To evaluate the framework, a new dataset called **WikiEval** was created (available at https://huggingface.co/datasets/explodinggradients/WikiEval).

**Construction:**
1. Selected 50 Wikipedia pages covering events since start of 2022 (beyond training cutoff), prioritising those with recent edits.
2. Used ChatGPT to suggest a question answerable from the introductory section of each page.
3. Used ChatGPT to answer the generated question given the introductory section as context.

**Annotation:**
- All questions annotated along the three quality dimensions by two annotators (fluent in English).
- Inter-annotator agreement:
  - **Faithfulness**: ~95%
  - **Context relevance**: ~95%
  - **Answer relevance**: ~90%
- Disagreements resolved after discussion.

### 4.1 Faithfulness Annotation
Used ChatGPT to answer the question **without** any additional context. Annotators judged which answer was most faithful given the question and corresponding Wikipedia page.

### 4.2 Answer Relevance Annotation
Used ChatGPT to generate deliberately incomplete answers:
> "Answer the given question in an incomplete manner."
Annotators compared with the standard answer for higher answer relevance.

### 4.3 Context Relevance Annotation
Added additional sentences to context by scraping back-links to the Wikipedia page (related but less relevant information). For pages without back-links, used ChatGPT to complete the context.

---

## 5. Experiments

Agreement between Ragas metrics and human assessments (accuracy — fraction of instances where model agrees with annotators):

| Method | Faithfulness | Answer Relevance | Context Relevance |
|---|---|---|---|
| **GPT Score** (baseline 1) | Lower | Lower | Lower |
| **GPT Ranking** (baseline 2) | Lower | Lower | Lower |
| **Ragas** (proposed) | **High accuracy** | **Moderate** (subtle differences) | **Hardest** (ChatGPT struggles with sentence selection for longer contexts) |

**Key findings:**
- Ragas predictions are much closer aligned with human judgements than both baselines.
- Faithfulness: Ragas predictions are in general highly accurate.
- Answer relevance: Agreement lower, largely because differences between candidate answers are often very subtle.
- Context relevance: Hardest quality dimension to evaluate — ChatGPT often struggles with selecting crucial sentences, especially for longer contexts.

---

## 6. Conclusions

- Highlighted the need for **automated reference-free evaluation** of RAG systems.
- Argued need for framework assessing: faithfulness (grounded in context), answer relevance (addresses question), context relevance (focused retrieval).
- Introduced **WikiEval** dataset with human judgements of the three aspects.
- Described **Ragas** implementation — easy to use, provides valuable insights without ground truth.
- Evaluation on WikiEval showed Ragas predictions closely aligned with human predictions, especially for **faithfulness** and **answer relevance**.

---

## References

- Azaria and Mitchell (2023). The internal state of an LLM knows when its lying. CoRR, abs/2304.13734.
- Borgeaud et al. (2022). Improving language models by retrieving from trillions of tokens. ICML 2022.
- Bubeck et al. (2023). Sparks of artificial general intelligence: Early experiments with GPT-4. arXiv:2303.12712.
- Devlin et al. (2019). BERT: Pre-training of deep bidirectional transformers for language understanding. NAACL-HLT 2019.
- Fu et al. (2023). GPTScore: Evaluate as you desire. CoRR, abs/2302.04166.
- Guu et al. (2020). Retrieval augmented language model pre-training. ICML 2020.
- Ji et al. (2023). Survey of hallucination in natural language generation. ACM Computing Surveys.
- Kadavath et al. (2022). Language models (mostly) know what they know. CoRR, abs/2207.05221.
- Kandpal et al. (2022). Large language models struggle to learn long-tail knowledge. CoRR, abs/2211.08411.
- Khandelwal et al. (2020). Generalization through memorization: Nearest neighbor language models. ICLR 2020.
- Khattab et al. (2022). Demonstrate-search-predict: Composing retrieval and language models for knowledge-intensive NLP. CoRR, abs/2212.14024.
- Lee et al. (2019). Latent retrieval for weakly supervised open domain question answering. ACL 2019.
- Lewis et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. NeurIPS 2020.
- Li et al. (2023). HaluEval: A large-scale hallucination evaluation benchmark for LLMs. CoRR, abs/2305.11747.
- Liu et al. (2023). Lost in the middle: How language models use long contexts. arXiv:2307.03172.
- Mallen et al. (2023). When not to trust language models: Investigating effectiveness of parametric and non-parametric memories. ACL 2023.
- Manakul et al. (2023). SelfCheckGPT: Zero-resource black-box hallucination detection for generative LLMs. CoRR, abs/2303.08896.
- Min et al. (2023). FActScore: Fine-grained atomic evaluation of factual precision in long form text generation. CoRR, abs/2305.14251.
- Ram et al. (2023). In-context retrieval-augmented language models. CoRR, abs/2302.00083.
- Roberts et al. (2020). How much knowledge can you pack into the parameters of a language model? EMNLP 2020.
- Shi et al. (2023). REPLUG: Retrieval-augmented black-box language models. CoRR, abs/2301.12652.
- Wang et al. (2023a). Is ChatGPT a good NLG evaluator? A preliminary study. CoRR, abs/2303.04048.
- Wang et al. (2023b). Large language models are not fair evaluators. CoRR, abs/2305.17926.
- Wang et al. (2023c). KNN-LM does not improve open-ended text generation. CoRR, abs/2305.14625.
- Yuan et al. (2021). BARTScore: Evaluating generated text as text generation. NeurIPS 2021.
- Zhang et al. (2023). Interpretable unified language checking. CoRR, abs/2304.03728.
- Zhang et al. (2020). BERTScore: Evaluating text generation with BERT. ICLR 2020.
- Zhao et al. (2019). MoverScore: Text generation evaluating with contextualized embeddings and earth mover distance. EMNLP-IJCNLP 2019.