---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/physicsdolphin/nv-uefi-unlocker
---

# physicsdolphin/nv-uefi-unlocker

> Nguồn: https://github.com/physicsdolphin/nv-uefi-unlocker

UEFI pre-driver NVIDIA GPU unlocker ( SS+rebar+TPC etc.) for Windows Linux Hackintosh and all EFI-bootable system (Rust): SEC2 scrubber -> FWSEC/WPR2 -> signed Booter -> general-purpose arbitrary-PLM-attack falcgen-payload. Verified on most RTX 20 30 40 & GTX 16 Series. 
https://physicsdolphin.github.io/nv-uefi-unlocker/tools/tflops-ceiling.html 
nv-uefi-unlocker 之 老黄刀法回退器 · 常见问题 FAQ 
UPDATE:2026/12/29 UTC+8 开核大赛，今天起正式开赛！（16/20/40全系支持，赶快抽奖吧） 
UPDATE:2026/11/12 UTC+8 不是哥们，怎么给老黄职位也回退了？？！！ 
UPDATE:2026/11/24 UTC+8 原来给老黄写0x88888888就离职了，写0x00000000就复职了 
中文 | English 
你的 GeForce 正以半速跑 AI——这个工具在驱动加载前把它修复。 
“震惊！老黄刀法还能被回退？？？” 

GTX 16 + RTX 20 + RTX 30 + RTX 40 系列通用的 UEFI 预驱动 NVIDIA GPU 解锁工具 
解开 NVIDIA 显卡的 Tensor 计算性能限制。从 U 盘启动，解锁后自动进入 Windows 或 Linux 或任意操作系统，无需刷写 VBIOS；断电后恢复原状。 
先看 → 常见问题 （USB 文件放置 / 回锁与睡眠 / 雷电与 eGPU / Secure Boot / 安全约束——绝大多数操作问题已有答案；背景概念见 什么是 UEFI / DXE / 链式引导 ） 
观看项目宣传片 ↗ 官方视频：工具概览 ↗ · 完整实操走录 ↗ 
实测 FP16 / BF16 / TF32 张量吞吐最高约 2.6× · FP8 最高约 1.9× · 图像 / 视频生成 +14–75% · DirectML 推理算子最高 +94% · LLM 推理 prefill 最高 +19%（decode +5%）· 无 VBIOS 刷写，断电即复原 （逐卡数据见 兼容性矩阵 ；增益受功耗墙与精度路径制约——LLM 行为双卡 MoE 实测，非微基准外推） 

理论解锁上限天梯图（FP16 · 桌面卡）—— 打开可交互版 ：FP32/TF32/FP16/BF16/FP8 五个精度页签、含 GTX 9 – RTX 50 桌面/笔记本/专业卡/移动工作站/矿卡/数据中心全量、可切换显示出厂现值； ?k=fp8 直达指定精度。理论标尺与上方实测数字口径不同，见 理论提升分析 。 
兼容性速览 

| 系列 | 支持情况 |
|---|---|
| GTX 16 · Turing | 全系支持解锁（含 CMP 30HX）：四门 64 KB 金标 + 易失 fuse-shadow Row-0/1 re-sense + clean post-Gen3 FLR；ReBAR 与 20 系标准 tpc_unlock 可用；下游 cmp30hx-unlocker 实测路径，主线逐卡记录继续累积 |
| RTX 20 · Turing | 全系兼容，支持笔记本与台式 |
| RTX 30 · Ampere GA10x | 全系兼容，支持笔记本与台式 |
| RTX 40 · Ada | 全系兼容，支持笔记本与台式 |
| Pascal 及更早 / GA100 / RTX 50 | 不支持 | 
社区成功反馈与复现 
以下 硬件型号 / 形态分组 用于大家直观查找自己的卡名字有没有成功先例（因为你第一时间可能不知道里面的pci id或者芯片代号!!!） 来源自 视频评论区 ，部分选自 社区验证汇总 ；评论区部分是观众报告，因为他们可能受相关限制无法访问github，我们帮助收集了他们的结果分享。同一型号多条报告时取信息量最大的一条。现行支持与已知限制仍以全量 兼容性矩阵 为准。 
表中分别注明前后实测、只有解锁后截图和文字自述。基准算力增幅不等于实际应用增幅；同时超频或改变功耗条件的报告单独标注。 

