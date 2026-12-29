---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/kevinzhow/mili-tts
published: "2026-12-28T07:32:55Z"
signal: stars 219
---

# kevinzhow/mili-tts

> Nguồn: https://github.com/kevinzhow/mili-tts · 📅 2026-12-28T07:32:55Z

⭐ 219 (repo tạo 2026-12-28) · Python — A tiny Chinese neural speech synthesizer: text to 24 kHz audio in pure Rust & GGUF

Branches Tags 

Open more actions menu 

Latest commit 

History 
1 Commit 
1 Commit 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| assets | assets | assets | | |
| scripts | scripts | scripts | | |
| src/ mili_tts | src/ mili_tts | src/ mili_tts | | |
| tests | tests | tests | | |
| web | web | web | | |
| zh_frontend | zh_frontend | zh_frontend | | |
| .gitignore | .gitignore | .gitignore | | |
| LICENSE | LICENSE | LICENSE | | |
| NOTICE | NOTICE | NOTICE | | |
| README.md | README.md | README.md | | |
| pyproject.toml | pyproject.toml | pyproject.toml | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

A small Mandarin Chinese speech synthesizer: text in, 24 kHz speech out, on the device or in the browser. 
Demo · Weights · Benchmarks · Install · Quick start · Training 

The weights are at kevinzhow/mili-tts on Hugging Face: three voices, each a model file of its own of 5.1 MB ( Q8_0 ), suqing and linxi (female) and luchuan (male), and mili-yomi-zh , the model that picks the readings of polyphones and the pauses ( 2.0 MB in Q4_1 ). The 165-speaker base checkpoint for training your own voice is there too. Code, models and voices are Apache-2.0, for commercial use as well. 
中文简介： mili-tts 是一个面向端侧的轻量级中文语音合成系统。它包括零外部依赖的纯 Rust 中文前端 zh_frontend 、可选的 2.0 MB 多音字与停顿模型 mili-yomi-zh ，以及三个声音：苏晴、林溪（女声）和陆川（男声），每个声音是一个 5.1 MB （ Q8_0 ）的模型文件。在浏览器里单线程合成约为实时的 30 倍（Ryzen 7 8845HS，支持 relaxed SIMD 的浏览器）。代码、模型和声音都以 Apache-2.0 许可开放，可以商用。 
Benchmarks 

The CPP test set asks for the reading of one polyphone in each of 10,254 sentences. For the voices, a speech recognizer listened to the 2,420 Mandarin sentences of Seed-TTS-eval as synthesized, and its transcript was compared with the text. The speed is that of reading and speech together, on one thread of a Ryzen 7 8845HS. 

| Q8_0 files | |
|---|---|
| Size of one voice | 4.82 MiB |
| Character error rate, everyday sentences ( test-zh ), suqing / luchuan / linxi | 1.53% / 1.70% / 1.49% |
| Character error rate, repeats and tongue twisters ( hardcase ), suqing / luchuan / linxi | 6.22% / 6.55% / 6.58% |
| Times faster than real time, browser with relaxed SIMD | 31.5× |
| Times faster than real time, browser with SIMD | 29.6× |
| Times faster than real time, native x86-64 | 26.5× | 
In the browser one voice, mili-yomi-zh and the frontend together take 72 MiB of WebAssembly memory. The full measurements are further down . 
Architecture 

