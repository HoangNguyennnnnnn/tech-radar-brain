---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/52Lxcloud/luci-theme-lxinwrt
published: "2026-12-31T08:22:13Z"
signal: stars 153
---

# 52Lxcloud/luci-theme-lxinwrt

> Nguồn: https://github.com/52Lxcloud/luci-theme-lxinwrt · 📅 2026-12-31T08:22:13Z

⭐ 153 (repo tạo 2026-12-31) · JavaScript — 极简轻量的 OpenWrt / ImmortalWrt LuCI 主题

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
| docs/ screenshots | docs/ screenshots | docs/ screenshots | | |
| root | root | root | | |
| scripts | scripts | scripts | | |
| src | src | src | | |
| ucode/ template/ themes/ lxinwrt | ucode/ template/ themes/ lxinwrt | ucode/ template/ themes/ lxinwrt | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| LICENSE | LICENSE | LICENSE | | |
| Makefile | Makefile | Makefile | | |
| README.md | README.md | README.md | | |
| package.json | package.json | package.json | | |
| pnpm-lock.yaml | pnpm-lock.yaml | pnpm-lock.yaml | | |
| pnpm-workspace.yaml | pnpm-workspace.yaml | pnpm-workspace.yaml | | |
| vite.config.mjs | vite.config.mjs | vite.config.mjs | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

luci-theme-lxinwrt 

极简轻量的 OpenWrt / ImmortalWrt LuCI 主题 

查看更多预览 
| 浅色模式 | 深色模式 |
|---|---|
| 登录页 | 移动端 | 
特性 

极简轻量 ：零外部依赖与后台进程，全量静态资源约 55 KB（Gzip），加载迅速 
图形化仪表盘 ：内置实时流量、系统资源、网络拓扑、物理网口与在线终端面板 
防火墙可视化 ：nftables 页面支持数据包流向管线、命中流量排行与链规则快速检视 
深浅主题 ：支持浅色 / 深色模式一键切换，视觉干净统一 
响应式适配 ：桌面端侧栏可折叠，移动端自动切换抽屉导航，兼顾手机与平板 
命令面板（ ⌘K ） ：快捷搜索并直达任意菜单页面，重绘原生下拉框、表单与滚动条 
广泛兼容 ：适配 OpenWrt / ImmortalWrt 23.05+ 及常见第三方 LuCI 插件 
安装 

方式一：国内加速安装（推荐） 

sh -c " $( curl -fsSL https://res.lxin.us.ci/lxinwrt/install.sh || wget -qO- https://res.lxin.us.ci/lxinwrt/install.sh ) " 
方式二：GitHub 官方直连安装 

sh -c " $( curl -fsSL https://raw.githubusercontent.com/52Lxcloud/luci-theme-lxinwrt/main/scripts/install.sh || wget -qO- https://raw.githubusercontent.com/52Lxcloud/luci-theme-lxinwrt/main/scripts/install.sh ) " 
在命令末尾追加 _ --activate 可安装后自动启用，追加 _ --uninstall 可卸载，支持通过 MIRROR 或 GH_PROXY 自定义镜像前缀。 
编译进固件 

拉取 dist 分支到固件 package/ 目录，并在 make menuconfig 中勾选 LuCI → Themes → luci-theme-lxinwrt ： 
git clone -b dist https://github.com/52Lxcloud/luci-theme-lxinwrt.git package/luci-theme-lxinwrt 
开发 

需要 Node.js 20+ 与 pnpm： 
pnpm install # 安装依赖 OPENWRT_URL=http://192.168.1.1 pnpm dev # 代理实机 LuCI，实时热更新 pnpm build && pnpm check # 生产构建与完整性校验 ./scripts/deploy.sh --activate 192.168.1.1 # 一键 SSH 部署并启用 
Star History 

About 
极简轻量的 OpenWrt / ImmortalWrt LuCI 主题 
Resources 
Readme 
Apache-2.0 license 
Activity 

Stars 
153 stars 
Watchers 
0 watching 
Forks 
11 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
