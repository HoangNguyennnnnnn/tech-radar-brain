---
confidence: low
created: 2026-12-31
published: '2026-12-24T02:22:39Z'
signal: stars 1001
source: https://github.com/perfree/deskglaze
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# perfree/deskglaze

> Nguồn: https://github.com/perfree/deskglaze · 📅 2026-12-24T02:22:39Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
447 Commits 
447 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .cargo | .cargo | .cargo | | |
| .github | .github | .github | | |
| assets | assets | assets | | |
| data | data | data | | |
| dist | dist | dist | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| lang | lang | lang | | |
| sdk | sdk | sdk | | |
| src | src | src | | |
| tests | tests | tests | | |
| tools | tools | tools | | |
| .coderabbit.yaml | .coderabbit.yaml | .coderabbit.yaml | | |
| .gitignore | .gitignore | .gitignore | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| LICENSE | LICENSE | LICENSE | | |
| README.en.md | README.en.md | README.en.md | | |
| README.md | README.md | README.md | | |
| build.rs | build.rs | build.rs | | |
| release.conf | release.conf | release.conf | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

DeskGlaze 为 Windows 10 / 11 提供轻量、开源的 Dock 和顶栏，可与系统任务栏共存。 
下载最新版 · 国内镜像 · 官网 · 两分钟演示 · 使用指南 · English 

轻量常驻 采用 Rust 和 Win32 原生开发，日常内存占用约 15–50 MB ，连续预览窗口或播放动画时可能更高。 
独立运行 DeskGlaze 不替换或结束 explorer.exe ，也不向它注入代码。若隐藏了系统任务栏，退出时会恢复原来的状态。 
自定义桌面 可在每块屏幕上分别开关 Dock 和顶栏。预览 14 种布局 和 23 套风格 。 
快速启动 把应用和文件夹拖进 Dock，用名称、拼音或首字母搜索应用。 
管理窗口 悬停查看缩略图，拖动预览卡片就能跨屏移动窗口或贴边分屏。 
按需扩展 在 插件中心 安装灵动岛、桌面小组件、网速监视或图标包。 

快速上手 

在 Windows 11 或 Windows 10 22H2 上，推荐使用以 setup.exe 结尾的安装包，兼容 x64 和 ARM64。便携版按架构选择 x64.zip 或 arm64.zip ，完整解压后运行 deskglaze.exe 。 
首次启动保留系统任务栏。引导中默认勾选「登录时自动启动」「允许控制管理员窗口」和「用 Dock 样式显示通知」，确认前可单独取消。 
右键 Dock 或顶栏空白处打开「DeskGlaze 设置」，按 Ctrl+F 搜索选项。退出时选择「退出并恢复系统任务栏」。 
任务栏未恢复时，双击程序目录中的 恢复系统任务栏.cmd ，或在该目录的 PowerShell 中运行 .\deskglaze.exe --restore 。 
隐私与联网 

无需注册。Dock、应用搜索和窗口切换都可以离线使用。 
本地数据 配置、日志和应用启动统计保存在 %APPDATA%\DeskGlaze\ 。应用搜索会记住你的选择，不保存搜索词原文。 
注册表 DeskGlaze 不修改 Windows 的默认桌面外壳设置（ Winlogon\Shell ）。 
窗口与通知 退出时可能在本机临时目录缓存窗口缩略图。关闭「Dock → 行为与交互 → 悬停显示窗口预览」会清除缓存。读取系统通知需要 Windows 授权，通知正文仅在内存中处理。 
联网功能 默认自动检查更新，可在「系统 → 更新」关闭。插件市场、天气和在线歌词会访问相应服务。WebDAV 备份需手动上传。请只安装可信来源的插件。 
查看数据存储、权限和关闭方法 · 反馈问题 
开发 

源码构建 · 插件开发手册 · 插件示例 · TypeScript 类型 
贡献者 

感谢每一位为 DeskGlaze 提交代码、完善文档和反馈问题的朋友。 查看全部贡献者 

致谢与许可 

设计参考了 MacDock、glassbar、WiMac、AetherShell、ManagedShell 和 RetroBar 的公开思路，未复制其代码。演示使用 WhiteSur 图标包。 
本项目链接并认可 LINUX DO 社区。 
MIT © perfree 

About 
DeskGlaze 琉璃桌面 · 为 Windows 10/11 添加可定制的 Dock 和顶栏，支持灵动岛、桌面小组件、主题和插件，可保留系统任务栏。 | A customizable Dock and top bar for Windows 10/11, built with Rust and Win32. 
deskglaze.perfree.org.cn 
Topics 
app-launcher desktop-customization desktop-widgets dock dynamic-island plugin-system rust taskbar top-bar win32 windows windows-10 windows-11 
Resources 
Readme 
MIT license 
Activity 

Stars 
1.0k stars 
Watchers 
0 watching 
Forks 
90 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages