---
type: rss-capture
created: 2026-12-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/lishanglong90/koubou-video-edit
published: "2026-12-26T19:41:05Z"
signal: stars 186
---

# lishanglong90/koubou-video-edit

> Nguồn: https://github.com/lishanglong90/koubou-video-edit · 📅 2026-12-26T19:41:05Z

⭐ 186 (repo tạo 2026-12-26) · Python — 李尚龙一人公司剪辑秘密首次公开｜竖屏口播视频 AI 剪辑 skill

Branches Tags 

Open more actions menu 

Latest commit 

History 
2 Commits 
2 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| docs | docs | docs | | |
| skills/ koubou-video-edit | skills/ koubou-video-edit | skills/ koubou-video-edit | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

koubou-video-edit 

剪口播视频的一份 Claude skill：一个人对着镜头说话，录完交给它，做成一条能发的竖屏成片。不用 Claude 也行，脚本可以自己一条条跑。 
A Claude skill plus Python scripts that turn a recorded talking-head video (mainly Chinese speech) into a finished 1080x1920 vertical clip: transcription, retake and dead-air finding, noise reduction, bilingual subtitles, web-page cards with highlighter marks, sample-based music, covers and a self-check before delivery. The docs are in Chinese. Tested on Ubuntu 24.04 x86_64 only. The original code, docs and picture are MIT-licensed; third-party tools, models and recordings keep their own terms. 
Li Shanglong is a creator with 16 million followers on WeChat Channels. He runs a one-person company and has distilled the AI editing workflow he uses himself into this open-source skill for vertical talking-head videos. 

图里的小机器人、网页和字幕都是示例，用代码画的。封面只抠出了头，是抠图模型没认全这个卡通身子。 
它做什么 

听 ：降噪，听写，每个字带时间。列出一秒以上的空档。吸鼻子、清嗓子这种短响夹在中间，也算空档。 
剪 ：你写下留哪几段，它拼起来，接缝处声音叠化、画面换景别，再复听一遍给你对字。 
排 ：竖屏平时照原片构图铺满，出网页时网页在上、人在下。网页能虚化、打码、划线，镜头会推。双语字幕，大字，几种特效。 
配 ：用真乐器的录音现拼一段配乐，自动给人声让位。整条响度 -14 LUFS。 
出 ：竖屏成片、竖封面、两种语言的 srt。同一份设置还能再出一版 1920x1080 横屏和横封面。 
查 ：坏帧、黑场、定格、响度、有没有破音，声音和画面差几帧。 
剪哪一句、留哪一句，要有人拿主意：用 Claude，就是 Claude 读了听写来定；自己跑，就是你来定。它不上传，也不发布。 
装 

先把这个仓库取下来：页面上点 Code，选 Download ZIP，解开；或者用 git clone 。下面的命令都在取下来的文件夹里跑。脚本都用 bash 和 python 来叫，不靠文件的可执行权限。 
1. 系统里的东西 

要有 Python 3.12 到 3.14、ffmpeg（带 libass 和 libx264）、git、curl，还有字体 Noto Sans CJK SC 的 Bold 和 Black 两种粗细。Ubuntu 24.04 上： 
sudo apt-get update
sudo apt-get install python3-venv ffmpeg fontconfig git curl bzip2 fonts-noto-cjk fonts-noto-cjk-extra 
2. Python 包、模型和乐器录音 

python3 -m venv .venv . .venv/bin/activate
pip install -r skills/koubou-video-edit/requirements.txt
bash skills/koubou-video-edit/scripts/setup.sh 
setup.sh 会先查系统里缺什么，再下载约 630 MB 的模型和录音，放在 ~/.cache/koubou-video-edit ，只下一次，下完核对校验和。Python 包另占约 470 MB。 

| 参数 | 作用 |
|---|---|
| --no-cover | 不装抠图模型，省 171 MB，封面就做不了 |
| --no-music | 不装乐器录音，省 187 MB，配乐就做不了 |
| --sensevoice | 多装一个听写模型，用来对照，多 230 MB | 
最后打出「都齐了」，就是装好了。 
3. 放进 Claude 

