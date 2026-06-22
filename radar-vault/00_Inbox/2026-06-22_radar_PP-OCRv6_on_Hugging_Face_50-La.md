---
created: 2026-06-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/blog/PaddlePaddle/pp-ocrv6
published: "Mon, 22 Jun 2026 13:18:56 GMT"
---

# PP\-OCRv6 on Hugging Face: 50\-Language OCR from 1\.5M to 34\.5M Parameters

> Nguồn: https://huggingface.co/blog/PaddlePaddle/pp-ocrv6 · 📅 Mon, 22 Jun 2026 13:18:56 GMT

Hugging Face 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Back to Articles 
 PP-OCRv6 on Hugging Face: 50-Language OCR from 1.5M to 34.5M Parameters 
 Team Article Published
 June 22, 2026 
 
 
 Upvote 1 
 
 
 
 
 
 
 
 AlexZhang AlexTransformer Follow 
 
 
 
 PaddlePaddle 
 
 
 cuicheng ChengCui Follow 
 
 
 
 PaddlePaddle 
 
 
 Jun Zhang jzhang533 Follow 
 
 
 
 PaddlePaddle 
 
 
 Manhui Lin gggdddfff Follow 
 
 
 
 PaddlePaddle 
 
 
 Yue Zhang xiaohei66 Follow 
 
 
 
 PaddlePaddle 
 
 
 yubo zhangyubo0722 Follow 
 
 
 
 PaddlePaddle 
 
 
 leo-q8 leo-q8 Follow 
 
 
 
 PaddlePaddle 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Evaluate PP-OCRv6 online, then integrate lightweight, production-ready OCR with PaddlePaddle, Transformers, or ONNX Runtime backend. 
 PP-OCRv6 is the latest generation of PaddleOCR’s universal OCR model family. It is designed for real-world text detection and recognition across documents, screenshots, multilingual images, digital displays, industrial labels, and scene text. 
 
 The model family scales from 1.5M to 34.5M parameters , with three tiers: tiny , small , and medium . The medium and small tiers support 50 languages , including Simplified Chinese, Traditional Chinese, English, Japanese, and 46 Latin-script languages. Try PP-OCRv6 online quickly: PP-OCRv6 Online Demo . 
 
 On PaddleOCR’s official in-house multi-scenario OCR benchmarks, PP-OCRv6_medium reaches 86.2% detection Hmean and 83.2% recognition accuracy . Compared with PP-OCRv5_server, it improves text detection by +4.6 percentage points and text recognition by +5.1 percentage points . 
 
 PP-OCRv6 focuses on a practical OCR need: producing accurate, structured text outputs with small models and flexible deployment options. For a deeper discussion of why specialized OCR models remain useful in the VLM era, see our previous blog: PP-OCRv5 on Hugging Face: A Specialized Approach to OCR . 
 What’s new in PP-OCRv6 
 PP-OCRv6 introduces archite
