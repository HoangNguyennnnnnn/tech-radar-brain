---
type: rss-capture
created: 2026-10-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/dimthink/PriceAI
---

# dimthink/PriceAI

> Nguồn: https://github.com/dimthink/PriceAI

AI 订阅卡网渠道比价工具：聚合100+卡网渠道包含 ChatGPT、Claude、Gemini、Grok 等多渠道报价，展示有货最低价、库存状态和原站购买链接。 
 https://priceai.cc 
 
 PriceAI - AI 低价卡网订阅与中转 API 比价雷达 
 以卡网订阅和中转 API 为核心，以官方订阅和官方 API 为价格基准。 
 聚合 200+ AI 订阅卡网、发卡站和低价会员渠道，比较 ChatGPT Plus / Pro / Team、Claude Pro、Gemini、Grok、DeepSeek API、Qwen API、Kimi API 和 API 中转站的价格、来源、库存、倍率与风险边界。 
 
 在线访问 · 核心模块 · 适合谁 · 痛点 · 为什么做 · 怎么解决 · 模型检测服务 · 快速开始 · 公开文档 · 贡献 · 支持与合作 · License 
 
 核心模块 
 PriceAI 不再只是一个卡网订阅比价页，而是围绕“AI 能力怎么来”的购买前决策入口。 
 模块 解决的问题 入口 
 官方订阅 对比 ChatGPT Plus / Pro / Team、Claude Pro、Gemini Advanced、Grok 等 AI 官方订阅价格、App Store / Google Play 地区价和人民币估算价 官方订阅 
 卡网订阅 聚合 200+ AI 订阅卡网、发卡站和低价会员渠道，覆盖链动小铺、独角数卡、Kami / 卡密类自动发货等常见卡网形态，比较代充、成品号、卡密、CDK、邮箱和低价会员的有货报价 卡网订阅 
 官方 API 横向比较 DeepSeek API、Qwen API、Kimi API、GLM API、免费 API、Token Plan 和 OpenAI-compatible API 入口 官方 API 
 中转 API 对比 API 中转站、API Gateway、GPT / Claude / Gemini 中转 API 的充值系数、模型倍率、综合倍率和稳定性 中转 API 
 API 中转模型检测 输入中转接口、模型名和临时 Key，生成协议、能力、来源线路、计费和性能证据报告 模型检测 
 可以把它理解成几类搜索心智： 
 AI 比价雷达 
 AI 低价卡网 / AI 卡网低价订阅 
 AI 官方地区订阅 / 官方订阅地区价查询 
 中转 API 比价雷达 
 适合谁 
 正在购买 ChatGPT Plus / Pro / Team、Claude Pro、Gemini Advanced、Grok 等 AI 订阅的人。 
 你想先看 AI 官方订阅地区价、App Store / Google Play 地区价、卡网低价、代充、成品号、卡密或 CDK 的差异，再决定走哪条路径。 
 想比较 AI 卡网低价订阅渠道的人。 
 你可能已经看到多个卡网、发卡站、链动小铺、独角数卡、Kami / 卡密类自动发货站、Telegram 群或二手平台报价，但不知道哪个有货、哪个价格真实、哪个交付方式风险更高。 
 需要接入模型 API 的开发者。 
 你想比较 DeepSeek API、Qwen API、Kimi API、GLM API、官方 API、免费 API、Token Plan 和 OpenAI-compatible API 的价格、限制和可用入口。 
 正在选择 API 中转站或 API Gateway 的用户。 
 你需要比较 GPT、Claude、Gemini、DeepSeek 等模型在不同中转站里的充值系数、模型倍率、综合倍率、稳定性和来源披露。 
 长期使用多个 AI 产品、想控制成本的人。 
 ChatGPT、Claude、Gemini、Grok、Cursor、Codex、OpenCode、模型 API 和中转 API 叠加起来会变成长期成本，PriceAI 可以作为购买前的成本雷达。 
 解决的痛点 
 AI 订阅价格不透明 ：AI 官方地区订阅、官网正价、App Store 地区价、Google Play 地区价、学生资格、设备权益、代充价、成品号价、卡密价经常混在一起。 
 卡网渠道太分散 ：200+ AI 订阅卡网、发卡站、链动小铺、独角数卡、Kami / 卡密类渠道、Telegram 群、闲鱼和个人渠道里都有报价，手动比较很耗时间。 
 商品命名混乱 ： ChatGPT Plus 代充 、 Plus 成品号 、 ChatGPT Team 邀请 、 Claude Pro 会员 、 Gemini Pro 低价 可能不是同一种交付方式。 
 库存和更新时间不可靠 ：低价不代表现在能买，过期报价、缺货报价和隐藏报价不应该参与最低价判断。 
 官方 API 和模型 API 难横向比较 ：DeepSeek、Qwen、Kimi、GLM、MiniMax 等模型 API 的免费额度、Token Plan、价格单位和限制口径不统一。 
 API 中转站信息不透明 ：充值系数、模型倍率、综合倍率、上游来源、稳定性、监测数据和 AFF / 赞助关系需要分开展示。 
 风险边界容易被包装掉 ：PriceAI 不把第三方渠道包装成官方渠道，也不把商业合作伪装成自然推荐。 
 为什么做 PriceAI 
 AI 产品的价格已经不再只有“去官网订阅”一种答案。 
 同一个 ChatGPT Plus、Claude Pro、Gemini Pro，可能同时存在官网正价、App Store 地区价、学生或设备权益价、代充价、成品号价、卡密价和第三方渠道价。开发者接入 API 时，也会面对官方 API、免费额度、模型路由、Coding Plan、Token Plan 和中转 API 等不同路径。 
 问题是，这些信息通常分散在官网文档、App Store 页面、卡网、Telegram 群、闲鱼、公开价格页和中转站后台里。用户很难快速判断：哪个价格是官方基准，哪个是真有货低价，哪个只是过期报价，哪个渠道需要额外承担售后、账号或模型真实性风险。 
 PriceAI 想把这件事变成一个清楚的购买前参考工具：把分散信息整理成一个可搜索、可比较、可核验的 AI 获取成本雷达。 
 PriceAI 怎么解决 
 PriceAI 不卖货、不收款、不替任何渠道担保。它更像一个购买前决策工具： 
 分清价格来源 ：官方订阅、第三方卡网、官方 API 和中转 API 不混成同一种风险。 
 整理标准对象 ：把混乱的商品标题、模型名称和站点资料整理成标准商品、标准模型和标准站点。 
 展示可核验信息 ：保留来源、原始标题、价格、库存、倍率、更新时间和原站链接。 
 有货最低价优先 ：缺货、隐藏、未审核或异常报价不参与外层最低价。 
 保留风险边界 ：中转 API 展示倍率、可用性、来源披露和风险标签，不包装成官方 API。 
 支持社区补充 ：用户和站长可以提交渠道、站点资料和反馈，经过审核后进入公开列表。 
 公开来源 / 用户提交 / 站点资料
 -> 采集、导入或人工审核
 -> 标准商品、标准模型、标准站点归类
 -> 展示价格、库存、倍率、来源和更新时间
 -> 用户回到原站核验并自行决策 当前能力 
 AI 官方订阅地区价 ：整理公开地区价格、人民币估算、来源链接和更新时间。 
 卡网订阅比价 ：覆盖 200+ AI 订阅卡网、发卡站和低价会员渠道，按 ChatGPT、Claude、Gemini、Grok、邮箱、API/CDK、工具账号等整理多渠道报价。 
 官方 API ：整理官方 API、模型路由、免费/测试额度、Token Plan、价格和限制。 
 中转 API 价格榜 ：展示第三方中转站的充值系数、模型倍率、综合倍率、近 7 日可用性和来源渠道。 
 API 中转模型检测 ：通过独立检测服务生成中转 API 的协议、能力、来源线路、计费和性能证据报告。 
 指南内容 ：解释官方订阅、地区价、卡网渠道、交付方式和风险边界。 
 提交与反馈 ：支持用户提交新渠道、API 模型来源、中转站资料和问题反馈。 
 后台管理 ：用于来源审核、试采集、分类调整、报价隐藏、采集日志和站点资料维护。 
 当前线上版本： https://priceai.cc 
 模型检测服务 
 PriceAI 的 API 中转模型检测入口在 https://priceai.cc/api-transit/detector 。检测执行层独立维护在 physics-dimension/priceai-detector-service ，主站通过 NEXT_PUBLIC_TRANSIT_DETECTOR_API_BASE_URL 调用它。 
 这个检测服务 fork 自 canarybyte/veridrop ，继续采用 AGPL-3.0-or-later，并保留上游项目标识和归属说明。PriceAI 主仓负责入口、站点上下文和报告展示；独立服务负责接收临时 Key、运行 Claude / OpenAI / OpenAI Responses / Gemini 兼容协议探针、生成报告 JSON 和可分享报告页。 
 检测报告是用于辅助判断接口协议、模型能力、来源线路和计费口径的证据链，不代表 PriceAI 对任何中转站或商家做担保。 
 不做什么 
 PriceAI 当前不做交易闭环，不收款，不做担保，也不承诺任何渠道的售后或长期可用性。 
 PriceAI 也不会把商业合作伪装成客观排名。广告、赞助或 AFF 关系应单独披露，不能直接改变客观排序、最低价计算和风险提示。 
 用户指南 
 AI 订阅卡网渠道靠谱吗？ 
 为什么同一个 AI 订阅价格差这么多？ 
 ChatGPT 有哪些获取方式？ 
 API 中转站是什么？ 
 FAQ 
 PriceAI 是卖 AI 订阅或 API 的吗？ 
 不是。PriceAI 不卖货、不收款、不参与交易，只整理公开或审核通过的价格、来源、库存、倍率、更新时间和原站链接。 
 为什么要把官方订阅、卡网订阅、官方 API 和中转 API 分开？ 
 因为它们的价格来源、风险边界和核验方式完全不同。官方订阅适合作为价格基准，卡网订阅适合看低价现货和交付方式，官方 API 适合看文档、额度和限制，中转 API 则必须额外关注倍率、稳定性和上游披露。 
 PriceAI 会担保渠道靠谱吗？ 
 不会。PriceAI 只帮助你看到更多可核验信息。真正购买前仍需要回到原平台确认商品描述、最终价格、售后规则、退款条件和风险。 
 GitHub 仓库和 priceai.cc 是什么关系？ 
 GitHub 仓库是 PriceAI 的源码开放和公开说明入口， priceai.cc 是官方线上比价工具。 
 快速开始 
 npm install