Claude Code ：把 skill 的文件夹抄过去。每次开 Claude Code 之前，先在同一个终端里激活上面那个虚拟环境，它才找得到那些包。 
mkdir -p ~ /.claude/skills
cp -r skills/koubou-video-edit ~ /.claude/skills/ 
claude.ai ：把 skills/koubou-video-edit 这个文件夹压成 zip，压缩包里最外层要是这个文件夹，再照 官方说明 上传。要打开代码执行，沙盒要连得上 GitHub 和 PyPI。 
用 

让 Claude 剪 

把原片给它，说一句就行，比如： 
帮我剪一下这条口播，竖屏。讲错的、重复的剪掉，口气词留着。字幕要中英双语。 
第一次，它会先把环境装好。后面它会听写、定剪哪里、抽图看版式、渲染、自检，再把成片给你。要在画面上出网页，把链接或者截图一起给它。 
自己跑 

K= " $PWD /skills/koubou-video-edit/scripts/koubou.py " python " $K " new films/第一条 原片.mp4 # 建一个片子文件夹 cd films/第一条
python " $K " listen # 听写，列空档。看完写 plan.py 的 KEEP python " $K " cut # 拼起来，复听一遍，对字 python " $K " align # 先写好 lines.txt 和 second.txt，对时间，出 srt python " $K " frames 3 20 1:15 # 抽几帧带坐标格的原片，量脸，填 FACE python " $K " still 2 6.5 14 # 抽几张成片看版式 python " $K " sound # 配乐，混音 python " $K " cover # 封面 python " $K " render 竖屏.mp4 # 渲染 python " $K " check 竖屏.mp4 # 自检 
plan.py 每一项怎么写、怎么量，看 references/plan.md 。配乐怎么写，看 references/music.md 。从头到尾的做法和取舍，看 SKILL.md 。 
限制和已知问题 

系统 ：只在 Ubuntu 24.04、x86_64 上跑过。苹果 M 系列和 ARM Linux 有现成的安装包和下载地址，没有跑过。苹果 Intel 装不上，onnxruntime 这个版本没有给它的包。Windows 不支持。 
语言 ：听写模型是中文的，夹几句英文可以。整条讲英文的没有试过。 
人 ：只管一个人，脸的位置要量一次。人在画面里走动，它不会跟。 
原片 ：HDR 的会提醒，但不会转换，出来颜色发灰，请先转成 SDR。有两条声音的，只用头一条。 
输出 ：固定每秒 30 帧，H.264 加 AAC。剪口没落在整帧上，那一段的声音和画面会差一点，最多半帧，约 17 毫秒。 
长度 ：最长只试过六分钟的成片。配乐和混音整条放在内存里算，六分钟最多用到 1.6 GB，再长会跟着涨。 
快慢 ：两核、没有显卡的机器上，720x1280 的原片，一秒渲 13 帧左右，六分钟的片子要一刻钟。原片是 4K 的，再慢三倍上下。 
听写的时间 ：最多会比真声音晚 0.2 秒。切口紧挨着说话的地方，要自己再看一眼、听一眼。 
配乐 ：速度固定，只有几种写法。好不好听，要人戴上耳机听，Claude 听不见。 
封面 ：抠图在头发边、手边可能有毛刺，要放大看。抠图模型的许可有一处没写清楚，商用之前看 THIRD_PARTY.md 。 
安全 ：plan.py 和 score.py 是会直接执行的 Python。别人给你的，先看一眼再跑。 
隐私 ：脚本装好以后，断网也能跑，素材不会传出去。跑模型用的 onnxruntime，官方包默认会往微软发使用统计，这里的脚本运行时把它关掉了（ ORT_DISABLE_TELEMETRY=1 ）。让 Claude 来剪的时候，它要读听写出来的字、看抽出来的图，这些会发给 Claude。 
版权和肖像 ：放谁的网页、谁的脸，合不合适，要你自己判断。 
卡住了先看这里 

| 看到什么 | 怎么办 |
|---|---|
| pip 说找不到 numpy==2.5.3 或 onnxruntime==1.29.0 | Python 太旧或太新，用 3.12 到 3.14 |
| pip 说 externally-managed-environment | 没进虚拟环境，先 . .venv/bin/activate |
| setup.sh 说缺字体的 Black 粗细 | 还要装 fonts-noto-cjk-extra ，只装 fonts-noto-cjk 不够 |
| 下载断了，或者校验和对不上 | 再跑一次 setup.sh，下好的不会重下 |
| 降噪时打出 Possible clipping detected | 只是提醒，不影响 |
| KEEP 改过了，不让渲染 | 照它说的，把 cut、align、sound 重跑一遍 | 
测过什么 