| 硬件型号 / 形态 | 社区报告的结果与条件 | 来源 |
|---|---|---|
| RTX 2050 Laptop 4GB | EFI 全链通过且 Windows ssdiag 判 UNLOCKED（PLM 全开、SS 覆盖值在效）；初步 PyTorch 峰值 FP16 25.13 / BF16 25.33 TFLOPS，尚无严格锁定态 A/B | #142 |
| RTX 3050 Laptop 6GB（MUXless） | GA107 家族第二个 in-OS 机型：v2.1.10 全链 + Windows ssdiag UNLOCKED ；同机 A/B FP16 16.03 → 29.14（ +82% ）、BF16 +75%、TF32 +72%、FP32 双对照平； 驱动 init 存活但 S3/S5 清除 ——混合本按"每引导重跑"使用 | #188 |
| RTX 3050 Laptop 4GB（独显直连） | 25a2 首个完整闭环（75 W 墙）：全链绿 + 同引导 ssdiag UNLOCKED /canary intact/双 D0；同机 A/B TF32 1.76×（每 GHz 2.03×）、BF16 1.77×、FP16 1.44–1.51×，FP32 对照 1.00×；新偏差形态 console rebind NOT_FOUND 不影响解锁 | #236 |
| GTX 1650 / 1660 SUPER / CMP 30HX（TU117/TU116） | 16 系与 CMP 30HX 现走标准 TU11x 路径：四门 64 KB 金标 + 易失 fuse-shadow Row-0/1 re-sense + clean post-Gen3 FLR（四门保持 OPEN；ReBAR 与 20 系标准 tpc_unlock 可用）；Windows 接受已由下游 cmp30hx-unlocker 实测打通。本仓库主线的 1f82 placement 首证与 21c4 EFI/系统内记录见 #151 / #280 ，逐卡实机记录继续累积 | #151 · #280 |
| RTX 2060 12GB | 修复后通过；六轮单变量与 PROM 离线分析把 staging 钉在 4 GiB 边界（未给性能数值） | #89 |
| RTX 2060 Super 8GB | 全链通过（ #12 ）；同 die 1f06 第二台（Z390，617.42/GSP 615.78.05）进系统 12 min + ComfyUI 重载扩散（1024²/30 步）后 UNLOCKED 、0 TDR：55 s → 33 s/图 ≈ 1.67× （ #99 ） | #12 · #99 |
| RTX 2070 Laptop 8GB | v2.1.3 通过；首个 Turing 笔记本成功记录，跨芯片同签名推动 >4G 分配修复（未给性能数值） | #16 |
| RTX 2070 8GB（开发者自测） | 全链通过（FWSEC → BOOT_DIRECT booter → PLM 全开 → SS0/SS1 读回）；FP32 累加 GEMM 36 → 60–63 TFLOPS（+67~75%），当时需 GSP 模式前置（small-WPR 后不再强制） | 最终结果 |
| RTX 2070 Super Max-Q（笔记本） | 首个 1ed1 in-OS：同盘两轮 A/B——默认 HIGH staging 必 0x89， \tx-low-staging.txt 后全绿；PyTorch FP16 26.63 → 35.15 TFLOPS（ +32% ），FP32 对照持平；Linux 专有驱动下 UNLOCKED | #191 |
| RTX 2070 SUPER 8GB（台式） | 1e84 ：ssdiag UNLOCKED (override values live) + Forge Neo Qwen-Image 1024² 端到端跑通（215 W 169.4 s / 219 W 134.8 s，informal）；二次记录 PCIe x16 FP16 56.06 TFLOPS（早前 x8 尝试带宽受限）；无锁定态 A/B | D#174 · D#197 |
| RTX 2080 8GB | v2.1.8 修复后通过；报告者以 8 轮单变量和与成功机逐位 diff 定位 0x91（未给性能数值） | #62 |
| RTX 2080 Super 8GB | 0x91 修复后复测通过：46 → 68 TFLOPS（+47.8%）；该修复链的首个成功验证 | #14 |
| RTX 2080 Ti | 同卡精确 A/B：FP16（FP32 累加）持续 58.70 → 94.97 TFLOPS（+62%），每时钟 ×1.80，60 s 浸泡 30,287 次 GEMM、0 停顿、无 TDR/WHEA；FP32/INT8/带宽不变（300 W 墙、GSP 开启） | #125 |
| RTX 2080 Ti 22GB 官改（PEX88000 switch） | v2.1.12-rc3、GSP 模式、零 marker；switch 下游（Gen3 x8）EFI 全链绿且 STAGING-FALLBACK 未触发，同引导 ssdiag UNLOCKED （PLM 开、canary intact、双 D0）；跨引导 A/B FP16 56.11 → 86.27（ 1.54× ，每时钟 2.07×），对照组全平、每瓦 0.344 TF/W；rc3 在 Turing 的首个实机验证。260 W 墙、S3/S4 未测 | #240 |
| RTX 3060 12GB | v2.1.11、无核显 H610M；30 s 零写负控后全链绿（PLM ~14.6 ms、POST-FLR 存活、canary intact、POST-GOP 门保持）；双独立 stock 基线范围式 A/B：FP16 1.63–1.76×、BF16 1.80–1.94×、TF32 2.05–2.10×，双 FP32 对照平。 读回未验 （等提权 ssdiag）；113 条描述符远低于 winload 1024 池 | #238 |
| RTX 3060 Ti（联想 OEM 整机） | 首个逐精度锁定态 A/B：FP16 30.25 → 56.41（1.86×，按钟 1.96×）、BF16 1.84×、TF32 1.85×，FP32 SIMT 对照 0.95–1.01× 平；锁定态恰为理论峰值的 46.7%——"钳制=恰一半"的正向实证。另有 v2.1.0 全链通过（PLM 翻转读回、跨厂刷映众冰龙 VBIOS） | #199 · #11 |
| RTX 3070 8GB（台式机） | 2488 首个实机、官方 v2.1.11、无超频；EFI 全链绿（claim guard 判竞态成功、POST-FLR 存活、canary intact、shadow ROM 重建 verification），完整 loader.log 在档；CLPeak FP16 43.3 → 88.1 / BF16 43.3 → 90.5 TFLOPS；无系统内读回 | D#234 |
| RTX 3070 16GB（戴尔 OEM 魔改卡） | EFI 全链绿且读回全在日志（PLM 翻转、SS0/SS1、FLR 后选择器存活、native-GOP 重建）；同机四精度 A/B：FP16 +79.9%、BF16 +78.8%、TF32 +81.2%，FP32 对照 +3.9% 平；解锁后 SM 时钟反而更低＝发射率指纹。卡侧前提： 电源模式须"性能优先"，否则黑屏 ；无系统内读回 | #232 |
| RTX 3070 Ti（台式机） | v2.1.10 全链 + 进 Windows 保留 （ssdiag 读回 PLM 开、SS 在效）；同脚本 A/B：FP16 33.69 → 71.99（ 2.14× ）、BF16 2.09×、TF32 2.20×，FP32/带宽对照平——GA10x TF32 出厂同钳的桌面实测点 | #194 |
| RTX 3070 Laptop 8GB | FP16 42.05 → 82.06 TFLOPS；150W VBIOS + 超频环境 | S12 · 截图 |
| RTX 3070 Ti Laptop | WMMA FP16 45.51 → 88.84 TFLOPS；cuBLAS FP16 基本不变 | S36 |
| RTX 3080 10GB | 2206 首个 Linux 裸机：全链绿 + 系统内 diag UNLOCKED 并保持 ≥1.5 h；同会话零写负控 + 同引导 A/B 60.42 → 106.89 TFLOPS（ 1.77× ，每 SM 时钟 2.05×，280 W 档 99.67），340 W；无 ssdiag 读回、睡眠未测 | #230 |
| RTX 3080 12G LHR | FP32-accum 限速器移除的最干净同形 A/B（同形状同钟 8192³，SM 1740 MHz）：FP16-accum 114.37 / FP32-accum 111.06 TFLOPS，比值 0.971（限速器仍在应约 57）；936 FLOP/clk/SM = 架构 1024 的 91%，350 W 原厂墙未动、无 OC | D#227 |
| RTX 3080 20G | 安全启动常开下的首个完整闭环 （shim + 自签 MOK， .sbat 手工补节）：TF32 1.84–1.87×、FP16/BF16 1.65–1.74×、FP32 平，视频管线端到端 −30.0% 且 输出逐字节相同 ；BF16 GEMM 65 → 110–113（275 W 墙） | #210 |
| RTX 3080 Laptop | 自述成功，BF16 约 +33%；无前后绝对值 | S18 |
| RTX 3080 Ti Laptop | v2.1.0 成功自述；另一报告 BF16 45 → 72 TFLOPS，另有超频 | S04 · S09 |
| RTX 3080 Ti 20G（同德原生） | 解锁成功；设备 ID/VBIOS 待回传（同德原生不等于 ES，可能为修卡或 ES 散片，未给性能数值） | 社区汇编 |
| RTX 3080 Ti（台式机，B850） | 同机同种子三对 PNG 逐字节一致：ComfyUI Krea 2 Turbo INT8 热跑 43.31 → 38.87 s（ −10.3% ）、KSampler −15.0%；B850 首个平台。应用侧层级，无 EFI log/读回，工具版本未记录 | #231 |
| RTX 3090 | 无头四卡服务器（ASUS C621E + 断头 BMC）：事务 4/4 全绿（PLM ~72 ms、SS 写读、POST-FLR 存活、canary intact）；交棒后 bootmgr/grub 黑屏定谳为 GOP 句柄序， 673b8b9 修复、rc3 默认开， \tx-gop-no-reorder.txt 可退 | #228 |
| RTX 3090 20GB OEM（本人标注） | FP16 77.36 → 115.20 TFLOPS；本人另报睡眠唤醒后失效 | S46 · 截图 |
| RTX 3090 Ti | v2.1.10 免 marker 全链 + 输出哈希级 A/B （SM 1440→1015 MHz 同功耗做更多功）：BF16 1.66× 、273 W 降压下 TF32 +58%/FP16 +44%、300 s 稳态 +38%；HWiNFO 对照解锁后无一更热。另有 H3 INT8 工作流同 418.5W，单条总耗时 123.47 → 108.08 秒 | #195 · S25 · 截图 |
| RTX 4050 Laptop 6GB | 成功自述；仅解锁后 FP16 39.15 TFLOPS，另有超频设置 | S34 · 截图 |
| RTX 4060 Laptop | v2.1.11、混合输出、内置 ESP 型分区免 U 盘：全链绿 + ssdiag UNLOCKED /canary intact；A/B TF32 +81%、FP16 +77–84%、BF16 +78–87%、FP8 58.63 → 103.24（ 1.76× ），FP32 对照 −0.3% 平；运行期掉锁以 CUDA context 保活+ASPM 关 6/6 采样 12 min 保持 | D#229 |
| RTX 4060 Ti 8GB | 首个 8GB 2803 数据点：读回通过（PLM 开、SS0/SS1、READOUT_1=0）；cuBLAS 4096³ 中位 FP16 45.59 → 77.36（+69.7%）、BF16 45.64 → 77.74（+70.3%）、TF32 20.06 → 41.91（+108.9%），FP32 对照为噪声 | PR #87 |
| RTX 4060 Ti 16GB | 两位观众报告成功及生图变快；含华硕 B550M 平台 | S05 · S50 |
| RTX 4060 8GB（形态未说明） | MOSS Image 1024×1536、30 步，约 240 → 200 秒 | S31 |
| RTX 4070 Laptop（ 2860 · ASUS TUF F16） | FP16 N=4096：33.296 → 64.005 TFLOPS；另有成功自述； 2860 同样引导内 EFI 全绿 + ssdiag UNLOCKED（无 A/B） | S21 · S39 · #202 · 截图 |
| RTX 4070 台式机 | FP16 61.99 → 76.32–87.82 TFLOPS（150W/200W 条件）；生图 35 → 27 秒 | S13 · 截图 |
| RTX 4070（形态未说明） | Pony 1024²：11.1 → 9.0 秒；Wan2.2 5B / 49 帧：96 → 78.2 秒 | S44 |
| RTX 4070M 魔改卡 | AD106 / 10de:2820；自述更新后成功，FP16 40 → 70（单位未标） | S02 |
| RTX 4070 SUPER | 桥 BME 修复后 replay/unlock 通过，marker、SS0/SS1、FLR 后出口读回正确；cuBLAS 8192 七次中位 FP16→FP32 累加 70.5 → 100.1、BF16 71.0 → 107.0、TF32 35.5 → 48.4，FP16 累加与 FP32 SIMT 对照基本不变（220 W） | #3 |
| RTX 4070 Ti（华硕 TUF OC） | 本地修改版 v2.1.9 全链读回通过（POST-FLR verified、HANDOFF-OUT 全对）；cuBLAS 8192³：FP16 80.35 → 137.97（1.72×）、BF16 80.44 → 144.13（1.79×），FP32 对照 1.01× | Discussion #140 |
| RTX 4070 Ti SUPER | 含系统侧 UNLOCKED 截图；57.00 → 150.93 TFLOPS 的报告同时超频 | S07 · S10 · S23 · S51 · 截图 |
| RTX 4080 Laptop | 自述 FP16 约 57 → 80 TFLOPS | S08 |
| RTX 4080 16GB | 冷启动一次通过：WPR2 → marker → PLM 翻转 → 四写 → 选择器读回 → FLR 后 AON 存活 → bootmgfw 交棒；两次独立 A/B FP16 4096³ 100.53 → 185.50/185.24（1.85×）、BF16 4096³ 100.37 → 192.18/189.44（1.91×），FP32 对照不变（340 W 上限） | #53 · Discussion #72 |
| RTX 4080 SUPER | 成功自述、约 1.85×；未提供应用耗时 | S24 |
| RTX 4080 SUPER 32GB 改卡 | 含 TRX40 双卡；BF16 107.1 → 191.1，prefill +16.4%/+19.1%、decode +5.5%。另：SUBSYS 8986 形态 FP16 1.81×/BF16 1.83×/TF32 1.58×（跨引导对照）、 HVCI 开启下驱动 init 后不回锁 | S11 · S32 · S43 · #204 · 待补测上下文 |
| RTX 4090 | 截图 TF32 79.4 → 148.5（单位未标）；本人另报 MOSS BF16 约 +15%–20% | S40 · S45 · 截图 |
| RTX 4090 Laptop（ 2757 ，BIOS 独显直连） | v2.1.5：重启与断电冷启两次独立成功（HANDOFF 三布尔全对 + ssdiag UNLOCKED ），同 OS 锁定基线存档；同脚本 A/B BF16 1.53×、TF32 1.47×、FP32 1.000× 对照。v2.1.10/11 在该机 logo 挂死（已翻默认关预载），issue 留开 | #198 |
| RTX 5060 Ti 16GB（作为显示主卡） | Blackwell 2d04 无资产家族映射，双卡机中被安全跳过、系统正常（副卡 4060 Ti 全链通过）； 不能算 5060 Ti 自身的解锁 。自 #168 起 ssdiag / diag-unlock / EFI SAMPLE 会记录其 FEAT 块与熔丝（只读；门为 PL3-only，3/3 写入被丢），机理与探索现状见 docs/blackwell-gb20x-status.md | #56 · #168 |
| GTX 1080 Ti（负控） | 同机三张均被正确跳过；Pascal 不属于解锁对象 | #69 |
| Tesla V100-SXM2-16GB（负控） | 双卡机经 tx-select-bdf.txt 排除，目标卡正常解锁 | Discussion #140 |
| Quadro P600（显示副卡） | X99 无核显双卡形态中作显示副卡，被正确跳过零写入（负控）；目标 3060 12GB 正常解锁 | Discussion #131 |
| Quadro RTX 5000 | 报告者列为后续计划，尚无实测结果 | S01 | 
复现截图示例 
点击图片查看来源与测试条件。 完整图集：15 位观众的 22 张图片及说明 · 来源与 SHA-256 索引 。 

