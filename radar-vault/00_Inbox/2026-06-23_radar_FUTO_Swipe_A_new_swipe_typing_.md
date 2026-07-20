---
type: rss-capture
created: 2026-06-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://swipe.futo.tech/
published: "Tue, 23 Jun 2026 17:50:22 +0000"
---

# FUTO Swipe – A new swipe typing model

> Nguồn: https://swipe.futo.tech/ · 📅 Tue, 23 Jun 2026 17:50:22 +0000

In August 2024, we launched a dataset collection effort on the swipe.futo.org domain to collect QWERTY English swipes.
 Users would voluntarily visit the webpage on their mobile phone and be given instructions and information about the dataset. After consenting,
 they would be given sentences, primarily from Wikipedia, and would be asked to swipe them word-by-word. 
 In the end, this produced over 1 million swipes. We filtered out a small set of low-quality swipes. In March 2025, we released a dataset of 1 million swipes under the MIT license, and it is available today on HuggingFace. 
 We made heavy use of this data to train our models and to evaluate different swipe typing systems. 
 
 
 Our architecture includes three model types. 
 The Encoder model is a universal layout-agnostic and language-agnostic, and is used for making swipe typing predictions in the general case. However, it does not offer cutting-edge accuracy. 
 The ContextLM model is a very small language model that is trained for a single language. It's used to improve the quality of predictions by eliminating nonsensical words given the preceding words in the sentence. It only requires text data for training. 
 Finally, the decoder is a language-specific and layout-specific model that learns layout's peculiarities and achieves leading accuracy. As it requires swipe typing data for a specific layout and language for training, we only have a QWERTY English decoder for now. 
 With all 3 models and with a beam width of 300, we achieve a top-4 fail rate of only ~4% on our test set. Ignoring out-of-vocabulary cases, the error rate is below 1%. 
 
 
 The encoder model is just 635,140 parameters, and the decoder is 304,155 extra. The biggest one is the ContextLM at 1.5 million, but 1.1 million of that is just embeddings. This brings us to 1,364,271 active parameters, or 2,494,767 total parameters. 
 This means the footprint of the models are very small, and the model can run on low-end devices in milliseconds. In addition, the environmental costs involved in training the models were also very low, because we never needed more than 1 workstation GPU! 
 The models themselves are only half of the story when going from a swipe to word predictions. The model predictions are not very useful on their own and it's necessary to perform a dictionary-constrained beam search to score a set of words and find the most likely candidates. 
 For this, we release swipe-library, a library written in C++ that handles the entire inference, decoding, and beam search part so you can easily go from swipe paths to word predictions.