2026 年 12 月 26 日，Ubuntu 24.04，x86_64，两核，没有显卡，ffmpeg 6.1.1，Python 3.12.3。 
安装 ：在一个什么都没装的 Ubuntu 24.04 里，用普通用户，把上面第 1、第 2 步的命令原样跑了一遍，装好了。 
全套走一遍 ：一条 22.6 秒的合成片，里面有说了两遍的话、夹着杂音的长空档，从听写一直做到成片。16 项核对全部通过：剪完复听一个字不差，没有坏帧、黑场和破音。量口型的那一段，剪口正好在两帧正中间，声音比画面晚 18 毫秒，约半帧。跑的时候，所有文件都没有可执行权限。 
换七种原片 ：普通、横着存带旋转标记、每秒 25 帧、每秒 60 帧、帧率不稳、声音比画面晚 0.2 秒开始、横着拍。全部通过，声音和口型最多差 12 毫秒。 
真人原片 ：只在一个人的一条片子上用过，素材不公开。换个人、换个手机，效果没有保证。 
联网 ：听写、拼人声、配乐、封面这四步，用系统调用跟踪看过，一次都没有往外连。别的几步没有跟踪。 
断网 ：从头走到尾，是在发布前的一个版本上试的，走完了。后来改过的版本没有再断网跑。 
skill 的格式 ：用官方的 skills-ref 校验过，通过。 
测试用的脚本和测试片没有放进仓库。 
没有测过的：Python 3.13 和 3.14（只查过有现成的安装包）；苹果电脑、ARM Linux、Windows；把它上传到 claude.ai，或者放进 Claude Code，再从头用一遍；整条英文的口播；真手机录的 HDR；六分钟以上的成片。 
文件 

README.md
LICENSE MIT，管这个项目自己写的部分
docs/layout.jpg 上面那张图
skills/koubou-video-edit/ skill 本身，单独拿走就能用
SKILL.md 给 Claude 看的：整条怎么走，怎么取舍
LICENSE 和外面那份一样，单独拿走这个文件夹时要带着
THIRD_PARTY.md 用到的第三方：作者、来源和许可
requirements.txt Python 包，版本写死
references/plan.md plan.py 每一项怎么写
references/music.md score.py 怎么写
templates/plan.py 新建片子时抄的模板
templates/score.py
scripts/koubou.py 命令入口
scripts/setup.sh 查系统、下模型和录音
scripts/common.py 读设置、换算时间、取原片的画面
scripts/listen.py 降噪、听写、找空档
scripts/voice.py 拼人声，做响度
scripts/subtitles.py 字幕对时间、排版
scripts/compose.py 画面合成
scripts/render.py 抽图、渲染
scripts/music.py 配乐
scripts/mix.py 混音
scripts/cover.py 封面
scripts/check.py 自检成片 
许可证 

这个项目自己写的部分 ，也就是仓库里的脚本、文档、模板和示例图，用 MIT 许可证 。可以用、改、分发、商用，条件是带上版权行和许可声明。不提供任何担保。 
第三方的部分不归 MIT 管 。运行时要用的程序、Python 包、模型、乐器录音和字体，仓库里一样都没有打包，各按各的许可，作者、来源和限制都列在 THIRD_PARTY.md 。其中三样要留意： 
封面抠图用的 ISNet 权重，没有单独写许可。它的作者自己那套训练集只许非商业使用。能不能商用，没有查到明确的说法。不想装，加 --no-cover 。 
ffmpeg 要用带 GPL 部分的版本。你要是把 ffmpeg 也一起打包分发，那一部分要照 GPL 的条款办。 
SenseVoiceSmall 是可选的，用它要注明出处和作者，保留模型名。 

About 
李尚龙一人公司剪辑秘密首次公开｜竖屏口播视频 AI 剪辑 skill 
Resources 
Readme 
MIT license 
Activity 

Stars 
186 stars 
Watchers 
0 watching 
Forks 
40 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