| RTX 3060 12GB 原图、来源与条件 | RTX 3080 10GB / UNLOCKED 原图、来源与条件 |
|---|---|
| RTX 4060 Laptop 原图、来源与条件 | RTX 4070 Laptop 原图、来源与条件 | 
实战案例 
兼容矩阵之外，这几个已闭环的案例展示了本工具背后的工程深度——每个都附完整日志与证据链： 
魔改 VBIOS 的计算负载 P8 锁（ #90 ） ：2080 Ti 的 EFI 事务被 booter 明文反汇编证明 源码级成功 ，Windows 里黑屏低频的真凶却是卡上刷过的 kingpin 类极限测试 BIOS（NV 发给 OEM 超频工作室的跑分特供，带 compute 负载独立 P-state 策略）。识别指纹： nvidia-smi 功耗读数远超零售墙。四层误导（判读假阴性/WHEA 硬件疑云/烤机正常/功率电路疑云）逐层剥开，最后一击来自多年改卡经验认出那个数字。→ 五层诊断链 · 机理开放问题 
X99 + CSM 交棒定律（ #35 / #61 ） ："事务全绿但 Windows 落 Code 12"历经四轮结论反转，最终定为交棒 console 归属链定律——与解锁/芯片族/拓扑无关，CSM off 即愈；后被 Zagitta 上游用户在 X99 上独立复现引证。→ 定律全文 
雷电解锁 = staging 低位化（ #74 ） ：TB 平台 ≥4 GiB DMA 全链不可达的三死形定位 + 两机两实现单变量实锤，催生 v2.1.8 默认低位 staging（现零反例）。→ 取证矩阵 
逐精度理论提升（简单分类口径；机理推导、三代 SM 架构图与 stressor 工具对账见 理论提升依据 ）： 