mili-tts splits synthesis into three modular stages with zero train-inference skew. 
Pure-Rust Mandarin frontend ( zh_frontend ). Runs Unicode NFKC, OpenCC Traditional-to-Simplified conversion, priority-ordered text normalization (dates, times, currency, percentages, units, phone numbers, and English tech acronyms), jieba-rs segmentation and POS tagging, delta-compressed phrase-pinyin lookup, ordered tone sandhi ( 一 , 不 , AA neutral tone, and word-aware 3-3 sandhi), and curated lexical erhua. Both Python training ( zh-frontend --batch-jsonl ) and Rust runtime inference call the same crate. 
Optional neural polyphone and prosody frontend ( mili-yomi-zh v2). A 2.69M -parameter 6-layer Transformer ( d=192 , ff=512 , heads=4 ) trained on Apache-2.0 CPP, AISHELL-3 spoken polyphones, and zero-leakage Wikipedia distillation data. It disambiguates multi-reading Hanzi with a 0.80 confidence guard ( conf-guard(0.80) ) and predicts #1 and #2 prosodic breaks inside unmodified Rust chibi-core ( layout = 1 ). Enable it in zh_frontend with --features neural-yomi ( MiliYomiZh and to_zh_l1_with_spans_and_neural ). Training, distillation, and GGUF export code live in mili_tts.mili_tts_zh.yomi . 
Acoustic model and source-filter vocoder ( mili_tts.mili_tts_zh ). A 4.5M -parameter network made of a 4-layer Transformer text encoder, a duration predictor (256 samples per frame at 24 kHz), a 2-layer prosody Transformer (pitch, voicing, and energy), a 5-layer acoustic Transformer, and a source-filter harmonic-plus-noise vocoder ( synth_fft = 512 , noise_fft = 256 , harmonic_limit = 0.47 ). Exported GGUF files use layout-2 wire-format keys so they load unmodified in simulacra-inc/chibi-runtime . 
Bundled voices and Hugging Face repository layout 

The kevinzhow/mili-tts repository follows the layout of simulacra-inc/chibi-tts : 
kevinzhow/mili-tts/
├── mili-tts-zh/
│ ├── mili-tts-zh-suqing-q8_0.gguf # 4.82 MiB, female voice
│ ├── mili-tts-zh-luchuan-q8_0.gguf # 4.82 MiB, male voice
│ ├── mili-tts-zh-linxi-q8_0.gguf # 4.82 MiB, female voice
│ └── ... # the same voices in Q4_1 (2.96 MiB) and F16 (8.81 MiB)
├── mili-yomi-zh/
│ ├── mili-yomi-zh-q8_0.gguf # 2.86 MiB, v2 neural polyphone + prosody frontend
│ └── mili-yomi-zh-q4_1.gguf # 1.88 MiB, v2 neural polyphone + prosody frontend
└── base/
├── last.pt # 165-speaker Apache-2.0 AISHELL-3 training state
├── model/ # config.json + model.safetensors
└── replay/ # manifest.jsonl + wav24/ (1,155 clips for add-voice) 
Native desktop, server, and mobile ( x86_64 and ARM64 ). Use Q8_0 ( 4.82 MiB acoustic, 2.86 MiB yomi) for the best speed on one CPU core. 
Browser, WebAssembly. The demo uses Q8_0 for the voices ( 4.82 MiB each, loaded when chosen) and Q4_1 for yomi ( 1.88 MiB ). A voice in Q4_1 is 2.96 MiB , but that moves the timing: over 30 held-out sentences of the earlier two-voice model the sound lengths differed from F16 by 45.9 ms on average, against 5.3 ms for Q8_0 , and it sounded less natural. 
Mandarin zh-l1-1 symbol inventory 

zh_frontend/src/symbols.rs and src/mili_tts/mili_tts_zh/text.py share an exact 72-symbol table with pitch_values = 6 . 

| Group | Count | IDs | Symbols |
|---|---|---|---|
| Specials | 5 | 0..4 | , , , , |
| Punctuation and breaks | 8 | 5..12 | #1 , #2 , , , . , ? , ! , — , … |
| Initials | 21 | 13..33 | b , p , m , f , d , t , n , l , g , k , h , j , q , x , zh , ch , sh , r , z , c , s |
| Finals | 38 | 34..71 | a , o , e , i , u , ü , ai , ei , ao , ou , ia , ie , iao , iu , ua , uo , uai , ui , üe , an , en , ang , eng , ong , ian , in , iang , ing , iong , uan , un , uang , ueng , üan , ün , er , ir , iz | 
The tone channel ( pitch_values = 6 ) assigns 0 to specials, punctuation, prosodic breaks, and initials. It assigns 1 through 4 to lexical or post-sandhi finals, and 5 to neutral-tone finals and erhua er . 
Measurements in detail 

Pure-Rust frontend ( zh_frontend ) and mili-yomi-zh v2 