npm run dev 默认访问： 
 前台： http://localhost:3000 
 后台： http://localhost:3000/admin 
 未配置 Supabase 时，前台会使用内置演示数据。完整环境变量见 配置说明 。 
 常用命令 
 npm run dev
npm run build
npm run lint
npm run deploy:production -- --check
npm run deploy:production
npm run collect:prices -- --all --post
npm run collect:prices -- --source aisou-pro --post
npm run collect:browser -- --url https://example.com/ --password your-admin-password --post 公开文档 
 公开文档索引 
 项目架构 
 配置说明 
 部署说明 
 采集器贡献 
 数据策略 
 API 中转站收录说明 
 公开素材 
 数据与内容授权 
 品牌与商标政策 
 模型检测服务仓库 
 内部规划、审计、增长方案、运营复盘和 Agent 工作流文件不随公开仓库发布。 
 Star 趋势 
 Roadmap 
 把 README 展示图升级为新的四模块总览图。 
 提高采集稳定性，减少失败来源，完善最近确认时间展示。 
 优化官方订阅、卡网订阅、官方 API 和中转 API 的交叉解释。 
 补充更清晰的交付方式、套餐差异、倍率口径和风险提示。 
 完善用户提交、站长提交、反馈审核和公开披露闭环。 
 持续迭代独立模型检测服务，扩展协议检测、能力评测和报告归属能力。 
 贡献 
 欢迎通过 Issue 或 Pull Request 提交非商业改进： 
 新渠道采集器 
 价格解析修复 
 商品或模型分类规则优化 
 API 中转站公开资料补充 
 UI/交互改进 
 公开文档补充 
 开始前建议先阅读 CONTRIBUTING.md 。涉及验证码、登录墙、WAF 或敏感凭据的站点，不应通过绕过限制的方式采集。 
 商务合作与支持 
 PriceAI 会长期维护官方订阅、卡网订阅、官方 API 和中转 API 的价格信息，也会持续补充渠道、指南、风险说明和公开数据口径。 
 如果你觉得这个项目有帮助，可以通过以下方式支持： 
 给仓库点一个 Star，帮助更多人发现 PriceAI。 
 打开 支持 PriceAI ，或直接通过 爱发电 / Ko-fi 支持日常维护。 
 在 Issue 或 PR 里补充渠道、报价口径、模型价格和文档修正。 
 加入 Telegram / QQ 群反馈问题、提交线索或参与讨论。 
 赞赏、赞助或商务合作不会影响 PriceAI 的客观排序、最低价计算、风险提示或渠道展示规则。 
 如果你是 AI 周边服务、开发者工具、API Gateway、中转 API、云服务、网络检测、支付或账号安全相关服务方，可以通过 Telegram 联系商务合作 。 
 商务合作会明确标注为广告、赞助、AFF 或合作关系，不会伪装成自然推荐，也不会直接改变客观排序。 
 License 
 PriceAI 采用 源码开放策略 ，不是无限制商业开源授权。 
 允许： 
 学习、研究和代码阅读。 
 个人自用和本地部署。 
 内部非商业使用。 
 提交 Issue、PR 和改进建议。 
 未经书面授权，不允许： 
 将 PriceAI 或修改版作为公开网站 / SaaS 对外运营。 
 在部署版本中接入广告、AFF、赞助位、付费导流或其他商业变现。 
 运营与 PriceAI 定位相同或高度相似的比价、导航、数据聚合服务。 
 使用 PriceAI 名称、Logo、截图、线上数据、渠道数据、价格快照或指南内容做商业服务。 
 商业部署、品牌合作、赞助位、认证收录、数据合作或其他授权需求，请通过 Telegram 联系商务合作 。 
 PriceAI 名称、Logo、域名、视觉品牌、线上生产数据、渠道数据、价格快照、指南内容、截图和公开素材不随源码一起授权。阅读、Fork 或本地二次开发时，请同时阅读 数据与内容授权 和 品牌与商标政策 ；未经书面授权，不要公开部署、展示或运营会让用户误认为是官方 PriceAI 的服务。