| 精度档 | 执行单元 | 出货钳制（RTX 20–40） | 理论上限 |
|---|---|---|---|
| FP16 · BF16 · TF32（FP32 累加张量路径） | 二~四代张量核 | 半速出货 | 2× |
| FP8（E4M3/E5M2） | 四代张量核（SM89+） | 半速出货 | 2× |
| FP16（FP16acc）/ INT8 / INT16 / INT32 / FP32 / FP64 | 张量核 / CUDA 核 / FP64 核 | 无（出厂全速） | 1× | 
实际倍数受功耗墙、显存带宽与逐 die 分箱制约（典型 1.5–2×，同频归一化贴近 2×）；CMP 矿卡例外（÷32 全路钳制，上限 32×）。 
完整兼容性矩阵与逐卡实测 （含 4090M 2757 / Alienware m18 R1 约 2 倍） 
开始使用 
1. 获取工具并检查前置条件 
从 Releases 下载并解压发布包。发布包不附带 NVIDIA 固件，制盘脚本会自动下载指定版本并校验、生成所需文件。 
准备一个 FAT32 U 盘，先备份其中的文件。目标机器须使用 UEFI 启动，关闭 Secure Boot，或为 EFI 自签并信任证书（Secure Boot 开启时的路线 A/B/C 与 make-secureboot-cert 的 A/B/AB 自动化见 FAQ Secure Boot ）。笔记本优先使用独显直连，从系统选择“重启”后进入一次性启动菜单。 
Turing 用户（RTX 20 / GTX 16）： 2.2.0 起默认 small-WPR（960 KiB 堆） 已移除“必须 GSP 模式”的硬前置 ——TU106 台架（本机 2070 为显示输出卡）的系统内验证里，legacy（ EnableGpuFirmware=0 ， GSP Firmware: N/A ）与 GSP-ON 两种驱动栈都接受了解锁终态（legacy 下 stock / 六写 pivot 尾 / 纯 pivot 三种载荷终端均可用；GSP 用 pivot 系终端，六写 stocktail 终端勿用）；此前“legacy 初始化 TDR/Code 43”的矩阵全部产生于大 WPR 几何（回归对照用 tx.ini 的 wpr = big ）。 
GSP 仍是经过最多实机验证的推荐路径。若选择 GSP，先在目标 Windows 的管理员 PowerShell 运行一次并重启，确认 GSP 固件已运行后再制盘： 
.\enable-turing-unlock.ps1 选择 legacy 可跳过这一步。Linux Turing 目标同理：small-WPR 下 CPU-RM（ NVreg_EnableGpuFirmware=0 ）不再是硬前置（Cyridd 40HX 的 Linux 610/615/620 CPU-RM 三版实测；本项目的系统内 legacy 验证在 TU106 Windows 台架）；仍应检查 RTD3 ，避免进入系统后掉电丢失解锁。 
2. 制作启动 U 盘 
在 目标机 （要解锁的机器）的解压目录直接运行：脚本自动识别本机显卡代际，只生成并下载对应固件。脚本会在自身目录与其 EFI/BOOT/ 子目录两处自动寻找 BOOTX64.EFI （发布包 zip 是后一种布局，仓库 checkout 是前一种；两处都没有时报错并列出这两个候选路径）。 
Windows PowerShell： 
.\make-usbroot.ps1 Linux / WSL / Git Bash： 
bash make-usbroot.sh 在另一台机器上制作时显式指定代际：40 系 -Family 40 ，30 系 30 ，20 系 20 ，16 系（GTX 16 / CMP 30HX / tu11x ）用 -Family 16 ； 一台机器里有多个代际的卡时把代际逗号并列 （如 -Family 30,40 ，只打这两代、不拖无关资产；跨代含 16 系则如 -Family 16,30,40 ）。 -Family all 覆盖全部四代（ tu10x,tu11x,ga102,ad102 ）。漏掉某一代，那张卡启动时会被跳过并在 loader.log 里点名。 
20 系 TU10x 制盘时可选两套已钉金标：默认 -Tu10xPayload all-gates / --tu10x-payload all-gates （12 写，含 SS0/SS1、Gen3/TPC/PMGR PLM 门与 WPR2； tpc_unlock / tpc_lock 必需），或用 ss 选历史 2 写保守金标（ FEAT_PLM + WPR2_HI ，host 再写 SS0/SS1；不需要任何额外 PLM 门，但不能与 TPC 阶段同用，否则 loader 在事务前拒绝）。选择结果记录在 nvuu-stick.json 的 tu10x_payload ；40 系没有此选项，固定使用 FEAT_PLM + XVE_PLM + RECONFIG_PLM 三开门默认金标。 
Windows 需要 PowerShell 5+；Linux 版需要 glibc ≥ 2.34（如 Ubuntu 22.04+ / Debian 12+）。首次生成需要联网，下载或校验失败时先处理错误，不要换固件版本。 
生成的文件位于本地 usbroot/ ，其中已含 EFI/BOOT/BOOTX64.EFI ，且只包含运行所需的文件。把 usbroot/ 的 内容 复制到 U 盘根目录即可（不要连目录一起拷成 U:\usbroot\ ）。 
U 盘（FAT32）
├── EFI/BOOT/BOOTX64.EFI
└── 固件文件（脚本末尾列出的 .bin 文件） 保留脚本生成的 v67-*.bin 解锁文件。 完整文件清单与用途 。 
免手动复制（可选） ：生成完成后脚本会探测本机 现有 FAT32 分区并询问是否一键安装——内置盘上 非引导 的数据 FAT32 分区提示"持久化安装"（此后只从主板一次性启动菜单选择该卷引导，无需 U 盘；部分主板不枚举内置盘 FAT 分区，U 盘仍是通用路径），U 盘上的 FAT32 分区提示"安装到 U 盘"。对陌生目标安装只追加文件：同内容文件跳过，同名异内容文件拒绝整个目标并逐个列出；只有盘根 nvuu-stick.json 标明是本项目先前安装的布局时才允许原地升级（覆盖旧文件并清理已淘汰的旧配置/中间产物）。绝不创建/调整/格式化分区、绝不写系统 ESP、绝不添加 NVRAM 启动项。 
内置盘持久化注意 ：文件会留在内置盘上，拔掉 U 盘不会恢复原状——不再使用时请删除该数据分区上的本工具布局（至少 EFI/BOOT/BOOTX64.EFI 与盘根资产）；该 FAT32 分区在系统内可读写、不受完整性保护，勿让不可信用户或程序改动其内容；固件本身可能自动枚举或记住内置 FAT 卷的启动项（工具不写 NVRAM，但无法阻止固件添加），首次使用后请在固件启动菜单/启动顺序中核对并去掉不需要的条目，之后仍只从一次性启动菜单进入；自行缩容系统盘/新建分区前先备份数据并确认 BitLocker 恢复密钥，分区操作由用户自行完成。两处都没有可用目标时会打印两条路线的准备指引。脚本化场景用 -NoInstallPrompt / --no-install-prompt 跳过询问，或 -InstallTo D:\ / --install-to <挂载点> 指定已存在的目标。 
替换已有 EFI/BOOT/BOOTX64.EFI 前先备份。不要复制到系统 ESP，也不需要调整永久启动顺序。完整文件用途、异机制盘、多卡选择和其他选项见 USB 文件与选项 。 
不确定机器或驱动状态？先跑一次只读预检：Windows 运行 release 页单独附带的 ssdiag-x86_64-windows.exe --inventory （免管理员），Linux 运行 python3 tools/diag-unlock.py --inventory （免 root）。它给出家族准入判定（IN-SCOPE/OUT-OF-SCOPE）和已知风险提示（Secure Boot、Turing GSP 模式、特定驱动族回锁等），也是 issue 报告里硬件信息的免手查来源。 
3. 启动并验证 
从固件的一次性启动菜单选择 U 盘。 
版本屏按 空格或回车 运行；其他键或 30 秒不操作会中止事务并交回系统引导器。目标 GPU 暂时黑屏或冻结末帧属正常现象。 
等待工具完成并自动链回系统，日志在 U 盘根目录 loader.log 。 
Windows 下用 release 页 单独附带的 ssdiag-x86_64-windows.exe 检查系统内状态（它不再打进 zip——内含内核驱动、宿主未签名，整包会被部分杀软引擎误报，见 杀软误报 ），并用相同负载比较解锁前后的性能。Linux 可在源码仓库运行 sudo python3 tools/diag-unlock.py 。详见 验证与修复 。每次冷启动需要重放。 
选了 U 盘一闪回到启动菜单（或直接进系统）、盘上没有 loader.log ，说明 EFI 根本没被执行——此时也没有任何写入；多数是缺 EFI/BOOT/BOOTX64.EFI 或 Secure Boot 还开着，按 无法启动排查 逐条核对。 
遇到 STOP、异常或黑屏卡死， 同会话不要重试 ；完全断电后拔掉 U 盘、不走该一次性启动项（内置盘持久化安装则直接选原系统引导项，或先删除该数据分区上的本工具布局），再按 恢复说明 检查。 
解锁日志全绿、Windows 却起不来（ 0xc000009a 恢复屏）？机制与已默认的修复见 交棒前的低位内存 。 
想按“只读 → agitate-only → 真实 TX”分阶段验证或部署？见 分阶段事务流程 （社区实践；内部常驻形态非官方推荐）。 
EFI 事务成功、进系统却没有解锁？ 提 issue 前先看 为什么解锁过的卡一进系统又被锁回去 ——多数是平台侧的复位或掉电事件，不是驱动在反制；那一节有判据、该抄日志的哪几行、以及还能做什么。 
让 Agent 帮忙部署： 部署指南 。可以直接把下面这句话交给它： 
请根据 https://github.com/physicsdolphin/nv-uefi-unlocker/blob/main/AGENTS.deploy.md ，帮我安装 nv-uefi-unlocker，为我的显卡解锁。 
自行构建（可选） 
使用发布包可跳过本节。需要 Rust 工具链；Windows 选择 MSVC 版本。在仓库根目录运行： 
rustup target add x86_64-unknown-uefi
cargo build --release
cargo efi-tx EFI 程序生成在 target/x86_64-unknown-uefi/release/loader.efi 。用以下命令制作启动文件（40 系示例；30 系改 -Family 30 ，20 系改 -Family 20 ，16 系显式用 -Family 16 ）： 
.\release\make-usbroot.ps1 -Family 40 -AssetsExe .\target\release\assets.exe -BootEfi .\target\x86_64-unknown-uefi\release\loader.efi bash release/make-usbroot.sh --family 40 \
--assets ./target/release/assets \
--boot-efi ./target/x86_64-unknown-uefi/release/loader.efi 为什么必须带 -AssetsExe / -BootEfi （或 --assets / --boot-efi ） ：省略这两个参数时，maker 会改用 release/ 目录里的 发布随附副本 （只在发版打包时更新）。自行构建后不带参数，maker 可能运行 较旧的资产工具与 EFI ——maker 现在会检测这种过期（ [stale] 黄色警告并给出正确参数），照警告加上参数即可。 
之后按上面的布局复制到 U 盘。 只读诊断、测试与开发说明 。 
falcgen：第一性原理 payload 生成器（开发向工具） 
这是一台"写链进、payload 出"的全自动攻击面生成器。 输入一行任意 地址=值 写链，输出可直接点火的 64000 字节 boot 载荷——帧文法、gadget 地址、canary 纪律、逐 die 帧预算全部由生成器自动解决，人只写政策。 对任何 PL0~3 任意层级可写的目标，理论上都能生成对应 payload ——无论 PLM 门把主机写挡在哪一层：落笔路径是签名固件自己在 heavy-secure 层内经熔丝窗写入，PLM 免疫、任意地址落点（3060 台架八类地址全落实证：0x1480/0x1fa824/28/0x8203f0/0x820040/0x8200fc）。 一次引导攻打大量目标 ：20 系单包至 328 写 、30 系 59 写 、40 系 6 写 + 门开后宿主侧补写无限量——一次点火 = 整条链，不用循环多次引导。 四系 × 三模式矩阵逐格实跑验证、FIELD 状态逐格如实标注：见 falcgen-manual §4.5 ——宣传语背后每一格都有硅证据或如实标注的空格。 
tools/falcgen 是本仓库解锁载荷的研究/生成工具链：位置无关 fuc5 解码器 + 窄解释器 + gadget 扫描器 + payload 合成器——只吃解密 booter 明文、 自动推导栈几何，合成逐字节可验证的 V67 载荷（写链是 payload 唯一的政策输入）。 TU102/GA102/AD102 三张金标逐字节复现；GTX 16 系（TU116）是第一个没有上游表、完全 第一性原理产出的 die。各族 SS 解锁链与 AD102 BAR1（2^n 尺寸表）已做成门控预设 （产物被钉 SHA 逐字节自测），逐 die 写数预算（TU102/TU11x=2、GA102=1、AD102=4） 是机械边界，超链硬拒。 
全离线、零 GPU 接触 ：synth 不需要任何 NVIDIA 资产；产物与金标不入库；普通解锁 用户不需要这个工具——实机执行始终是独立门控决策。深入阅读： falcgen README · 操作手册 · 门清单与砸烂边界总账 。 
pe-sbat：Secure Boot 路线 B 的原生 .sbat 补节器（开发向工具） 
tools/pe-sbat 是零依赖的宿主侧工具：给未签名 loader 追加 shim ≥ 15.3 要求的 .sbat 、做语义/逐字节校验，并按 shim generate_hash 口径打印 MokManager 哈希登记用的 PE image hash。 make-secureboot-cert.ps1 优先自动探测 pe-sbat.exe （找不到才回退 WSL objcopy ）；bash 用 --pe-sbat PATH 可选原生路径。它不签名、不碰密钥/MOK/shim/U 盘/NVRAM，也不接触 GPU/固件；签名仍由 signtool / sbsign 完成。构建： cargo build --release --manifest-path tools/pe-sbat/Cargo.toml 。详见 立项书与实现记录 。 
与 nvoc 配合 
本工具解除 Tensor 计算性能限制； nvoc 在系统内提供功耗、电压和超频控制，两者可以叠加。 
先完成本工具的解锁，在系统内确认状态并记录基准。 
按 nvoc 文档 选择适用于显卡的控制方式。kmd 功耗墙解锁在移动端可用，10/20 系桌面卡的效果尚待验证； set-volt-rail-limit 的电压墙控制适用于 10 系及之后 GPU。 
用 cli-stressor-cuda-rs 在相同负载下对比，监控功耗、Hot Spot 和限频原因。 
组合后功耗和温度可能大幅超过原厂包络，需自行确认散热与供电余量。 组合测试结果与风险说明 。 
关于作者与团队 
作者是一名长期硬件超频与显卡改装爱好者，经手超频魔改维修运维的 NVIDIA 显卡累计超过 数百 块（含大量矿卡与魔改卡），多年从事笔记本、桌面计算机、服务器运维、硬件维修、UEFI BIOS魔改逆向、硬件安全调试； 
本项目是与同学一起进行的学生兴趣研究。正因如此，工具的每个写路径 都按"读回验证 + 证据归档"纪律设计，失败场景的恢复手段见 安全约束与实现边界 。 
本项目的开发过程使用了 AI 编程助手。与所有代码相同，AI 产出不享受任何 默认信任：事务代码是上游 GPL-2.0 实现的行为级移植，须先通过行为级模拟器 全绿、再经实机读回验证才进入发布——这条规则对人类与 AI 写的每一行代码 一视同仁。 
参考资料与仓库 
本项目是社区工作的直接受益者与衍生者，完整致谢见 docs/credits.md （按仓库历史中的实际作用核对归类）。 
特别致谢 · 16 系（GTX 16 / CMP 30HX）Windows 接受路径 ： 
cmp30hx-unlocker （rommel193911） ： 首个把 TU116 / CMP 30HX 的 Windows 接受路径做成可复现实证的公开项目—— 64,000 字节四门 V67 金标（ 56e5addb… ，四写 DEBUGCTRL_PLM / FLOORSWEEP_PLM / XVE_B_PLM / XP3G_PLM0 ， $r3 入口 + 写型 D27 终端）、宿主 volatile fuse-shadow Row-0/1 re-sense（清三个 Gen3 禁用与七个 SM_SPEED_SELECT ）、XVE/XP Gen3 策略与 GPU/上游端口 TLS、 原厂签名复原、clean post-Gen3 FLR 的完整顺序。本项目按 20 系标准把它并入 主线（行为级独立 Rust 实现，GPL-2.0-only；四个 PLM 门按本项目默认保持 OPEN、以 clean FLR 为接受判据），未复制其代码或资产。其上游方法学来自 Cyridd/cmpunlocker ；其 README 推荐的驱动补丁项目为 dartraiden/NVIDIA-patcher （本项目流程不依赖该补丁，仅作生态致谢）。详见 credits.md 16 系专节。 
三处单独点名 （完整名单见 credits.md §6 ）： 
8bit2qubit （PR #5） ：确诊 booter 0x89 的真因——GPU 上游 PCI 桥 Bus Master 未使能，设备 DMA 收到 Master Abort——并给出 修复（ BridgeMaster ：事务前使能、结束原样还原）与第四张验证卡。台式机群体性 失败之谜由此闭环，该修复至今是每条事务的必备前置。issue #98 的记录勘误也由他 核对全部 release tag 源码、在同一台机器上双构建重跑后钉死（守卫作用域缺陷引入于 4b7e955 ，非初版）。见 bridge-bme 根因记录 。 
seti9585 （#107） ：v2.1.10 起成为默认显示恢复 路径的 native-GOP console 重建（从本卡影子 Option ROM 提取未改原厂 GOP 并显式 启动）由其提出——其自有的 RTX4080SUPER-Tensor-Core-Unlocker 先证了机制，其对首版实现的源码复审抓出了 EFI_DECOMPRESS 协议结构体的字段错位 （#128 冻结点真因， edecba5 ）。发布说明同列署名；该方法是行为借鉴、代码独立 实现（其仓库无许可头）。 
cmpunlocker （Cyridd） ：Turing 无 GSP（CPU-RM）路径的首个双 OS、可复现实证——40HX 用 960 KiB（Windows）/ 1 MiB（Linux）小堆把 WPR 起址抬出原生 ACR 落点；本仓库 2026-11-30 的 small-WPR 默认化直接以该几何为先验（TU106 attempt8 legacy 系统内接受）， wpr = big 是对这份先验的显式回退口。差距考察与几何对照见 docs/turing-cpu-rm-gsp-off-2026-11-30.md 。 本仓库还参考了其另一条 CYA/CFG ReBAR 激活路线作为备选 （ rebar_route = cya_cfg ）；ReBAR Stage B 在 ACPI _CRS 之外，也借用其 DXE GCD 空闲 MMIO 分配探测作为可用放置空间的另一种探测方法；TPC 解锁参考其 fuse-row re-sense 方法学，并用本仓库 falcgen 生成的 12 写 pivot/all-gates 负载优化攻击预算、稳定解锁流程，厘清 TPC/GPC 的 [DEF] / [OFF] 屏蔽机制， 验证并推广到整个 TU10X GPU 家族。 
开发期实际研读与引用的仓库已 clone 至本地 reference/ （不入库），按作用分组： 
事务链母本与一手权威 
gpu-unlock （GPL-2.0）——事务链移植母本； unlock_610.c 逐段对照与 mock 测试蓝本 
gpu-unlock-ada （GPL-2.0）—— AD10x 四写链源头；28e1 报告（Windroid234）是本项目直接依据，并驱动本项目 三处判据修正（FBPA 0xffffff0f 接受、scrubber 非致命、EALREADY 不 FLR） 
gpu-unlock-bar1 —— AD10x 大 BAR1 参考线（未并入主线） 
cmp90hx-unlock ——V67 载荷链源头 
open-gpu-kernel-modules （MIT）—— 引导路径一手权威：Turing 引导路径四处代际差异（BOOT_DIRECT、portal 直写、 RM_RISCV_UCODE_DESC v4、FWSEC generic-BL）全部据此考据落进代码 
AD103_win_unlocker （TOTORONG）—— Windows EFI 载具工艺先例（GOP 断连/链式交接/事务日志范式） 
Turing 谱系与定址（0x4096xx FEAT 块） 
cmp170hx ——PLM 语义、booter 0x89/0x91 状态码字典与验证方法论 
cmp50hx-unlock ——Turing 谱系实机闭环 源头：50HX（TU102）31.7× 实测，40HX/50HX 共用 TU102 booter 归档，是 TU106 全链可行性的实机依据；FEAT 块 0x409650/64/6c 定址亦出自此 
turing-unlock （nlzy）——Zagitta kmod 的 Turing 官方改编（Dell 2080 Ti 22GB，FP16 约 1.6×）；TU102 gadget/栈几何 表与 GSP IDA 库来源； TU_FEAT_READOUT 0x409668 引用源（ssdiag 与 loader 的 Turing readout 同源） 
travis-mcdevitt/nv-uefi-unlocker —— 本项目下游 fork，其 Turing 成功链记录进入 0x91 取证对照 
tu102-22g-uefi-unlock —— TU102 22G 改装卡 UEFI 方案（22G 支持线的同类对照） 
同类 Windows/UEFI 先行工作 
cmp30hx-unlocker （rommel193911）——TU116 / CMP 30HX 的 Windows 接受路径实测：四门 64 KB 金标、宿主 volatile fuse-shadow Row-0/1 re-sense、clean post-Gen3 FLR； 本仓库 16 系标准流程的行为参照与特别致谢对象 
rtx30-unlock ——Zagitta kmod 的 Windows/UEFI 移植（GA10x 同类先行） 
rtx30-unlock-windows-toolkit —— 上者的单卡单显伴侣工具 
rtx3080-unlock-public —— RTX 3080 10GB UEFI 实验先行（韩文） 
KohakUnlock ——Turing 谱系 （boot-hook 形态）与 4090 Windows/UEFI 的源码优先研究 
Turing-unlock （haohervchb）—— 2080 Ti（TU102）易失解锁，2026-10-22 单跑成功记录 
nv_unlock_win ——Titan RTX Windows 内核例试验（同目标的另一条路） 
gpuunlock ——4090/4070 Ti SUPER 合并发行版 
寄存器/熔丝侧线 
ReBarUEFI （xCuri0，MIT）——30 系+ ReBAR 平台侧机制权威（枚举期 hook + PCIe ReBAR 扩展能力）与平台大 BAR 限制补丁目录； NvStrapsReBar 是其 Turing fork——推翻本项目此前"Turing BAR1 不可扩"的判断；M1 采样 PSTRAPS 解码直接依据 
ga100-fuse-re · gpcprobe · 170hx-rir-tool ——GA100 熔丝/RIR 架构（熔丝语义参考线） 
p104-gen2-unlock ——P104 PCIe Gen2 链路工具（PCI 配置空间操作参考，与算力解锁正交） 
CMP 钳制机制史前史 —— FluidX3D #8 （2023-10-27， FP_CONTRACT OFF 禁 FMA 收缩：按指令类型降发射率的最早 公开行为学证据）→ NVIDIA-patcher #73 （2023-12-06，jetcat8848：170HX FP32 0.395→6.285 TFLOPS 15.9× + efuse 1/2^n 分频假设——九路速率选择器模型雏形，通向 2026 寄存器级破解的源头 线程）；详见 docs/credits.md 与 theoretical-uplift §2 史前史注脚 
逆向工具链 
envytools ——envydis（fuc5 Falcon 反汇编，量产 booter 安全段为密文、需密钥在场才可解）+ nvbios 
faucon ——fuc5 反汇编备选（实测解不了 量产 booter） 
解锁后软件栈适配研究 
unlocked-ada-gemm （Harry Chen） 与 配套博客 —— 8×RTX 4090 解锁态的首份系统 GEMM 性能分析：指令级翻倍坐实后端到端 cuBLAS 仅 +12–34%，根因是 CUDA 库的 kernel 自动选择按出厂半速模型校准（完全静态 启发式，感知不到解锁态；伪装设备属性无效），库内自带最优 kernel 只是排序 靠后；按形状实测遍历候选择优（autotune）可回收 FP8 1.17–1.93×、非对称大 矩阵 FP16/BF16 1.3–1.64×，超大 K 需 CUTLASS swizzle。调优方法与各精度推荐 配置见其仓库与博客；本项目侧判读见 性能 FAQ 与 theoretical-uplift §7 墙 4 
平台侧伴侣工具（与本项目无关） 
gsetupmod （MikeWuPing，个人使用免费/ 商用联系作者）——UEFI 设置浏览器：解析固件 HII/IFR，把 SUPPRESS_IF 隐藏项以 可编辑形式显示并经 UEFI 变量写回；本项目在丢锁对策（固件 ACPI D3 开关，含隐藏项） 中引用其定位开关，G614JV 实测与解锁隐藏 BIOS 菜单等效（需 Secure Boot 关闭）。 见 FAQ 丢锁一节实例记录 
许可： GPL-2.0-only （ LICENSE ）。NVIDIA 固件与 VBIOS 版权归 NVIDIA，按其 原许可条款从钉版公开包本地再生，不在本仓库分发。 
原理科普： 专业用户版 · 入门用户版 
社区讨论与报导（语言随条目标注）： Reddit （EN） · TechPowerUp （EN） · Wccftech （EN） · NotebookCheck （EN） · HKEPC （ZH-HK） · PCGH Extreme 论坛 （DE） · Tom's Hardware （EN） · VideoCardz （EN） · 游民星空 GamerSky （ZH） · Guru3D （EN） · Frandroid （FR） · Mezha Media （EN； 中文版 ） · Digg （EN） · HotRepo （EN） · HardwareCooking （FR） · Playground.ru （RU） · FanaticosDelHardware （ES） · OMGPU （FR） · PauseHardware （FR） · Gaming-ST （JA） · GECID （UK） · GPU-Unlock.net （EN） · IT-SVR （KO） · ShiftDelete （EN） · GizNewsDaily （EN） · PixLib （RU） · ShiftDelete 论坛 （TR） · eTeknix （EN） · 滄者極限 Coolaler （ZH-HK） · XFastest （ZH-HK） · GameApps.hk （ZH-HK） · HyperAI 超神经 （ZH） · 电玩帮 （ZH） · 夢想數位工坊 （ZH-HK） · WORLDTECH （ZH） · 小萝卜の博客「在NVIDIA显卡上解锁FP16算力」 （ZH，个人实践记录） · bailu974「Secure Boot 笔记本实操记录」 （ZH，卡键补丁 + Insyde 按文件信任 + ESP 驻留部署） · shisa84「RTX 3060 解锁 vs RTX 5050：ComfyUI 实测」 （EN，v2.1.11 实操指南 + 三工作流时间/能耗 A/B） · Telset.id （ID） · Silicon Report （EN） · Kantan.News （EN） · digitalcitizen.life （EN） · PC Test Bench （EN） · Hooshware （EN） · X/RoundtableSpace （EN） · X/Pirat_Nation （EN） · XenoSpectrum （EN） · DNS Club （RU） · HardwarePremium （ES） · Shahrsakhtafzar （FA） · DicasPC （PT-BR） · Diario da Midia （PT-BR） · Facebook/PCMR HUB （EN） · YouTube/Max Herrera （EN） · ProfesionalReview （ES） · Facebook/ComfyUI 群组 （EN） · 搜狐 （ZH） · 网易 （ZH） · X/NFT_Chen （ZH） · Instagram （ZH-HK） · 网易 （ZH） · X/xiax0603 （ZH） · WindowsForum （EN） · Hacker News （EN） · YouTube/究極完全体ガジェモン （JA） · Facebook/老N顯示卡 （ZH-HK） · TechNews 科技新報 （ZH-HK） · 電腦王阿達 （ZH-HK） · 腾讯新闻 （ZH） · AHAN 格點全球 （ZH） · Facebook/Coolaler 粉絲團 （ZH-HK） · FreeLLM （EN） · the9.pro （PT-BR） · TrashExpert （RU） · Facebook/Fier De Mon PC （FR） · PBX Science （EN） · Fosswire （EN） · YouTube/Kempinator Gaming （EN） · YouTube/duffytechnology – overview （EN） · YouTube/duffytechnology – full walkthrough （EN） SECNews （EN） · Quasar Zone （KO） · GiggleHD （KO） · Global Computer Community （EN） · zod.kr （KO） · Inven （KO） · 知乎专栏「国人开源RTX 显卡解锁工具：AI 性能最高提升2.6 倍」 （ZH） · 知乎专栏「RTX显卡算力提升75%！老黄的算力枷锁，被一张U盘破解了」 （ZH） · 知乎问答「开源工具称不改驱动可解锁RTX 显卡75%算力」 （ZH） · 搜狐「无需刷BIOS！开源工具NV UEFI Unlocker发布」 （ZH） · 搜狐「开发者发布NV UEFI Unlocker工具解锁NVIDIA显卡AI算力」 （ZH） · 凤凰网「RTX 20/30/40显卡一键提升75%性能！不刷BIOS、不改驱动」 （ZH） · 新浪财经 （ZH） · 360game （ZH） · 完美下载「nv-uefi-unlocker 解锁RTX 张量单元限速」 （ZH） · 宝藏星球屋 （ZH） · GitCode 博客「解锁后黑屏或蓝屏怎么办？恢复与排障完整指南」 （ZH，排障向） · Bilibili「RTX 3080 Ti算力解锁— 全流程与注意事项」 （ZH，观众实践记录） · Cool3c 電腦王 （ZH-TW） · 巴哈姆特「RTX 20／30／40 系列『AI 算力解鎖』整理」 （ZH-TW，持续更新帖） · Threads/so_budget_pc （ZH-TW） · Threads/PCDIY! （ZH-TW） · Threads/5min_ai （ZH-TW，RTX 4060 笔电实测） · Instagram/PCDIY! （ZH-TW） · Facebook/HKEPC （ZH-HK，2080+ 回应） · Facebook/唐電電腦 （ZH-TW） · Facebook/Vibe Coding Taiwan（3080Ti 实测） （ZH-TW） · X/hkepcmedia （ZH-HK） · ソフトアンテナ （JA） · Modders Inc （EN） · Pureinfotech （EN） · remio （EN） · Sesame Disk （EN） · Technwz （EN） · IndieRaiders （EN） · PCGH 主站 （DE） · overclocking.com （FR） · geekus.fr （FR） · LaRevueGeek （FR） · PCNews.ru （RU） · insidepc.tech （RU） · newgadget.club （UA） · streberi.rs （SR） · Vmodtech （TH） · ChatNews.id （ID） · Reddit/r/DIY_Geeks （EN） · Reddit/r/NewMaxx （EN） · Reddit/r/fosswire （EN） · Reddit/r/Amd_Intel_Nvidia （EN） · Reddit/r/LocalLLaMA「GPU unlocks (FP32 accumulation)」 （EN） · YouTube/TechSpark （EN） · X/Pureinfotech （EN） · X/qwerty__cs （EN） · Instagram/ufd_tech （EN，12万+ 赞） · Instagram/moddersinc （EN） · Instagram/code_signals （EN） · Instagram/classified.ai （EN） · KOCPC 英文版 （EN） · Guru3D 论坛帖 （EN） · Reddit/r/tomshardware （EN） · Reddit/r/HighVRAMHardwareWatch （EN） · Facebook/Tom's Hardware （EN） · 什么值得买「你的RTX一直"虚标半速"？这张U盘撬开了老黄的算力锁」 （ZH） · GitCode 博客「nv-uefi-unlocker 的社区谱系与技术致谢」 （ZH） · CSDN 博客「解锁后如何确认生效？性能验证全攻略」 （ZH） · 搜狐/简明科学指南「RTX显卡性能提升75%」 （ZH） · UNIKO's Hardware （ZH-TW） · Threads/@pzman3d （ZH-TW） · YouTube/true visuals （EN，RTX 3060 vs 5050 ComfyUI 实测） · YouTube/Jake Bonbrake （EN，1.4万+ 次观看） · YouTube/Dofu AI （EN） · YouTube/Swarowsky Tech （EN，1万+ 次观看） · YouTube/Star_Owal （ZH-TW） · YouTube/terminal-max（Shorts） （EN） 
Star History
