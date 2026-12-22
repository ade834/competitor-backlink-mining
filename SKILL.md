---
name: competitor-backlink-mining
description: 反查竞争对手外链找免费优质外链。Use when 用户说查竞品外链、找免费外链、目录站提交、backlink gap、competitor backlinks，或给来 r/SEO 类截图要求研究外链打法时。
---

# 竞品外链反查（Competitor Backlink Mining）

## 一句话
找同类竞品官网，用外链工具查「谁链到了他们」；链到竞品的站里，能免费注册/提交的目录站和资源页，你也交一份，拿到同样的外链。只取优质，剔除劣质——全盘照抄竞品外链会得到劣质外链网络（r/SEO 实证警告）。

## 两条免费路线（2026-12-22 实测核实）

### 路线 A：Ahrefs 免费外链检查器（不用注册）
- 入口：ahrefs.com/backlink-checker，查任意网站，不用账号。
- 显示竞品最强的一批外链（约 100 条，官方口径不一，以实际打开为准），带 DR、锚文本、dofollow/nofollow 标记。
- 限制：无导出、无筛选、看不到长尾。Ahrefs 免费账号只能查自己验证过的站；查竞品全量要付费（Starter $29/月起），不买。
- 它是交互式工具，文本抓取跑不了查询，必须用浏览器实际输入域名查。

### 路线 B：Bing 网站管理员工具（完全免费，需登录+验证自己的站）
- Bing Webmaster Tools 免费，Microsoft/Google/Facebook 账号登录。
- 必须先添加并验证自己的网站（从 Google Search Console 导入最快，也可 meta 标签/文件/DNS）。
- 验证后：Backlinks →「Backlinks To Any Site」，一次对比自己的站和最多 2 个竞品，竞品不用验证；勾「只看不链到我站的域名」= 外链差距列表。
- 限制：基于每个站最强 500 个引荐域名、只展示前 10；官方明说抽样不是全量；新站数据约 48 小时后出；不显示 dofollow/nofollow。

组合打法：Ahrefs 免费版先扫竞品最强外链，Bing 做差距对比补第二批，搜索引擎反查（搜竞品名 + directory/alternatives）核实收录页。

## 流程
1. 选竞品：同类产品官网 2–4 个，气质/人群越接近越好（例：MAYBII 用 Habitica、Finch）。
2. 查外链来源：路线 A 扫最强一批；路线 B 做差距对比；搜索引擎反查核实。
3. 筛选（硬门槛，逐个核实）：
   - 真免费：免费档能提交并上线；「免费入口藏起来推付费」的剔除（例 MicroLaunch）；已全付费的剔除（例 BetaList 2026 年已无免费提交）。
   - dofollow 可查：官方明说或抽查收录页实测；免费档大概率 nofollow 的降级标注，不冒充优质。
   - 非劣质：剔除低质量 AI 目录、社交站、明显 SEO 广告站、媒体评测文（不可注册获取）。
   - 徽章条件：要挂徽章/回链才 dofollow 的，记录徽章要求；摘徽章会降级/隐藏的提醒用户长期挂着。
   - 子域名风险：自有域名下的子域名（如 maybii.ddream.top）个别站可能拒，提交前标注。
4. 排序交付：按权重（DR）+ dofollow 确定性排序，带提交入口链接、是否挂徽章、排队时长。
5. 提交：只走免费档，付费/加速/免徽章升级一律拒绝；提交资料统一一份（名称、标语、一句话描述、分类、英文站 URL、定价、联系邮箱、Logo）。竞品栏填真实竞品名，排队靠前。
6. 徽章落地：要挂徽章的站，汇总成一份补丁 MD 给改网页的人：徽章带加链接，rel 只能 noopener、禁 nofollow，静态 HTML，中英文首页都加；官方徽章图片代码优先于文字链（ScrollLaunch 只认官方徽章图，文字链验证不过，2026-12-21 实证）。

## 已验证的免费优质目录站（2026-12-21/22，MAYBII 实交）
- Twelve Tools（twelve.tools）：免费 dofollow 已上线验证，挂回链。
- PeerPush：免费 dofollow，不要徽章，排队约 3 个月。
- ScrollLaunch：免费 dofollow，官方徽章图验证，免费排期长。
- Startup Fame：免费，机器人只查根域名首页，徽章必须挂根域名页脚。
- SaaSHub（DR 约 80）：免费收录，验证后 dofollow，不用挂徽章；竞品栏填 3–5 个。
- Fazier（DR 83）：免费 Basic，挂链接/徽章，抽查外链全 dofollow。
- Neeed Directory（DR 77）：免费挂徽章，官方明说验证后 dofollow、立即上线。
- 跳过：TinyLaunch/Tiny Startups（免费 nofollow）、Techbase（付费）、BetaList（已付费化）。

## 纪律
- 不重复提交已交过的站；提交前先查记录。
- 不注册来路不明的站、不付费、不买外链。
- 报告区分「工具直接查到」和「搜索引擎反查核实」，不把推测说成实测。
- 登录/验证码卡住停下报用户，不绕过。
