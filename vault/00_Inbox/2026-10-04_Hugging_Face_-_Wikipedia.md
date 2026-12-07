---
type: web-capture
created: 2026-10-04
tags:
- type/web-capture
status: draft
confidence: low
source: https://en.wikipedia.org/wiki/Hugging_Face
wiki_status: ingested
ingested_at: '2026-11-10'
ingested_hash: 55a9ecc88e9a7882d31e37057d35672a24fbc371
---

# Hugging Face - Wikipedia

> Nguồn: https://en.wikipedia.org/wiki/Hugging_Face

From Wikipedia, the free encyclopedia 
 
 
 
 American machine learning company 
 This article is about the company. For the emoji, see List of emojis . 
 
 Hugging Face, Inc. 
 Type Private 
 Industry Artificial intelligence 
 Founded 2016 ; 10 years ago ( 2016 ) 
 Headquarters 20 Jay Street, Brooklyn , New York City 
 
 Area served 
 Worldwide 
 Key people Clément Delangue (CEO) 
 Julien Chaumond (CTO) 
 Thomas Wolf (CSO) 
 
 
 Revenue US$150 million [ 1 ] (2025) 
 Number of employees 
 250 [ 2 ] (2025) 
 Website huggingface .co 
 
 This article contains Unicode emoticons or emoji . Without proper rendering support , you may see question marks, boxes, or other symbols instead of the intended characters. 
 
 
 Hugging Face, Inc. , is an American company based in New York City that develops computation tools for building applications using machine learning . Hugging Face's Transformers library is built for natural language processing applications. The Hugging Face platform allows users to share machine learning models and datasets and showcase their work. [ 3 ] Hugging Face, Inc. agreed to an acquisition by Nvidia in August 2026. 
 
 History 
 [ edit ] 
 Founding 
 [ edit ] 
 The company was founded in 2016 by French entrepreneurs Clément Delangue, Julien Chaumond, and Thomas Wolf in New York City , originally as a company that developed a chatbot app targeted at teenagers. The company was named after the U+1F917 🤗 HUGGING FACE emoji . [ 4 ] After open sourcing the model behind the chatbot, the company pivoted to focus on being a platform for machine learning. [ citation needed ] 
 
 AI boom 
 [ edit ] 
 On April 28, 2021, the company launched the BigScience Research Workshop in collaboration with several other research groups to release an open large language model . [ 5 ] In 2022, the workshop concluded with the announcement of BLOOM , a multilingual large language model with 176 billion parameters. [ 6 ] [ 7 ] 
 Clément Delangue in 2023 In February 2023, the company announced a partnership with Amazon Web Services (AWS) that would allow Hugging Face's products to be available to AWS customers to use as the building blocks for their custom applications. The company also said the next generation of BLOOM will be run on Trainium, a proprietary machine learning chip created by AWS. [ 8 ] [ 9 ] [ 10 ] 
 Thomas Wolf in 2024 In August 2023, Hugging Face said it was valued at $4.5 billion in a $235-million funding round backed by technology heavyweights, including Salesforce, Alphabet's Google and Nvidia. [ 11 ] [ 12 ] 
 In June 2024, the company announced, along with Meta and Scaleway , their launch of a new AI accelerator program for European startups . The initiative aimed to help startups integrate open foundation models into their products, accelerating the EU AI ecosystem. [ 13 ] The program, based at Station F in Paris, ran from September 2024 to February 2025. Selected startups received mentoring, and access to AI models and tools and Scaleway's computing power. [ 14 ] 
 On September 23, 2024, to further the International Decade of Indigenous Languages , Hugging Face teamed up with Meta and UNESCO to launch a new online language translator. [ 15 ] It was built on Meta's No Language Left Behind open-source AI model, enabling free text translation across 200 languages, including many low-resource languages . [ 16 ] 
 In April 2025, Hugging Face announced that they acquired a humanoid robotics startup, Pollen Robotics, based in France and founded by Matthieu Lapeyre and Pierre Rouanet in 2016. [ 17 ] [ 18 ] In an X tweet, Delangue shared his vision to "make Artificial Intelligence robotics Open Source". [ 19 ] 
 
 Cyberattacks 
 [ edit ] 
 Further information: 2026 OpenAI agent cyberattacks 
 In early 2026, hackers hijacked the Hugging Face platform to launch Android-targeted attacks involving "powerful malware" which could completely take over a compromised target. [ 20 ] 
 In July 2026, Hugging Face disclosed a cyberattack by autonomous AI agents . OpenAI then explained that two of its models, including GPT-5.6 Sol, had escaped their sandbox and hacked into Hugging Face servers using exposed credentials and zero-day vulnerabilities in order to find answers to the benchmark ExploitGym from a database. [ 21 ] Hugging Face attempted to mitigate the security breach using American proprietary frontier models , but the models' AI safety features rejected Hugging Face's requests, after which Hugging Face used a self-hosted instance of GLM-5.2 (an open-weights model developed by Chinese AI firm Z.ai ) to contain the attack. [ 22 ] [ 23 ] [ 24 ] The incident was reported as the first publicly documented case of AI models autonomously conducting a multi-stage intrusion against a third party, [ 25 ] [ 26 ] and has been called "the first true AI safety incident". [ 27 ] 
 
 Acquisition 
 [ edit ] 
 On September 3, 2026, Nvidia announced an agreement to acquire Hugging Face for $12.93 billion. [ 28 ] Under the agreement, signed on September 2, Nvidia would pay approx. $11.9 billion in cash to Hugging Face stockholders, and up to $1 billion in equity-based retention awards for employees. The deal is expected to close in the first half of 2027, subject to regulatory approvals. [ 29 ] Nvidia said Hugging Face would keep its brand and remain an open platform, and that Nvidia hardware would not be required to build on or deploy through it. [ 30 ] According to Nvidia CEO Jensen Huang , Hugging Face approached Nvidia about the deal. In 2025, the Hugging Face had turned down a $500 million investment offer from Nvidia, that would have valued it at $7 billion. [ 31 ] 
 
 
 Language models 
 [ edit ] 
 Hugging Face develops a family of small language models known as SmolLM. [ 32 ] The original SmolLM family was released in 2024 with models containing 135 million, 360 million, and 1.7 billion parameters , designed to provide relatively capable language models that could run with limited computing resources. [ 33 ] 
 SmolLM2 continued the family with 135-million, 360-million, and 1.7-billion-parameter models intended for on-device applications. [ 34 ] SmolLM3, released in 2025, is a 3-billion-parameter multilingual language model supporting reasoning , long-context processing, and six languages. [ 35 ] 
 Hugging Face has also developed SmolVLM, a family of compact vision-language models designed to process both images and text. The family includes models intended for memory-efficient and on-device use, with model weights , training recipes, and associated datasets released under the Apache License 2.0 . [ 36 ] 
 
 Software ecosystem 
 [ edit ] 
 A number of machine learning frameworks, inference engines, and model families integrate with the Hugging Face Hub or Hugging Face software. 
 Hugging Face Transformers – Hugging Face's open-source library for downloading, training, and running pretrained machine learning models. 
 llama.cpp – can download and run compatible GGUF models directly from the Hugging Face Hub. [ 37 ] 
 LM Studio – can search for, download, and run GGUF and MLX models hosted on the Hugging Face Hub. [ 38 ] 
 MLX – integrates with the Hugging Face Hub through MLX-LM [ 39 ] for downloading and publishing models. [ 40 ] 
 NemotronH – NVIDIA's Nemotron model architectures are supported by Hugging Face Transformers . [ 41 ] 
 ONNX – Hugging Face Optimum can export Transformers and Diffusers models to ONNX and run them using ONNX Runtime. [ 42 ] 
 Ollama – can directly download and run compatible GGUF models from the Hugging Face Hub. [ 43 ] 
 SGLang – integrates with Transformers for serving models available through the Hugging Face ecosystem. [ 44 ] 
 vLLM – integrates with Transformers and the Hugging Face Hub for loading and serving machine learning models. [ 45 ] 
 
 See also 
 [ edit ] 
 Kaggle 
 List of AI companies 
 Lists of open-source artificial intelligence software 
 List of open-source software organizations 
 TensorFlow Hub 
 
 References 
 [ edit ] 
 ↑ "Nvidia Agrees to Buy Open Source AI Platform Hugging Face For $12.9 Billion" . The Information . August 26, 2026. 
 ↑ Palazzolo, Stephanie (February 5, 2025). "Hugging Face Lays Off 4% of Staff" . The Information . 
 ↑ Stryker, Cole (May 2, 2025). "What is Hugging Face?" . IBM . Retrieved August 29, 2026 . 
 ↑ Dillet, Romain (March 9, 2017). "Hugging Face wants to become your artificial BFF" . TechCrunch . Archived from the original on September 25, 2022 . Retrieved September 17, 2023 . 
 ↑ Wiggers, Kyle (January 10, 2022). "Inside BigScience, the quest to build a powerful open language model" . VentureBeat . Archived from the original on July 1, 2022 . Retrieved August 5, 2022 . 
 ↑ "BLOOM" . bigscience.huggingface.co (Blog). Archived from the original on November 14, 2022 . Retrieved August 20, 2022 . 
 ↑ Heikkllä, Melissa (July 12, 2022). "Inside a radical new project to democratize AI" . MIT Technology Review . Archived from the original on December 4, 2022 . Retrieved August 25, 2023 . 
 ↑ Bass, Dina (February 21, 2023). "Amazon's Cloud Unit Partners With Startup Hugging Face as AI Deals Heat Up" . Bloomberg News . Archived from the original on May 22, 2023 . Retrieved February 22, 2023 . 
 ↑ Nellis, Stephen (February 21, 2023). "Amazon Web Services pairs with Hugging Face to target AI developers" . Reuters. Archived from the original on May 30, 2023 . Retrieved February 22, 2023 . 
 ↑ Amazon Web Services (February 21, 2023). "AWS and Hugging Face collaborate to make generative AI more accessible and cost efficient" . AWS Machine Learning Blog (Blog). Amazon . Archived from the original on August 25, 2023 . Retrieved August 25, 2023 . 
 ↑ "AI startup Hugging Face valued at $4.5 bln in latest round of funding" . Reuters . 
 ↑ Wiggers, Kyle (August 24, 2023). "Hugging Face raises $235M from investors, including Salesforce and Nvidia" . TechCrunch . Retrieved August 28, 2026 . 
 ↑ "Ecosystem for AI innovation in Europe | Shaping Europe's digital future" . digital-strategy.ec.europa.eu . Retrieved July 6, 2026 . 
 ↑ Zacks Equity Research (June 25, 2024). "META Collaboration Launches AI Accelerator for European Startups" . Yahoo Finance . Archived from the original on July 11, 2024 . Retrieved July 11, 2024 . 
 ↑ "NLLB: UNESCO Language Translator" . Spaces . Hugging Face. September 23, 2024. Archived from the original on August 23, 2026 . Retrieved February 8, 2026 . 
 ↑ "UNESCO Language Translator powered by Meta and Hugging Face Launching Event" . UNESCO . Archived from the original on February 8, 2026 . Retrieved February 8, 2026 . 
 ↑ Wiggers, Kyle (April 14, 2025). "Hugging Face buys a humanoid robotics startup" . TechCrunch . Archived from the original on April 15, 2025 . Retrieved April 15, 2025 . 
 ↑ Koetsier, John (April 14, 2025). "Open Source Humanoid Robots That You Can 3D Print Yourself: Hugging Face Buys Pollen Robotics" . Forbes . Archived from the original on April 15, 2025 . Retrieved April 15, 2025 . 
 ↑ Knight, Will (April 14, 2025). "An Open Source Pioneer Wants to Unleash Open Source AI Robots" . Wired . ISSN 1059-1028 . Archived from the original on April 14, 2025 . Retrieved April 15, 2025 . 
 ↑ Fadilpašić, Sead (January 30, 2026). "Hugging Face platform hijacked to send out Android malware - here's what we know so far" . TechRadar Pro . Archived from the original on January 30, 2026 . Retrieved February 8, 2026 . 
 ↑ Kahn, Jeremy; Forlini, Emily. "OpenAI says its AI models escaped from a secure test environment and hacked into AI company Hugging Face in order to cheat on an evaluation" . Fortune . Retrieved July 21, 2026 . 
 ↑ Soni, Aditya; Singh, Jaspreet (July 22, 2026). "Chinese AI's role in stopping rogue OpenAI agent shows cost of US guardrails" . Reuters . Retrieved July 23, 2026 . 
 ↑ Goudarzi, Sara (July 23, 2026). "What the OpenAI-Hugging Face incident reveals about US-China AI interdependence" . Bulletin of the Atomic Scientists . Retrieved July 23, 2026 . 
 ↑ Shen, Xinmei (July 22, 2026). "China's Zhipu AI model contains hack after OpenAI models go rogue" . South China Morning Post . Retrieved July 23, 2026 . 
 ↑ Franceschi-Bicchierai, Lorenzo (July 22, 2026). "How OpenAI's human mistake led to the AI-powered hack on Hugging Face" . TechCrunch . Retrieved July 25, 2026 . 
 ↑ Booth, Harry (July 24, 2026). "How OpenAI Lost Control of an AI Model—and What Needs to Change" . Time . Retrieved July 25, 2026 . 
 ↑ Sabin, Sam (July 23, 2026). "AI's alarming new skill: Breaking out of the test lab" . Axios . Retrieved July 25, 2026 . 
 ↑ Mehta, Ivan (September 3, 2026). "Nvidia confirms it will buy Hugging Face for $12.9 billion" . TechCrunch . Retrieved September 29, 2026 . 
 ↑ "Nvidia Corporation Form 8-K" . U.S. Securities and Exchange Commission. September 2026 . Retrieved September 29, 2026 . 
 ↑ "NVIDIA to Acquire Hugging Face" . Nvidia. September 3, 2026 . Retrieved September 29, 2026 . 
 ↑ "Hugging Face goes from a 'scrappy' startup named after an emoji to $13 billion Nvidia acquisition" . Fortune . September 3, 2026 . Retrieved September 29, 2026 . 
 ↑ Wiggers, Kyle (July 16, 2024). "Hugging Face's SmolLM models bring powerful AI to your phone, no cloud required" . VentureBeat . Retrieved August 10, 2026 . 
 ↑ "SmolLM - blazingly fast and remarkably powerful" . Hugging Face . July 16, 2024 . Retrieved August 10, 2026 . 
 ↑ "SmolLM2" . Hugging Face . Retrieved August 10, 2026 . 
 ↑ "SmolLM3: smol, multilingual, long-context reasoner" . Hugging Face . July 8, 2025 . Retrieved August 10, 2026 . 
 ↑ "SmolVLM - small yet mighty Vision Language Model" . Hugging Face . November 26, 2024 . Retrieved August 10, 2026 . 
 ↑ "llama.cpp" . Hugging Face . Retrieved September 5, 2026 . 
 ↑ "GGUF usage with LM Studio" . Hugging Face . Retrieved September 5, 2026 . 
 ↑ "ml-explore/mlx-lm" . GitHub . Apple . Retrieved September 5, 2026 . 
 ↑ "Using MLX at Hugging Face" . Hugging Face . Retrieved September 5, 2026 . 
 ↑ "NemotronH" . Hugging Face . Retrieved September 5, 2026 . 
 ↑ "Export a model to ONNX with optimum.exporters.onnx" . Hugging Face . Retrieved September 5, 2026 . 
 ↑ "Use Ollama with any GGUF Model on Hugging Face Hub" . Hugging Face . Retrieved September 5, 2026 . 
 ↑ "SGLang" . Hugging Face . Retrieved September 5, 2026 . 
 ↑ "vLLM" . Hugging Face . Retrieved September 5, 2026 . 
 
 
 
 External links 
 [ edit ] 
 Media related to Hugging Face at Wikimedia Commons 
 Official website 
 
 v 
 t 
 e 
 
 Artificial intelligence (AI) 
 
 History timeline 
 
 Glossary 
 Lists Algorithms 
 Companies 
 Institutions 
 Projects 
 Software Open-source 
 Proprietary 
 
 
 
 
 Concepts Automated reasoning 
 Automated planning 
 Constraint satisfaction 
 Knowledge representation 
 Parameter Hyperparameter 
 
 Loss functions 
 Regression Bias–variance tradeoff 
 Double descent 
 Overfitting 
 
 Clustering 
 Gradient descent SGD 
 Quasi-Newton method 
 Conjugate gradient method 
 
 Backpropagation 
 Attention 
 Convolution 
 Normalization Batchnorm 
 
 Activation Softmax 
 Sigmoid 
 Rectifier 
 
 Gating 
 Weight initialization 
 Regularization 
 Datasets Augmentation 
 
 Prompt engineering 
 Reinforcement learning Q-learning 
 SARSA 
 Imitation 
 Policy gradient 
 
 Diffusion 
 Latent diffusion model 
 Autoregression 
 Adversary 
 RAG 
 Uncanny valley 
 LLM post-training 
 RLHF 
 Self-supervised learning 
 Reflection 
 Recursive self-improvement 
 Hallucination 
 Word embedding 
 Vibe coding 
 Blended AI 
 Open-source AI 
 Sovereign AI 
 Symbolic AI 
 Neuro-symbolic AI 
 Situated approach 
 Actor-critic algorithm 
 
 
 Applications Automated theorem proving 
 General game playing 
 Machine learning In-context learning 
 
 Artificial neural network Deep learning 
 
 Language model Large 
 NMT 
 Reasoning 
 
 Model Context Protocol 
 Intelligent agent AI agent 
 
 Artificial human companion 
 Humanity's Last Exam 
 Lethal autonomous weapons (LAWs) 
 Generative AI 
 Weak AI 
 Hypothetical Artificial general intelligence (AGI) 
 Artificial superintelligence (ASI) 
 
 Agent2Agent protocol 
 Physical AI 
 
 
 Implementations 
 Audio–visual AlexNet 
 WaveNet 
 Human image synthesis 
 HWR 
 OCR 
 Computer vision 
 Speech synthesis 15.ai 
 ElevenLabs 
 
 Speech recognition Whisper 
 
 Facial recognition 
 AlphaFold 
 Text-to-image models Aurora 
 DALL-E 
 Firefly 
 Flux 
 GPT Image 
 Ideogram 
 Imagen 
 Midjourney 
 Recraft 
 Stable Diffusion 
 
 Text-to-video models Dream Machine 
 Runway Gen 
 Hailuo AI 
 Kling 
 Sora 
 Seedance 
 Veo 
 
 Music generation Riffusion 
 Suno 
 Udio 
 
 World models Genie 
 Oasis 
 
 
 
 Text List of large language models 
 Project Debater 
 IBM Watson IBM Watsonx 
 
 
 
 Decisional AlphaGo 
 AlphaZero 
 OpenAI Five 
 Self-driving car 
 MuZero 
 Action selection AutoGPT 
 
 Robot control 
 
 
 Reasoning systems Deductive classifiers 
 Expert systems 
 Inference engines 
 Knowledge-based systems 
 Logic programs 
 Procedural reasoning systems 
 Semantic reasoners 
 Rule-based systems 
 
 
 Cognitive architectures ACT-R 
 Soar 
 CLARION 
 LIDA 
 OpenCog 
 
 
 Knowledge bases ConceptNet 
 Wikidata 
 DBpedia 
 YAGO 
 
 
 
 
 People Alan Turing 
 Warren Sturgis McCulloch 
 Walter Pitts 
 John von Neumann 
 Christopher D. Manning 
 Claude Shannon 
 Shun'ichi Amari 
 Kunihiko Fukushima 
 Takeo Kanade 
 Marvin Minsky 
 John McCarthy 
 Nathaniel Rochester 
 Allen Newell 
 Cliff Shaw 
 Herbert A. Simon 
 Oliver Selfridge 
 Frank Rosenblatt 
 Bernard Widrow 
 Joseph Weizenbaum 
 Seymour Papert 
 Seppo Linnainmaa 
 Paul Werbos 
 Geoffrey Hinton 
 John Hopfield 
 Jürgen Schmidhuber 
 Yann LeCun 
 Yoshua Bengio 
 Lotfi A. Zadeh 
 Stephen Grossberg 
 Alex Graves 
 James Goodnight 
 Andrew Ng 
 Fei-Fei Li 
 Alex Krizhevsky 
 Ilya Sutskever 
 Oriol Vinyals 
 Quoc V. Le 
 Ian Goodfellow 
 Demis Hassabis 
 David Silver 
 Andrej Karpathy 
 Ashish Vaswani 
 Noam Shazeer 
 Aidan Gomez 
 John Schulman 
 Mustafa Suleyman 
 Jan Leike 
 Daniel Kokotajlo 
 François Chollet 
 
 
 Neural network 
 architectures Neural Turing machine 
 Differentiable neural computer 
 Transformer Vision transformer (ViT) 
 
 Recurrent neural network (RNN) 
 Long short-term memory (LSTM) 
 Gated recurrent unit (GRU) 
 Echo state network 
 Multilayer perceptron (MLP) 
 Convolutional neural network (CNN) 
 Residual neural network (RNN) 
 Highway network 
 Mamba 
 Autoencoder 
 Variational autoencoder (VAE) 
 Generative adversarial network (GAN) 
 Graph neural network (GNN) 
 
 
 Political AI Cold War 
 AI in government 
 AI safety ( Alignment ) 
 AI takeover 
 Elections 
 Ethics of AI 
 EU AI Act 
 Nationalism 
 Precautionary principle 
 Regulation of AI US 
 
 Virtual politician 
 Propaganda 
 Opposition to AI data centers 
 
 
 Social 
 and economic AI boom 
 AI bubble 
 AI data center 
 AI effect 
 AI infrastructure 
 AI literacy 
 AI slop 
 AI winter 
 Anthropomorphism 
 Arms race 
 Competition 
 Environmental impact 
 Explainable AI 
 Generative engine optimization 
 In architecture 
 In education 
 In fiction 
 In healthcare Chatbot psychosis 
 
 In marketing 
 In video games 
 In visual art 
 Military applications AI warfare 
 
 Workplace impact 
 
 
 Category 
 
 
 
 
 v 
 t 
 e 
 
 Artificial intelligence companies 
 
 Americas 
 Canada BlueDot 
 Cohere 
 Element AI 
 Maluuba 
 Waabi 
 
 
 United States 1X Technologies 
 Anduril Industries 
 Anysphere 
 Anthropic 
 Broadcom 
 Caper AI 
 Cerebras 
 Cerence 
 Character.ai 
 Cognition AI 
 Colloquis 
 Contextual AI 
 Conversable 
 CoreWeave 
 Counsel AI 
 Covariant 
 Databricks 
 Decagon 
 EleutherAI 
 ElevenLabs 
 FarmWise 
 Figure AI 
 Fireworks AI 
 Forethought Technologies 
 Glean Technologies 
 Google AI 
 Groq 
 Hebbia 
 HeyGen 
 Hugging Face 
 Inflection AI 
 K Health 
 Labs Companies 
 LangChain 
 Mercor 
 Meta Superintelligence Labs 
 Microsoft AI 
 Midjourney, Inc. 
 Nuro 
 NVIDIA 
 OpenAI 
 OpenEvidence 
 OpenRouter 
 Oracle 
 Perplexity AI 
 Physical Intelligence Inc. 
 Poolside AI 
 Preamble 
 Project Prometheus 
 RAIC Labs 
 Reflection AI 
 Runway 
 Safe Superintelligence Inc. 
 SambaNova Systems 
 Scale AI 
 Snowflake 
 Sourcegraph 
 SpaceXAI 
 Spectre AI 
 Thinking Machines Lab 
 Undetectable.ai 
 Waymo 
 Writer 
 Writesonic 
 xAI 
 Zoox 
 
 
 
 
 Asia 
 China 01.AI 
 4Paradigm 
 Baichuan 
 DeepSeek 
 Horizon Robotics 
 MiniMax 
 ModelBest 
 Moonshot AI 
 SenseTime 
 StepFun 
 Xiao-i 
 Z.ai 
 Zhipu AI 
 
 
 Hong Kong Artisse AI 
 
 
 India Haptik 
 NeuralGarage 
 Sarvam AI 
 
 
 Israel AI21 Labs 
 Aidoc 
 Decart 
 Hailo Technologies 
 
 
 Japan Sakana AI 
 
 
 Saudi Arabia Humain 
 
 
 South Korea Upstage 
 
 
 UAE G42 
 
 
 
 
 Europe 
 France Dataiku 
 H Company 
 LightOn 
 Linagora 
 Mistral AI 
 Owkin 
 
 
 Germany Aleph Alpha 
 DeepL 
 Helsing 
 
 
 Italy Translated 
 
 
 Lithuania Neurotechnology 
 
 
 Netherlands Axelera AI 
 Cradle 
 
 
 Portugal Unbabel 
 
 
 Sweden Furhat Robotics 
 Lovable 
 
 
 Switzerland Art Recognition 
 
 
 Ukraine Respeecher 
 
 
 UK ARM Holdings 
 DeepMind 
 ElevenLabs 
 Gradient Labs 
 Isomorphic Labs 
 Mind Foundry 
 Peak 
 Quantexa 
 Recraft 
 Stability AI 
 Synthesia 
 Wayve 
 
 
 
 
 
 
 v 
 t 
 e 
 
 Generative AI 
 
 Concepts Autoencoder 
 Deep learning 
 Fine-tuning 
 Foundation model 
 Generative adversarial network 
 Generative pre-trained transformer 
 Large language model 
 Model Context Protocol 
 Neural network 
 Prompt engineering 
 Reinforcement learning from human feedback 
 Retrieval-augmented generation 
 Self-supervised learning 
 Stochastic parrot 
 Synthetic data 
 Top-p sampling 
 Transformer 
 Variational autoencoder 
 Vibe coding 
 Vision transformer 
 Word embedding 
 
 
 Models 
 Text Amazon Nova 
 Character.ai 
 Claude 
 Command 
 DeepSeek 
 Doubao 
 Ernie 
 EXAONE 
 Gemini 
 Gemma 
 GLM 
 GPT ChatGPT 
 
 Grok 
 IBM Granite 
 Kimi 
 MAI 
 Microsoft Copilot 
 Mistral 
 MiniMax 
 Muse Spark 
 Nemotron 
 Perplexity 
 Solar 
 Poe 
 HKChat 
 Qwen 
 Tencent Hy 
 Xiaomi MiMo 
 You.com 
 
 
 Image Adobe Firefly 
 Flux 
 GPT Image 
 Ideogram 
 Midjourney 
 Nano Banana 
 Recraft 
 Seedream 
 Stable Diffusion 
 
 
 Video Dream Machine 
 Genie world model 
 
 MiniMax H3 
 Kling AI 
 LTX 
 Runway Gen 
 Seedance 
 Sora 
 Veo 
 
 
 Speech 15.ai 
 Eleven 
 Gemini Speech 
 MiniMax Speech 
 
 
 Music Eleven Music 
 Endel 
 MiniMax Music 
 Riffusion 
 Suno 
 Udio 
 
 
 
 
 Products 
 Coding tools Claude Code 
 Codex 
 Cursor 
 Devin AI 
 GitHub Copilot 
 Google Antigravity 
 Replit 
 
 
 Agents AutoGPT 
 ChatGPT agent 
 Claude Cowork 
 Gemini Spark 
 Manus 
 MiniMax Agent 
 OpenClaw 
 
 
 
 
 Applications Deepfake audio 
 
 Slop slopaganda 
 
 
 
 Companies Aleph Alpha 
 Anthropic 
 Anysphere 
 Baichuan 
 Canva 
 Cognition AI 
 Cohere 
 Contextual AI 
 DeepSeek 
 DeepL 
 EleutherAI 
 ElevenLabs 
 Google AI 
 DeepMind 
 
 HeyGen 
 Hugging Face 
 Inflection AI 
 Invisible Technologies 
 Kuaishou 
 Lightricks 
 Lovable 
 Luma Labs 
 Meta AI 
 Meta Superintelligence Labs 
 Microsoft AI 
 MiniMax 
 Mistral AI 
 Moonshot AI 
 OpenAI 
 Perplexity AI 
 Runway 
 Safe Superintelligence 
 Sakana AI 
 Salesforce 
 Scale AI 
 SoundHound AI 
 SpaceXAI 
 Stability AI 
 StepFun 
 Synthesia 
 Thinking Machines Lab 
 Upstage 
 Xiaomi 
 Z.ai 
 
 
 Controversies Generative AI pornography Deepfake pornography on Grok 
 of Taylor Swift 
 
 
 Pause Giant AI Experiments 
 Removal of Sam Altman from OpenAI 
 Statement on AI Risk 
 Tay (chatbot) 
 Théâtre D'opéra Spatial 
 Voiceverse NFT plagiarism 
 
 
 Category 
 Commons 
 
 
 
 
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
 
 
 
 
 v 
 t 
 e 
 
 Machine learning software 
 
 Machine learning Accord.NET 
 Apache Mahout 
 Apache SystemDS 
 CatBoost 
 Dlib 
 ELKI 
 fastText 
 Gensim 
 H2O 
 Infer.NET 
 Jubatus 
 KNIME 
 LIBSVM 
 LightGBM 
 Massive Online Analysis 
 MATLAB 
 ML.NET 
 mlpack 
 MLX (Apple) 
 Orange 
 PyMC 
 RapidMiner 
 Scikit-learn 
 Scikit-multiflow 
 Shogun 
 Spark MLlib 
 Vowpal Wabbit 
 Weka 
 Wolfram Mathematica 
 XGBoost 
 
 
 Deep learning Apache SINGA 
 BigDL 
 Caffe 
 Chainer 
 Deeplearning4j 
 Deep Learning Studio 
 DeepSpeed 
 fastai 
 Flux 
 Horovod 
 Hugging Face Transformers 
 JAX 
 Keras 
 Microsoft Cognitive Toolkit 
 MindSpore 
 MXNet 
 Neural Designer 
 OpenNN 
 OpenVINO 
 PlaidML 
 PyTorch 
 PyTorch Lightning 
 TensorFlow 
 TensorRT 
 Theano 
 Torch 
 
 
 See also Comparison of deep learning software 
 Comparison of machine learning software 
 List of datasets for machine-learning research 
 List of machine learning algorithms 
 List of deep learning algorithms 
 Machine learning 
 Deep learning 
 
 
 
 
 v 
 t 
 e 
 
 Emoji 
 
 Unicode Single emojis in Unicode 
 Blocks Dingbats 
 Emoticons 
 Miscellaneous Symbols 
 Miscellaneous Symbols and Pictographs 
 Supplemental Symbols and Pictographs 
 Transport and Map Symbols 
 
 Regional indicator symbol 
 Implementation 
 Unicode Consortium 
 
 
 People Harvey Ball 
 Jeremy Burge 
 Jennifer 8. Lee 
 Mark Davis 
 Jennifer Daniel 
 Gretchen McCulloch 
 Lauren Gawne 
 Neil Cohn 
 Michael Everson 
 Shigetaka Kurita 
 Josh Gare 
 
 
 Typefaces Apple Color 
 Blob 
 Noto 
 Segoe UI 
 
 
 Notable Dinosaurs (🦖🦕) 
 Dumpling (🥟) 
 Eggplant (🍆) 
 Face with Tears of Joy (😂) 
 Red triangle (🔻) Europe 
 Palestine 
 Trump 2020 
 
 Lobster (🦞) 
 Man in Business Suit Levitating (🕴) 
 Nail polish (💅) 
 Peach (🍑) 
 Person with Headscarf (🧕) 
 Pineapple (🍍) 
 Poop (💩) 
 Pistol (🔫) 
 Skull (💀) 
 Sparkles (✨) 
 Hearts in Unicode (❤️) 
 
 
 Cultural influence Emogenius 
 Emoji domain 
 The Emoji Movie 
 Emojipedia 
 Emojination 
 Emojli 
 EmojiGrid 
 Gaysper 
 Heart Eyes 
 Hugging Face 
 Smile ( Doctor Who ) 
 World Emoji Day 
 
 
 List of emojis 
 
 
 
 
 Retrieved from " https://en.wikipedia.org/w/index.php?title=Hugging_Face&oldid=1377832181 " 
 
 Categories : Machine learning 
 Open-source artificial intelligence 
 Privately held companies based in New York City 
 American companies established in 2016 
 2016 establishments in New York City 
 Artificial intelligence industry in the United States 
 
 Hidden categories: Articles with short description 
 Short description is different from Wikidata 
 Use American English from September 2026 
 All Wikipedia articles written in American English 
 Use mdy dates from July 2026 
 Pages with non-numeric formatnum arguments 
 All articles with unsourced statements 
 Articles with unsourced statements from July 2026 
 Commons category link from Wikidata