Measured in release mode with zero C, C++, Python, or ONNX runtime dependencies. zh_frontend applies conf-guard(0.80) so high-confidence neural disambiguation overrides the rule lexicon while low-confidence predictions fall back safely to phrase-lexicon rules. 

| Frontend configuration | Params | Size | CPP test.sent ( 10,254 ) | AISHELL-3/test | Py-vs-Rust parity |
|---|---|---|---|---|---|
| Single-char pinyin.txt baseline | 0 | n/a | 80.18% | n/a | n/a |
| Pure-Rust zh_frontend (rules only) | 0 | 3.57 MiB CLI ( 2.31 MiB assets) | 93.74% ( 9,612 / 10,254 ) | n/a | n/a |
| mili-yomi-zh v2 ( 6L d=192 ff=512 , Q8_0 ) | 2.69M | 2.86 MiB | 98.55% | 93.00% | 100% |
| mili-yomi-zh v2 ( 6L d=192 ff=512 , Q4_1 ) | 2.69M | 1.88 MiB | 98.53% | 93.00% | 100% | 
Official Seed-TTS-eval Mandarin CER benchmark 

Evaluated end-to-end with Rust chibi-runtime , zh_frontend ( conf-guard(0.80) ), and mili-yomi-zh v2 with zero Python inference and zero train-validation overlap. Audio is transcribed and scored with FunASR paraformer-zh using the lang="zh" rules from BytedanceSpeech/seed-tts-eval . 

| Voice ( Q8_0 ) | Size | test-zh (2,020) Micro CER | test-zh Pinyin PER (tone / toneless) | hardcase (400) Micro CER | Times faster than real time, 1 core (synth / with frontend) | Hygiene (NaN / clip / fail) |
|---|---|---|---|---|---|---|
| suqing (female) | 4.82 MiB | 1.533% | 0.738% / 0.381% | 6.222% | 29.0× / 28.1× | 0 / 0 / 0 |
| luchuan (male) | 4.82 MiB | 1.704% | 0.873% / 0.457% | 6.554% | 30.5× / 29.5× | 0 / 0 / 0 |
| linxi (female) | 4.82 MiB | 1.493% | 0.722% / 0.381% | 6.578% | 28.8× / 27.9× | 0 / 0 / 0 | 
1-core CPU footprint. 20 sentences, median of 5 passes, RAYON_NUM_THREADS=1 : 78 MiB peak RSS with suqing and mili-yomi-zh loaded. 
Audio hygiene. Across 7,522 synthesized utterances, no errors, no NaN, no clipping ( > 0.999 ) and no <unk> tokens were observed. 
Tone-contour QC gate and voice enrollment 

src/mili_tts/mili_tts_zh/tone_gate.py checks Mandarin tone contours independently from ASR using torchfcpe F0 in speaker-normalized semitones over each aligned syllable final. 
mili-tts-zh add-voice ( src/mili_tts/mili_tts_zh/add_voice.py ) enrolls new Mandarin voices under a strict commercial license allowlist ( Apache-2.0 , MIT , CC-BY-4.0 , CC0-1.0 , and CC0 ): 
Track A ( --ref-audio ). Builds a 700-sentence tone-bigram-balanced prompt set from a 10 to 30 second reference clip, synthesizes training audio with Apache-2.0 Qwen/Qwen3-TTS-12Hz-1.7B-Base , filters clips with audio hygiene, FunASR , MFA, and tone_gate.py , selects F0-nearest speaker anchors in semitones, fine-tunes, and exports a standalone or multi-voice GGUF. 
Track B ( --studio-manifest ). Ingests commercial studio WAV recordings directly with soxr 24 kHz mono resampling, peak normalization, torchfcpe F0 and tone_gate.py filtering, anchor initialization, and GGUF export. 
Install 

Requirements: 
Rust toolchain (stable, edition 2021) for zh_frontend 
Python 3.11 or later with PyTorch 2.4 or later for training, alignment, and GGUF export 
Build the pure-Rust frontend: 
git clone https://github.com/kevinzhow/mili-tts.git cd mili-tts cd zh_frontend && cargo build --release && cd .. 
To build zh_frontend with neural mili-yomi-zh support ( MiliYomiZh and to_zh_l1_with_spans_and_neural ): 
cd zh_frontend && cargo build --release --features neural-yomi && cd .. 
Install the Python package: 
pip install -e . 
Quick start 

