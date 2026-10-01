---
type: rss-capture
created: 2026-10-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/lostmsu/TurboGPT
published: "Tue, 29 Sep 2026 19:20:02 +0000"
---

# Show HN: TurboGPT: train 22KiB transformer in 13s

> Nguồn: https://github.com/lostmsu/TurboGPT · 📅 Tue, 29 Sep 2026 19:20:02 +0000

lostmsu / TurboGPT Public 
 
 Notifications You must be signed in to change notification settings 
 Fork 2 
 Star 45 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Branches Tags 
 
 
 
 
 
 
 
 Open more actions menu 
 
 
 
 Latest commit 
 
 
 History 
 9 Commits 
 9 Commits 
 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 
 cuda 
 
 
 
 cuda 
 
 
 
 
 
 
 
 tests 
 
 
 
 tests 
 
 
 
 
 
 
 
 .clang-format 
 
 
 
 .clang-format 
 
 
 
 
 
 
 
 .gitignore 
 
 
 
 .gitignore 
 
 
 
 
 
 
 
 LICENSE 
 
 
 
 LICENSE 
 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 
 build.ps1 
 
 
 
 build.ps1 
 
 
 
 
 
 
 
 checkpoint.cpp 
 
 
 
 checkpoint.cpp 
 
 
 
 
 
 
 
 checkpoint.h 
 
 
 
 checkpoint.h 
 
 
 
 
 
 
 
 config.h 
 
 
 
 config.h 
 
 
 
 
 
 
 
 dataset.cpp 
 
 
 
 dataset.cpp 
 
 
 
 
 
 
 
 dataset.h 
 
 
 
 dataset.h 
 
 
 
 
 
 
 
 default.nix 
 
 
 
 default.nix 
 
 
 
 
 
 
 
 experiment.h 
 
 
 
 experiment.h 
 
 
 
 
 
 
 
 loss_summary.cpp 
 
 
 
 loss_summary.cpp 
 
 
 
 
 
 
 
 loss_summary.h 
 
 
 
 loss_summary.h 
 
 
 
 
 
 
 
 model.cpp 
 
 
 
 model.cpp 
 
 
 
 
 
 
 
 model.h 
 
 
 
 model.h 
 
 
 
 
 
 
 
 optim.h 
 
 
 
 optim.h 
 
 
 
 
 
 
 
 report.cpp 
 
 
 
 report.cpp 
 
 
 
 
 
 
 
 report.h 
 
 
 
 report.h 
 
 
 
 
 
 
 
 revision.h 
 
 
 
 revision.h 
 
 
 
 
 
 
 
 runtime.h 
 
 
 
 runtime.h 
 
 
 
 
 
 
 
 sampling.cpp 
 
 
 
 sampling.cpp 
 
 
 
 
 
 
 
 sampling.h 
 
 
 
 sampling.h 
 
 
 
 
 
 
 
 tensorboard.cpp 
 
 
 
 tensorboard.cpp 
 
 
 
 
 
 
 
 tensorboard.h 
 
 
 
 tensorboard.h 
 
 
 
 
 
 
 
 train.cpp 
 
 
 
 train.cpp 
 
 
 
 
 
 
 
 trainer.cpp 
 
 
 
 trainer.cpp 
 
 
 
 
 
 
 
 trainer.h 
 
 
 
 trainer.h 
 
 
 
 
 
 
 
 training_log.cpp 
 
 
 
 training_log.cpp 
 
 
 
 
 
 
 
 training_log.h 
 
 
 
 training_log.h 
 
 
 
 
 
 
 
 utils.h 
 
 
 
 utils.h 
 
 
 
 
 
 
 
 
 
 
 Repository files navigation 
 
 
 
 
 
 
 
 turboGPT 
 
 Tiny byte-level GPT training in CUDA C++. MIT. 
 Build 
 
 Linux/NixOS: 
 nix-build -o build/nix-result 
 Windows, Visual Studio 2022 C++ tools, and CUDA 13.4: 
 .\build.ps1 - CudaArch 86 
 CudaArch is the GPU compute capability from NVIDIA's CUDA GPU list . 
 Run 
 
 .\build\ turbogpt.exe -- data hn1g.txt -- log - to runs / ctx4 
 The run stores its checkpoint at runs/ctx4/ctx4.pt , containing model, optimizer, scheduler, and trainer state.
Use --load CHECKPOINT.pt to resume it. 
 runs/ctx4/report.json is derived from the log directory. Logs are TensorBoard-compatible:
one report per batch, capped at 8Mi reports, and flushed with periodic or final checkpoints. 
 Result 
 
 hn1g after 1.5G training tokens: 2.5295 BPB . 
 Tests 
 
 python tests\verify.py 
 
 
 
 
 
 
 
 
 About 
 Train a tiny GPT in under a minute (CUDA only) 
 Resources 
 Readme 
 MIT license 
 Activity 
 
 Stars 
 45 stars 
 Watchers 
 0 watching 
 Forks 
 2 forks 
 
 
 Report repository 
 
 Releases 
 
 
 
 Packages 
 
 
 Contributors 
 
 
 Languages
