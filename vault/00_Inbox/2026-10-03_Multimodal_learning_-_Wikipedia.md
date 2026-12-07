---
type: web-capture
created: 2026-10-03
tags:
- type/web-capture
status: draft
confidence: low
source: https://en.wikipedia.org/wiki/Multimodal_learning
wiki_status: ingested
ingested_at: '2026-11-10'
ingested_hash: 8f7b10b7d7b0acac8380857d67c8ee3a68fb7e47
---

# Multimodal learning - Wikipedia

> Nguồn: https://en.wikipedia.org/wiki/Multimodal_learning

From Wikipedia, the free encyclopedia 
 
 
 
 Machine learning methods using multiple input modalities 
 Part of a series on 
 Machine learning and 
 data mining 
 Paradigms 
 Supervised learning 
 Unsupervised learning 
 Semi-supervised learning 
 Self-supervised learning 
 Reinforcement learning 
 Transfer learning 
 Meta-learning 
 Few-shot learning 
 Zero-shot learning 
 Online learning 
 Batch learning 
 Curriculum learning 
 Rule-based learning 
 Neuro-symbolic AI 
 Neuromorphic engineering 
 Quantum machine learning 
 
 
 
 Problems 
 Classification 
 Generative modeling 
 Regression 
 Clustering 
 Dimensionality reduction 
 Density estimation 
 Anomaly detection 
 Data cleaning 
 AutoML 
 Association rules 
 Semantic analysis 
 Structured prediction 
 Feature engineering 
 Feature learning 
 Learning to rank 
 Grammar induction 
 Ontology learning 
 Multimodal learning 
 
 
 
 Supervised learning 
 ( classification • regression ) 
 
 Apprenticeship learning 
 Decision trees 
 Ensembles Bagging 
 Boosting 
 Random forest 
 
 k -NN 
 Linear regression 
 Naive Bayes 
 Artificial neural networks 
 Logistic regression 
 Perceptron 
 Relevance vector machine (RVM) 
 Support vector machine (SVM) 
 
 
 
 Clustering 
 BIRCH 
 CURE 
 Hierarchical 
 k -means 
 Fuzzy 
 Expectation–maximization (EM) 
 
 DBSCAN 
 OPTICS 
 Mean shift 
 
 
 
 Dimensionality reduction 
 Factor analysis Exploratory 
 
 CCA 
 ICA 
 LDA 
 NMF 
 PCA 
 PGD 
 t-SNE 
 SDL 
 
 
 
 Structured prediction 
 Graphical models Bayes net 
 Conditional random field 
 Hidden Markov 
 
 
 
 
 Anomaly detection 
 RANSAC 
 k -NN 
 Local outlier factor 
 Isolation forest 
 
 
 
 Neural networks 
 Autoencoder 
 Deep learning 
 Feedforward neural network 
 Recurrent neural network LSTM 
 GRU 
 ESN 
 reservoir computing 
 
 Boltzmann machine Restricted 
 
 GAN 
 Diffusion model 
 SOM 
 Convolutional neural network U-Net 
 LeNet 
 AlexNet 
 DeepDream 
 
 Neural field Neural radiance field 
 Physics-informed neural networks 
 
 Transformer Vision 
 
 Mamba 
 Spiking neural network 
 Memtransistor 
 Electrochemical RAM (ECRAM) 
 
 
 
 Reinforcement learning 
 Q-learning 
 Policy gradient 
 SARSA 
 Temporal difference (TD) 
 Multi-agent Self-play 
 
 
 
 
 Learning with humans 
 Active learning 
 Crowdsourcing 
 Human-in-the-loop 
 Mechanistic interpretability 
 RLHF 
 
 
 
 Model diagnostics 
 Coefficient of determination 
 Confusion matrix 
 Learning curve 
 ROC curve 
 
 
 
 Mathematical foundations 
 Kernel machines 
 Bias–variance tradeoff 
 Computational learning theory 
 Empirical risk minimization 
 Occam learning 
 PAC learning 
 Statistical learning 
 VC theory 
 Topological deep learning 
 
 
 
 Journals and conferences 
 AAAI 
 CVPR 
 ECCV 
 ECML PKDD 
 EMNLP 
 ICCV 
 NeurIPS 
 ICML 
 ICLR 
 IJCAI 
 ML 
 JMLR 
 
 
 
 Related articles 
 Glossary of artificial intelligence 
 List of datasets for machine-learning research List of datasets in computer vision and image processing 
 
 Outline of machine learning 
 
 
 
 v 
 t 
 e 
 
 
 Multimodal learning is a type of deep learning that integrates and processes multiple types of data, referred to as modalities , such as text, audio, images, or video. This integration allows for a more holistic understanding of complex data, improving model performance in tasks like visual question answering, cross-modal retrieval , [ 1 ] text-to-image generation, [ 2 ] aesthetic ranking, [ 3 ] and image captioning. [ 4 ] 
 Multimodal learning was proposed in 2011 at the beginning of the deep learning period. [ 5 ] Large multimodal models , such as Google Gemini and GPT-4o , have become increasingly popular since 2023, enabling increased versatility and a broader understanding of real-world phenomena. [ 6 ] 
 
 Motivation 
 [ edit ] 
 Data usually comes with different modalities which carry different information. For example, it is very common to caption an image to convey the information not presented in the image itself. Similarly, sometimes it is more straightforward to use an image to describe information which may not be obvious from text. As a result, if different words appear in similar images, then these words likely describe the same thing. Conversely, if a word is used to describe seemingly dissimilar images, then these images may represent the same object. Thus, in cases dealing with multi-modal data, it is important to use a model which is able to jointly represent the information such that the model can capture the combined information from different modalities. 
 
 Multimodal transformers 
 [ edit ] 
 This section is an excerpt from Large language model § Multimodality . [ edit ] 
 Multimodality means having multiple modalities, where a " modality " refers to a type of input or output, such as video, image, audio, text, proprioception , etc. [ 7 ] For example, Google PaLM model was fine-tuned into a multimodal model and applied to robotic control . [ 8 ] LLaMA models have also been turned multimodal using the tokenization method, to allow image inputs, [ 9 ] and video inputs. [ 10 ] GPT-4o can process and generate text, audio and images. [ 11 ] 
 A common method to create multimodal models out of an LLM is to "tokenize" the output of a trained encoder. Concretely, one can construct an LLM that can understand images as follows: take a trained LLM, and take a trained image encoder E {\displaystyle E} . Make a small multilayer perceptron f {\displaystyle f} , so that for any image y {\displaystyle y} , the post-processed vector f ( E ( y ) ) {\displaystyle f(E(y))} has the same dimensions as an encoded token. That is an "image token". Then, one can interleave text tokens and image tokens. The compound model is then fine-tuned on an image-text dataset. This basic construction can be applied with more sophistication to improve the model. The image encoder may be frozen to improve stability. [ 12 ] This type of method, where embeddings from multiple modalities are fused and the predictor is trained on the combined embeddings, is called early fusion . 
 Another method, called intermediate fusion , involves each modality being first processed independently to obtain modality-specific representations; then these intermediate representations are fused together. [ 13 ] In general, cross-attention is used for integrating information from different modalities. As an example, the Flamingo model uses cross-attention layers to inject visual information into its pre-trained language model. [ 14 ] 
 
 
 This section is an excerpt from Transformer (deep learning) § Multimodality . [ edit ] 
 Transformers can also be used/adapted for modalities (input or output) beyond just text, usually by finding a way to "tokenize" the modality. 
 Multimodal models can either be trained from scratch, or by finetuning. A 2022 study found that transformers pretrained only on natural language can be finetuned on only 0.03% of parameters and become competitive with LSTMs on a variety of logical and visual tasks, demonstrating transfer learning . [ 15 ] The LLaVA was a vision-language model composed of a language model (Vicuna-13B) [ 16 ] and a vision model ( ViT -L/14), connected by a linear layer. Only the linear layer is finetuned. [ 17 ] 
 Vision transformers adapt the transformer to computer vision by breaking down input images as a series of patches, turning them into vectors, and treating them like embedding vector of tokens in a standard transformer. [ citation needed ] 
 Conformer and later Whisper [ 18 ] follow the same pattern for speech recognition , first turning the speech signal into a spectrogram , which is then treated like an image, i.e. broken down into a series of patches, turned into vectors and treated like embedding vector of tokens in a standard transformer. 
 Perceivers [ 19 ] [ 20 ] are a variant of transformers designed for multimodality. 
 For image generation, notable architectures are DALL-E 1 (2021), Parti (2022), [ 21 ] Phenaki (2023), [ 22 ] and Muse (2023). [ 23 ] Unlike later models, DALL-E is not a diffusion model . Instead, it uses a decoder-only transformer that autoregressively generates a text, followed by the token representation of an image, which is then converted by a variational autoencoder to an image. [ 24 ] Parti is an encoder–decoder transformer, where the encoder processes a text prompt, and the decoder generates a token representation of an image. [ 25 ] Muse is an encoder-only transformer that is trained to predict masked image tokens from unmasked image tokens. During generation, all input tokens are masked, and the highest-confidence predictions are included for the next iteration, until all tokens are predicted. [ 23 ] Phenaki is a text-to-video model. It is a bidirectional masked transformer conditioned on pre-computed text tokens. The generated tokens are then decoded to a video. [ 22 ] 
 
 
 Models such as CLIP (Contrastive Language–Image Pretraining) learn joint representations of images and text by optimizing contrastive objectives, allowing the model to match images with their corresponding textual descriptions. [ 26 ] 
 
 Multimodal deep Boltzmann machines 
 [ edit ] 
 A Boltzmann machine is a type of stochastic neural network invented by Geoffrey Hinton and Terry Sejnowski in 1985. Boltzmann machines can be seen as the stochastic , generative counterpart of Hopfield nets . They are named after the Boltzmann distribution in statistical mechanics. The units in Boltzmann machines are divided into two groups: visible units and hidden units. Each unit is like a neuron with a binary output that represents whether it is activated or not. [ 27 ] General Boltzmann machines allow connection between any units. However, learning is impractical using general Boltzmann Machines because the computational time is exponential to the size of the machine. [ 28 ] A more efficient architecture is called restricted Boltzmann machine where connection is only allowed between hidden unit and visible unit, which is described in the next section. 
 Multimodal deep Boltzmann machines can process and learn from different types of information, such as images and text, simultaneously. This can notably be done by having a separate deep Boltzmann machine for each modality, for example one for images and one for text, joined at an additional top hidden layer. [ 29 ] 
 
 Applications 
 [ edit ] 
 Multimodal machine learning has numerous applications across various domains: 
 Cross-modal retrieval : cross-modal retrieval allows users to search for data across different modalities (e.g., retrieving images based on text descriptions), improving multimedia search engines and content recommendation systems. [ 30 ] 
 Classification and missing data retrieval : multimodal Deep Boltzmann Machines outperform traditional models like support vector machines and latent Dirichlet allocation in classification tasks and can predict missing data in multimodal datasets, such as images and text. 
 Healthcare diagnostics : multimodal models integrate medical imaging, genomic data, and patient records to improve diagnostic accuracy and early disease detection, especially in cancer screening. [ 31 ] [ 32 ] [ 33 ] 
 Content generation : models like DALL·E generate images from textual descriptions, benefiting creative industries, while cross-modal retrieval enables dynamic multimedia searches. [ 34 ] 
 Robotics and human-computer interaction : multimodal learning improves interaction in robotics and AI by integrating sensory inputs like speech, vision, and touch, aiding autonomous systems and human-computer interaction . 
 Emotion recognition : combining visual, audio, and text data, multimodal systems enhance sentiment analysis and emotion recognition , applied in customer service, social media, and marketing. 
 Code search : multimodal representations combining source code structure (e.g., abstract syntax trees ) with natural language descriptions improve retrieval of relevant code snippets for a given query. [ 35 ] Source code has also been rendered as a two-dimensional pixel image, for instance by converting a method's control-flow graph into a black-and-white image processed with a convolutional neural network to search for malwares. [ 36 ] 
 
 Challenges 
 [ edit ] 
 Multimodal learning is challenging because different modalities can represent and structure information in different ways. [ 37 ] Two common challenges are alignment, determining which parts of different modalities correspond to each other, and fusion, determining how information across modalities should be combined. [ 38 ] Real-world applications of multimodal learning face further challenges specific to multimodal AI, including missing modalities when a data source is unavailable, selecting modalities that provide complementary rather than redundant information, and privacy risks from combining data sources, which may allow individuals to be re-identified even if they are anonymous in each source separately. [ 39 ] 
 
 See also 
 [ edit ] 
 Cross-modal retrieval 
 Vision-language model 
 Hopfield network 
 Markov random field 
 Markov chain Monte Carlo 
 SGLang 
 
 References 
 [ edit ] 
 ↑ Hendriksen, Mariya; Bleeker, Maurits; Vakulenko, Svitlana; van Noord, Nanne; Kuiper, Ernst; de Rijke, Maarten (2021). "Extending CLIP for Category-to-image Retrieval in E-commerce". arXiv : 2112.11294 [ cs.CV ]. 
 ↑ "Stable Diffusion Repository on GitHub" . CompVis - Machine Vision and Learning Research Group, LMU Munich. 17 September 2022. Archived from the original on January 18, 2023 . Retrieved 17 September 2022 . 
 ↑ LAION-AI/aesthetic-predictor , LAION AI, 2024-09-06 , retrieved 2024-09-08 
 ↑ Mokady, Ron; Hertz, Amir; Bermano, Amit H. (2021). "ClipCap: CLIP Prefix for Image Captioning". arXiv : 2111.09734 [ cs.CV ]. 
 ↑ Ngiam, Jiquan; Khosla, Aditya; Kim, Mingyu; Nam, Juhan; Lee, Honglak; Ng, Andrew Y. (2011-06-28). "Multimodal deep learning" . Proceedings of the 28th International Conference on International Conference on Machine Learning . ICML'11. Madison, WI, USA: Omnipress: 689– 696. ISBN 978-1-4503-0619-5 . {{ cite journal }} : CS1 maint: periodical has ISBN ( link ) 
 ↑ Zia, Tehseen (January 8, 2024). "Unveiling of Large Multimodal Models: Shaping the Landscape of Language Models in 2024" . Unite.ai . Retrieved 2024-06-01 . 
 ↑ Kiros, Ryan; Salakhutdinov, Ruslan; Zemel, Rich (18 June 2014). "Multimodal Neural Language Models" . Proceedings of the 31st International Conference on Machine Learning . PMLR: 595– 603. Archived from the original on 2 July 2023 . Retrieved 2 July 2023 . 
 ↑ Driess, Danny; Xia, Fei; Sajjadi, Mehdi S. M.; Lynch, Corey; Chowdhery, Aakanksha; Ichter, Brian; Wahid, Ayzaan; Tompson, Jonathan; Vuong, Quan; Yu, Tianhe; Huang, Wenlong; Chebotar, Yevgen; Sermanet, Pierre; Duckworth, Daniel; Levine, Sergey (1 March 2023). "PaLM-E: An Embodied Multimodal Language Model" . ICML . 202 : 8469– 8488. 
 ↑ Liu, Haotian; Li, Chunyuan; Wu, Qingyang; Lee, Yong Jae (1 April 2023). "Visual Instruction Tuning". NeurIPS . 
 ↑ Zhang, Hang; Li, Xin; Bing, Lidong (1 June 2023). "Video-LLaMA: An Instruction-tuned Audio-Visual Language Model for Video Understanding". EMNLP . arXiv : 2306.02858 . 
 ↑ "OpenAI says natively multimodal GPT-4o eats text, visuals, sound – and emits the same" . The Register . 13 May 2024. 
 ↑ Li, Junnan; Li, Dongxu; Savarese, Silvio; Hoi, Steven (1 January 2023). "BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models" . ICML . 202 : 19730– 19742. 
 ↑ Kumar, Puneet; Khokher, Vedanti; Gupta, Yukti; Raman, Balasubramanian (2021). Hybrid Fusion Based Approach for Multimodal Emotion Recognition with Insufficient Labeled Data . pp. 314– 318. Bibcode : 2021icip.conf...74K . doi : 10.1109/ICIP42928.2021.9506714 . ISBN 978-1-6654-4115-5 . 
 ↑ Alayrac, Jean-Baptiste; Donahue, Jeff; Luc, Pauline; Miech, Antoine; Barr, Iain; Hasson, Yana; Lenc, Karel; Mensch, Arthur; Millican, Katherine; Reynolds, Malcolm; Ring, Roman; Rutherford, Eliza; Cabi, Serkan; Han, Tengda; Gong, Zhitao (6 December 2022). "Flamingo: a Visual Language Model for Few-Shot Learning" . Advances in Neural Information Processing Systems . 35 (12): 23716– 23736. arXiv : 2204.14198 . doi : 10.1093/nsr/nwae403 . PMC 11645129 . PMID 39679213 . Archived from the original on 2 July 2023 . Retrieved 2 July 2023 . 
 ↑ Lu, Kevin; Grover, Aditya; Abbeel, Pieter; Mordatch, Igor (2022-06-28). "Frozen Pretrained Transformers as Universal Computation Engines" . Proceedings of the AAAI Conference on Artificial Intelligence . 36 (7): 7628– 7636. doi : 10.1609/aaai.v36i7.20729 . ISSN 2374-3468 . Archived from the original on 2024-12-02 . Retrieved 2024-08-11 . 
 ↑ "Vicuna: An Open-Source Chatbot Impressing GPT-4 with 90%* ChatGPT Quality | LMSYS Org" . lmsys.org . 30 March 2023. Archived from the original on 2024-08-12 . Retrieved 2024-08-11 . 
 ↑ Liu, Haotian; Li, Chunyuan; Wu, Qingyang; Lee, Yong Jae (2023-12-15). "Visual Instruction Tuning" . Advances in Neural Information Processing Systems . Vol. 36. pp. 34892– 34916. doi : 10.52202/075280-1516 . ISBN 978-1-7138-9911-2 . Archived from the original on 2024-09-26 . Retrieved 2024-08-11 . 
 ↑ Radford, Alec; Kim, Jong Wook; Xu, Tao; Brockman, Greg; McLeavey, Christine; Sutskever, Ilya (2022). "Robust Speech Recognition via Large-Scale Weak Supervision". arXiv : 2212.04356 [ eess.AS ]. 
 ↑ Jaegle, Andrew; Gimeno, Felix; Brock, Andrew; Zisserman, Andrew; Vinyals, Oriol; Carreira, Joao (2021-06-22). "Perceiver: General Perception with Iterative Attention". arXiv : 2103.03206 [ cs.CV ]. 
 ↑ Jaegle, Andrew; Borgeaud, Sebastian; Alayrac, Jean-Baptiste; Doersch, Carl; Ionescu, Catalin; Ding, David; Koppula, Skanda; Zoran, Daniel; Brock, Andrew; Shelhamer, Evan; Hénaff, Olivier (2021-08-02). "Perceiver IO: A General Architecture for Structured Inputs & Outputs". arXiv : 2107.14795 [ cs.LG ]. 
 ↑ "Parti: Pathways Autoregressive Text-to-Image Model" . sites.research.google . Archived from the original on 2024-08-10 . Retrieved 2024-08-09 . 
 1 2 Villegas, Ruben; Babaeizadeh, Mohammad; Kindermans, Pieter-Jan; Moraldo, Hernan; Zhang, Han; Saffar, Mohammad Taghi; Castro, Santiago; Kunze, Julius; Erhan, Dumitru (2022-09-29). "Phenaki: Variable Length Video Generation from Open Domain Textual Descriptions". arXiv : 2210.02399 [ cs.CV ]. 
 1 2 Chang, Huiwen; Zhang, Han; Barber, Jarred; Maschinot, A. J.; Lezama, Jose; Jiang, Lu; Yang, Ming-Hsuan ; Murphy, Kevin; Freeman, William T. (2023-01-02). "Muse: Text-To-Image Generation via Masked Generative Transformers". arXiv : 2301.00704 [ cs.CV ]. 
 ↑ Ramesh, Aditya; Pavlov, Mikhail; Goh, Gabriel; Gray, Scott; Voss, Chelsea; Radford, Alec; Chen, Mark; Sutskever, Ilya (2021-02-26). "Zero-Shot Text-to-Image Generation". arXiv : 2102.12092 [ cs.CV ]. 
 ↑ Yu, Jiahui; Xu, Yuanzhong; Koh, Jing Yu; Luong, Thang; Baid, Gunjan; Wang, Zirui; Vasudevan, Vijay; Ku, Alexander; Yang, Yinfei (2022-06-21). "Scaling Autoregressive Models for Content-Rich Text-to-Image Generation". arXiv : 2206.10789 [ cs.CV ]. 
 ↑ Radford, Alec; Kim, Jong Wook; Hallacy, Chris; Ramesh, Aditya; Goh, Gabriel; Agarwal, Sandhini; Sastry, Girish; Askell, Amanda; Mishkin, Pamela; Clark, Jack; Krueger, Gretchen; Sutskever, Ilya (2021). "Learning Transferable Visual Models From Natural Language Supervision". arXiv : 2103.00020 [ cs.CV ]. 
 ↑ Dey, Victor (2021-09-03). "Beginners Guide to Boltzmann Machine" . Analytics India Magazine . Retrieved 2024-03-02 . 
 ↑ Patel, Shuvam; Chen, Liang; Canoza, Peter; Salahuddin, Sayeef (2020). "Ising model optimization problems on a FPGA accelerated restricted Boltzmann machine". arXiv : 2008.04436 [ cs.ET ]. 
 ↑ "Multimodal Learning with Deep Boltzmann Machine" (PDF) . 2014. Archived (PDF) from the original on 2015-06-21 . Retrieved 2015-06-14 . 
 ↑ Hendriksen, Mariya; Vakulenko, Svitlana; Kuiper, Ernst; de Rijke, Maarten (2023). "Scene-centric vs. Object-centric Image-Text Cross-modal Retrieval: A Reproducibility Study". arXiv : 2301.05174 [ cs.CV ]. 
 ↑ Quach, Katyanna. "Harvard boffins build multimodal AI system to predict cancer" . The Register . Archived from the original on 20 September 2022 . Retrieved 16 September 2022 . 
 ↑ Chen, Richard J.; Lu, Ming Y.; Williamson, Drew F. K.; Chen, Tiffany Y.; Lipkova, Jana; Noor, Zahra; Shaban, Muhammad; Shady, Maha; Williams, Mane; Joo, Bumjin; Mahmood, Faisal (8 August 2022). "Pan-cancer integrative histology-genomic analysis via multimodal deep learning" . Cancer Cell . 40 (8): 865–878.e6. doi : 10.1016/j.ccell.2022.07.004 . ISSN 1535-6108 . PMC 10397370 . PMID 35944502 . S2CID 251456162 . Teaching hospital press release: "New AI technology integrates multiple data types to predict cancer outcomes" . Brigham and Women's Hospital via medicalxpress.com . Archived from the original on 20 September 2022 . Retrieved 18 September 2022 . 
 
 ↑ Shi, Yuge; Siddharth, N.; Paige, Brooks; Torr, Philip HS (2019). "Variational Mixture-of-Experts Autoencoders for Multi-Modal Deep Generative Models". arXiv : 1911.03393 [ cs.LG ]. 
 ↑ Shi, Yuge; Siddharth, N.; Paige, Brooks; Torr, Philip HS (2019). "Variational Mixture-of-Experts Autoencoders for Multi-Modal Deep Generative Models". arXiv : 1911.03393 [ cs.LG ]. 
 ↑ Gu, Jian; Chen, Zimin; Monperrus, Martin (2021). Multimodal Representation for Neural Code Search . pp. 483– 494. arXiv : 2107.00992 . Bibcode : 2021icsm.conf...49G . doi : 10.1109/ICSME52107.2021.00049 . ISBN 978-1-6654-2882-8 . {{ cite book }} : | journal= ignored ( help ) 
 ↑ "Auto-detection of sophisticated malware using lazy-binding control flow graph and deep learning" . Computers & Security . 76 . 2018-07-01. doi : 10.1016/j.co (inactive 11 September 2026). ISSN 0167-4048 . Archived from the original on 2024-04-15 . Retrieved 2026-08-11 . {{ cite journal }} : CS1 maint: DOI inactive as of September 2026 ( link ) 
 ↑ Liang, Paul Pu; Zadeh, Amir; Morency, Louis-Philippe (2024). "Foundations & Trends in Multimodal Machine Learning: Principles, Challenges, and Open Questions". ACM Computing Surveys . 56 (10): 1– 42. doi : 10.1145/3656580 . 
 ↑ Baltrušaitis, Tadas; Ahuja, Chaitanya; Morency, Louis-Philippe (2019). "Multimodal Machine Learning: A Survey and Taxonomy". IEEE Transactions on Pattern Analysis and Machine Intelligence . 41 (2): 423– 443. Bibcode : 2019ITPAM..41..423B . doi : 10.1109/TPAMI.2018.2798607 . PMID 29994351 . 
 ↑ Liu, Xianyuan; Zhang, Jiayang; Zhou, Shuo; et al. (2025). "Towards deployment-centric multimodal AI beyond vision and language" . Nature Machine Intelligence . 7 (10): 1612– 1624. doi : 10.1038/s42256-025-01116-5 . 
 
 
 
 v 
 t 
 e 
 
 Large language models (LLMs) 
 
 List of LLMs 
 AI Companies 
 Benchmarks 
 List of chatbots 
 Foundation model 
 Generative AI 
 
 
 Concepts Language model 
 NLP 
 NLG 
 Computational linguistics 
 Foundation model 
 Small language model 
 Reasoning model 
 Generative pre-trained transformer 
 Transformer Attention 
 KV cache 
 
 Context window 
 Tokenization 
 Word embedding 
 Parameter 
 Hyperparameter 
 Autoregression 
 Mixture of experts (MoE) 
 Inference 
 Model compression Knowledge distillation 
 
 Speculative decoding 
 PagedAttention 
 Neural scaling law 
 Multimodality 
 Open weights 
 
 
 Training, prompting, 
 and alignment Self-supervised learning 
 Supervised learning 
 Fine-tuning Instruction tuning 
 
 RLHF 
 Constitutional AI 
 AI alignment 
 AI safety 
 Mechanistic interpretability 
 Prompt engineering In-context learning 
 Chain-of-thought prompting 
 
 RAG 
 Prompt injection 
 Adversarial machine learning 
 Hallucination 
 Stochastic parrot 
 Glitch token 
 Generative engine optimization 
 
 
 Models Apertus 
 BERT 
 BLOOM 
 Chinchilla 
 Claude 
 DBRX 
 DeepSeek-LLM 
 Gemini Gemma 
 
 GloVe 
 GLM 
 GPT 
 GPT-J 
 PanGu 
 Granite 
 Hy 
 Inkling 
 Jais 
 LaMDA 
 Laguna S 
 Llama 
 MiMo 
 Minerva 
 Mistral and Mixtral 
 Muse Spark Muse Glimmer 
 
 Nemotron 
 PaLM 
 Phi 
 Qwen 
 Seq2seq 
 T5 
 Vicuna 
 Word2vec 
 XLNet 
 
 
 Chatbots and assistants Amazon Q 
 ChatGPT 
 Character.ai 
 Claude Claude Code 
 
 DeepSeek 
 Doubao 
 Ernie Bot 
 Gemini 
 Grok 
 Kimi Kimi Code 
 
 Lumo 
 Microsoft Copilot 
 Meta AI 
 Perplexity AI 
 Sparrow 
 You.com 
 
 
 Agents, coding, 
 and applications AI agent 
 Intelligent agent 
 AutoGPT 
 CrewAI 
 LangChain 
 Manus 
 Model Context Protocol 
 Agent2Agent 
 OpenAI Codex 
 Vibe coding 
 Code generation 
 Question answering 
 Machine translation 
 Text summarization 
 Chatbot 
 Virtual assistant 
 
 
 Software PyTorch 
 TensorFlow 
 Hugging Face 
 llama.cpp 
 LM Studio 
 Ollama 
 SGLang 
 TensorRT-LLM 
 vLLM 
 ONNX 
 OpenVINO 
 Vector database 
 ChromaDB 
 Deep learning software 
 Open-source AI software 
 
 
 Hardware and infrastructure AI data center 
 CUDA 
 GPU 
 High Bandwidth Memory 
 Neural processing unit TPU 
 
 
 
 Benchmarks, evaluation, 
 and detection Language model benchmark 
 MMLU 
 Humanity's Last Exam 
 LMArena 
 LLM-as-a-Judge 
 Perplexity metric 
 GPTZero 
 Artificial intelligence content detection 
 Undetectable.ai 
 
 
 Datasets and data Data set 
 Text corpus 
 Common Crawl 
 The Pile 
 Web scraping 
 Synthetic data 
 Training, validation, and test data sets 
 
 
 Organizations AI21 Labs 
 Alibaba 
 Anthropic 
 Baidu 
 Cohere 
 DeepSeek 
 EleutherAI 
 Google DeepMind 
 Hugging Face 
 Meta AI 
 Microsoft AI 
 Mistral AI 
 MiniMax 
 Moonshot AI 
 Nvidia 
 OpenAI 
 OpenRouter 
 Sarvam AI 
 StepFun 
 Technology Innovation Institute 
 Thinking Machines Lab 
 xAI 
 
 
 People Sam Altman 
 Dario Amodei 
 Yoshua Bengio 
 Aidan Gomez 
 Demis Hassabis 
 Geoffrey Hinton 
 Andrej Karpathy 
 Yann LeCun 
 Percy Liang 
 Liang Wenfeng 
 Christopher D. Manning 
 Arthur Mensch 
 Mira Murati 
 Alec Radford 
 Noam Shazeer 
 Ilya Sutskever 
 Ashish Vaswani 
 Andrew Ng 
 
 
 Social, economic, 
 and governance AI boom 
 AI bubble 
 AI slop 
 AI anthropomorphism 
 AI arms race 
 Chatbot psychosis 
 Competition 
 Copyright 
 Deaths linked to chatbots 
 Dependency (GAID) 
 Environmental impact 
 Regulation 
 Ethics 
 Existential risk 
 In education 
 In healthcare 
 Workplace impact 
 
 
 Category:Large language models 
 
 
 
 
 
 Retrieved from " https://en.wikipedia.org/w/index.php?title=Multimodal_learning&oldid=1377250159 " 
 
 Categories : Artificial neural networks 
 Multimodal interaction 
 
 Hidden categories: Articles with short description 
 Short description is different from Wikidata 
 CS1 maint: periodical has ISBN 
 Articles with excerpts 
 CS1 errors: periodical ignored 
 CS1 maint: DOI inactive as of September 2026