Run the Rust Mandarin frontend from the command line: 
printf ' {"text":"今天是2026年12月28日，一行人去中国银行。"}\n ' \ | ./zh_frontend/target/release/zh-frontend --batch-jsonl 
Synthesize Mandarin speech from a Python checkpoint directory ( model.safetensors and config.json ): 
mili-tts-zh speak \
--model runs/m2_duo/model \
--voice suqing \
--text " 你好，欢迎使用中文语音合成。 " \
--output hello.wav 
Or run synthesis from Python: 
from mili_tts . mili_tts_zh import ZhFrontendClient , load , speak model = load ( "runs/m2_duo/model" ) frontend = ZhFrontendClient () wave , utterances = speak ( model , frontend , "你好，欢迎使用中文语音合成。" , "suqing" ) 
Training and GGUF export 

The mili-tts (alias mili-tts-zh ) CLI provides prepare-features , prepare-dataset , train , checkpoint , export-gguf , add-voice , and speak . 
The training loop includes channels_last discriminators with precomputed MRD STFT magnitudes, in-place leaky_relu , Triton-fused FP32 feature-matching L1 loss, single-backward gan_scale , deferred metric synchronization, per-voice F0-nearest anchor initialization ( --anchor-voices ), milestone checkpoint export ( --save-milestones ), and multi-voice GGUF slicing ( --voices ). 
# 1. Extract 24 kHz acoustic features (mel, wave, torchfcpe F0) mili-tts-zh prepare-features --manifest data/manifest.jsonl --output data/features # 2. Align with Montreal Forced Aligner (mandarin_mfa v3.0) and build zh-l1-1 annotations mili-tts-zh prepare-dataset \
--manifest data/manifest.jsonl \
--features data/features \
--alignments data/alignments \
--output data/annotations # 3. Train a multi-speaker base or branch with per-voice F0-nearest anchors mili-tts-zh train \
--train data/annotations/train.jsonl \
--validation data/annotations/validation.jsonl \
--output runs/m2_duo \
--init-from base/last.pt \
--config data/config_duo.json \
--anchor-voices " my_voice=<speaker_a>,<speaker_b> " \
--identity data/identity.json \
--amp bf16 \
--vocoder-crop-frames 64 \
--gan-scale-every 4 \
--crops 1 \
--d-every 1 \
--lr-schedule cosine \
--save-milestones # 4. Write model.safetensors and config.json from last.pt mili-tts-zh checkpoint runs/m2_duo/last.pt runs/m2_duo/model # 5. Export bundled Duo GGUF or single-voice GGUF (q8 for native, q4 for wasm32) mili-tts-zh export-gguf runs/m2_duo/model mili-tts-zh-duo-q8_0.gguf \
--weights q8 --voices suqing,luchuan
mili-tts-zh export-gguf runs/m2_duo/model mili-tts-zh-suqing-q4_1.gguf \
--weights q4 --voice suqing # 6. Enroll a new voice (Track A reference audio or Track B studio manifest) with torchfcpe tone-gate QC mili-tts-zh add-voice --ref-audio ref_15s.wav --voice my_voice_zh --out-dir runs/my_voice --license Apache-2.0 --dry-run
mili-tts-zh add-voice --studio-manifest studio.jsonl --voice my_voice_zh --out-dir runs/my_voice --base-checkpoint base/model --license CC-BY-4.0 --dry-run 
Training and exporting mili-yomi-zh 

The mili_tts.mili_tts_zh.yomi package contains the teacher training, soft-target distillation, student training, and layout-1 GGUF export scripts: 
# 1. Fine-tune the Mainland Putonghua BERT teacher python -m mili_tts.mili_tts_zh.yomi.train_teacher \
--data-dir data/yomi_prepared \
--out-dir runs/yomi_teacher \
--cpp-test-sent data/cpp/test.sent \
--cpp-test-lb data/cpp/test.lb # 2. Distill soft candidate probabilities over an unlabeled zero-leakage pool python -m mili_tts.mili_tts_zh.yomi.distill \
--teacher-ckpt runs/yomi_teacher/best.pt \
--vocab data/yomi_prepared/vocab.json \
--pool-jsonl data/yomi_prepared/distill_pool_unlabeled.jsonl \
--out-jsonl data/yomi_prepared/distill_g2pw_cpp.jsonl \
--summary-json data/yomi_prepared/distill_summary.json # 3. Train the 6L d=192 ff=512 student and export Q8_0 + Q4_1 GGUFs python -m mili_tts.mili_tts_zh.yomi.train_student \
--data-dir data/yomi_prepared \
--distill-jsonl data/yomi_prepared/distill_g2pw_cpp.jsonl \
--cpp-test-sent data/cpp/test.sent \
--cpp-test-lb data/cpp/test.lb \
--out-dir runs/yomi_6l # 4. Re-export a trained checkpoint to Q8_0 or Q4_1 GGUF python -m mili_tts.mili_tts_zh.yomi.export_gguf \
--vocab data/yomi_prepared/vocab.json \
--ckpt runs/yomi_6l/best.pt \
--out runs/yomi_6l/mili-yomi-zh-q8_0.gguf \
--quant q8 
Dataset preparation and profiling helpers live in scripts/ : 
scripts/prepare_m2_aishell3.py : Clean AISHELL-3 north-speaker splits, features, and annotations 
scripts/prepare_m2_c1.py : Single-speaker custom voice preparation with cross-split leakage filtering 
scripts/merge_m2_datasets.py : Hardlink-based multi-corpus merger with zero-leakage verification 
scripts/profile_step.py : Stage-by-stage training step micro-profiler 
Demo page 

The demo in web/ runs the frontend, mili-yomi-zh and the voice model as one WebAssembly module in a web worker. The text is not sent anywhere. To build it, install the wasm32-unknown-unknown target and wasm-bindgen 0.2.130, download the voices in Q8_0 and mili-yomi-zh in Q4_1 from Hugging Face and serve web/dist : 
node web/build.mjs mili-yomi-zh-q4_1.gguf mili-tts-zh-{suqing,luchuan,linxi}-q8_0.gguf
python -m http.server --directory web/dist 
The pictures in this README are drawn by node assets/source/draw.mjs . 
Testing 

Run the pure-Rust frontend test suite: 
cd zh_frontend
RUSTFLAGS= " -D warnings " cargo test --release --all-features 
Run the Python unit test suite: 
PYTHONPATH=src pytest tests/ 
Credits and attribution 

Upstream architecture and runtime compatibility. Acoustic network, source-filter vocoder, training skeleton, and layout-2 GGUF wire format are derived from simulacra-inc/chibi-tts (MIT / Apache-2.0) and remain wire-compatible with simulacra-inc/chibi-runtime (MIT / Apache-2.0). The code of chibi-tts began from tiny-voca (Apache-2.0) by Muhammed Nazeem (n4ze3m). 
Mandarin lexicons and segmenter. jieba-rs (MIT), mozillazg/phrase-pinyin-data and mozillazg/pinyin-data (MIT), BYVoid/OpenCC (Apache-2.0), and Montreal Forced Aligner mandarin_mfa v3.0 (MIT). 
Open training corpora and teachers. AISHELL-3 (OpenSLR SLR93, Apache-2.0), Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign and Qwen/Qwen3-TTS-12Hz-1.7B-Base (Apache-2.0, synthetic voice teacher for suqing and luchuan ), kakaobrain/g2pM CPP benchmark (Apache-2.0), google-bert/bert-base-chinese (Apache-2.0), and wikimedia/wikipedia 20231101.zh (CC-BY-SA-4.0). 
License 

This project is licensed under the Apache License 2.0. See LICENSE and NOTICE . 

About 
A tiny Chinese neural speech synthesizer: text to 24 kHz audio in pure Rust & GGUF 
kevinzhow.github.io/mili-tts/ 
Resources 
Readme 
Apache-2.0 license 
Activity 

Stars 
219 stars 
Watchers 
0 watching 
Forks 
9 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
