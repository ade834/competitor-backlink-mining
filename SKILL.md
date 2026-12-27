---
name: competitor-backlink-mining
description: "反查竞品外链并筛选真实可获得的免费或付费外链机会。用于“帮我查竞品外链”“找免费外链”“查哪些网站给对手做了外链”“查目录站投稿”。不自动外联或购买。"
---

# 竞品外链反查（Competitor Backlink Mining）

## 中文调用方式
直接使用自然中文即可，无须记住英文 Skill 名称：
- 帮我查竞争对手的外链。
- 帮我找免费外链和目录站。
- 查一下哪些网站给这些竞品做了外链，区分免费及收费。

如果还未确定竞品，先询问是否需要筛选竞品；只要求查询时不提交、购买或发布。

## 一句话
找同类竞品官网，用外链工具或公开网页反查「谁链到了他们」；从真实相关的目录和资源页筛选是否有免费申请机会，投稿和实际收录需单独验证。只取优质，剔除劣质——全盘照抄竞品外链会得到劣质外链网络（r/SEO 实证警告）。

## 外链调查路线（A/B 为历史方法；C 于 2026-12-27 实测）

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

### 路线 C：不依赖外链数据库的公开网页反查（2026-12-27 实测）

**何时使用**：用户要求免费方法、专业工具限额/无法访问，或需要补齐目录、推荐页等机会。工具数据库与公开搜索互补；如果用户已限定工具，只用获授权的渠道。公开搜索不是完整外链索引，不得用结果数量冒充外链总量、排名或 DR。

1. **明确输入与范围**：自己的官网及目标页面、市场/语言、产品用途、用户已确认的竞品域名（不擅自替换）。逐个竞品查，先精确域名，后品牌与行业意图。若无付费权限，不要求购买。
2. **精确域名反查**：在 Web 搜索用 `"competitor.com" -site:competitor.com`；再分别加品牌及 `directory`、`product launch`、`alternatives`、`review`、`resources` 、`best [品类]`。例如 `"habitkit.app" -site:habitkit.app "HabitKit" directory app`。检索引擎可能忽略或简化运算符，始终以打开原始网页为准；不依赖已失效的 `link:` 作为反查手段。
3. **同领域反向发现（X 启发，已实测）**：用真实品类而不是泛泛的「free backlinks」来查，如 `"habit tracker" directory "submit" software tools`、`"productivity" "suggest a resource" directory app`。发现目录后用 `site:directory.example ("Competitor A" OR "Competitor B")` 或逐个品牌搜索；逐条打开收录页确认外链。未发现竞品的目录可以放在「独立线索」表，不能冒充竞品反查结果。
4. **交叉去重**：按引荐注册域名（注意公共后缀）合并，保留每个不同来源页、目标 URL、锚文本（若可见）和被链接的竞品列表。优先核实同时链接多个相关竞品的来源，但不以数量取代受众匹配、合法性或编辑质量。镜像、自动统计页及商店聚合数据单独标注，避免重复计成多个机会。多来源发现同一链接不重复计数。
5. **两次核验**：先打开可公开读取的原始来源页，确认可点击链接指向竞品域名或已实测跳转至它（保留跳转区别）；仅有品牌名、域名文字、邮件、锁定链接或搜索摘要的记录为「提及/待核」，不是已验证外链。再查目录官方提交入口、定价、FAQ、审核规则，核实免费上线方式、收费、徽章、地区/资格限制和是否可接受目标子域名。免费注册或 App 本身免费不等于免费收录。
6. **链接属性与费用分开**：能检查原页面实际链接元素时，记录 href、rel（nofollow、ugc、sponsored 或普通链接）和检查日期；网页工具仅提供出站链接而无法读取 rel，就标注「属性未知」。收费按当前用户能获得的方式分类：免费可申请 / 免费+可选付费 / 仅付费 / 编辑推荐或资格审核 / 未知（含须登录方可核实）；注明官方证明，不从现有竞品链接推断竞品曾付钱，也不把免费申请等同保证上线。对于付费或互换性质的链接，不以操纵搜索排名为目的购买或要求传递权重。
7. **可执行交付**：主表同时列免费、付费、待核验，但明确证据级别。字段至少为：引荐域名、竞品及匹配数、来源页 URL、实际目标 URL、链接属性/跳转状态、当前获取方式和费用、官方证据 URL、提交入口/条件、相关性、是否已有自己的链接或已提交、验证日期、建议优先级。优先级先看合法性/相关性/可获得性，再考虑实际链接属性和可核实权重；无数据写未知。列本次覆盖范围、每类计数及阻塞，不承诺穷尽。只查不投，除非用户另行授权。

**X 研究与试验记录（2026-12-27，来源仅作为灵感）**
- [Grant O，目录外链检索流程](https://x.com/2whazzuup/status/2119928802994430416)：提出行业与提交入口组合检索，逐条确认费用、现有链接、合法性。实测有效：`"habit tracker" directory "submit" software tools` 找到 MindScout 与 Productivity Directory，站内交叉核实得到 MindScout 的 [HabitKit](https://mindscout.net/apps/habit-tracker-habitkit)、[Habitica](https://mindscout.net/apps/habitica) 真实官网链接；[投稿入口](https://mindscout.net/submit-project) 可打开，费用未知。[Productivity Directory 的 Habitica](https://productivity.directory/habitica) 真实官网链接已证实，投稿需要登录，价格未知。不要把它们归为已确认免费。
- 精确域名加品牌/目录/替代品检索以五个样本（HabitKit、Habi、HabitBox、Griply、Habitica）实测：发现 [Enlisted → HabitKit](https://enlisted.directory/tools/habitkit)，[规则](https://enlisted.directory/about) 明确登录后免费投稿并人工审核（链接 rel 未取得）；[提交入口](https://app.enlisted.directory/submit)。发现 [WebIndexly → Habitica](https://webindexly.com/site/habitica-habitica-com/)，点击 Visit 经站内跳转到 habitica.com；[提交页](https://webindexly.com/submit/) 明确免费普通投稿并审核，徽章可选，链接属性未知。发现 [Habi](https://www.autism.org.uk/autism-services-directory/habi-free-habit-tracker-focus-timer-screen-time-app)、[Griply](https://www.producthunt.com/products/griply)、[HabitBox](https://kabitapp.com/blog/habitbox-alternative) 的相关真实来源页。反例：[DevWars 的 HabitBox](https://devwars.lol/p/habitbox) 显示官网链接锁定、须认领，因此只记提及，不计已验证外链。所有示例只证明检查当日的发现和公开规则；未注册、未提交、未测试上线，不声称排名收益。
- [Artyom Shimanski](https://x.com/a_shimanski/status/2134213706146078752) 与 [Miracle Nnamdi](https://x.com/Miracle_NNnn/status/2134542953603379356) 均介绍 Bing Webmaster 的外链差距功能（已有路线 B）；本轮访问授权未通过，未重新实测，不将帖子宣称的「所有外链」当成已验证事实。未来在正常授权、登录和验证条件下复测，才更新实测日期。
- X 上的「50 个免费外链」清单只作为候选，不能直接定为免费/dofollow/有效；除非逐条完成核验，不加入已验证目录列表。

组合打法：有权限时用专业工具或 Bing 查样本，再用路线 C 补充与核实；不可访问时直接用路线 C，公开说明覆盖率和缺失指标。用户只要求公开免费反查时，直接用路线 C。

## 流程
1. 选竞品：用户已给定范围则原样使用；未指定时先选同类产品官网 2–4 个，气质/人群越接近越好（例：MAYBII 用 Habitica、Finch）。
2. 查外链来源：选用用户授权的路线；即便 A/B 无法访问，也能用 C 独立发现并核实竞品链接与投稿条件。
3. 筛选（硬门槛，逐个核实）：
   - 真免费：官方规则确认有免费投稿和免费审核上线途径；实际收录需独立确认；「免费入口藏起来推付费」的剔除（例 MicroLaunch）；已全付费的剔除（例 BetaList 2026 年已无免费提交）。
   - dofollow 可查：官方明说或抽查收录页实测；免费档大概率 nofollow 的降级标注，不冒充优质。
   - 非劣质：剔除低质量 AI 目录、明显 SEO 广告站；媒体评测、社区或资源推荐如适合用户可另列编辑机会，不归为可直接复制的免费目录。
   - 徽章条件：要挂徽章/回链才 dofollow 的，记录徽章要求；摘徽章会降级/隐藏的提醒用户长期挂着。徽章是互换链接，数量有上限（见下「徽章上限纪律」），筛选时先数现有徽章数，超上限的要徽章站直接剔除或标注「需先摘一家」。
   - 子域名风险：自有域名下的子域名（如 maybii.ddream.top）个别站可能拒，提交前标注。
4. 排序交付：参照路线 C 的证据字段，优先相关性、可获得性和真实链接，再按有数据的权重与链接属性排序；明确未知项、入口、徽章和排队时长。
5. 提交：此步骤仅在用户明确授权实际投稿时执行。只走免费档，付费/加速/免徽章升级一律拒绝；提交资料统一一份（名称、标语、一句话描述、分类、英文站 URL、定价、联系邮箱、Logo）。竞品栏填真实竞品名，排队靠前。
6. 徽章落地：要挂徽章的站，汇总成一份补丁 MD 给改网页的人：徽章带加链接，rel 只能 noopener、禁 nofollow，静态 HTML，中英文首页都加；官方徽章图片代码优先于文字链（ScrollLaunch 只认官方徽章图，文字链验证不过，2026-12-21 实证）。补丁 MD 必须写明徽章上限纪律：总数上限、只挂首页两页、禁止进全站页脚模板、验收时数徽章总数并抽查其他页面无徽章带。

## 已验证的免费优质目录站（2026-12-21/22，MAYBII 实交）
- Twelve Tools（twelve.tools）：免费 dofollow 已上线验证，挂回链。
- PeerPush：免费 dofollow，不要徽章，排队约 3 个月。
- ScrollLaunch：免费 dofollow，官方徽章图验证，免费排期长。
- Startup Fame：免费，机器人只查根域名首页，徽章必须挂根域名页脚。
- SaaSHub（DR 约 80）：免费收录，验证后 dofollow，不用挂徽章；竞品栏填 3–5 个。
- Fazier（DR 83）：免费 Basic，挂链接/徽章，抽查外链全 dofollow。
- Neeed Directory（DR 77）：免费挂徽章，官方明说验证后 dofollow、立即上线。
- 跳过：TinyLaunch/Tiny Startups（免费 nofollow）、Techbase（付费）、BetaList（已付费化）。

## 徽章上限纪律（2026-12-22 用户定）
- 徽章 = 互换链接。Google 官方链接垃圾政策把「过度互换链接」「低质量目录链接」「页脚/模板里广泛分布的链接」都列为违规模式；这种政策没有公布安全的徽章数量阈值；下面的上限只是内部控制，并不保证符合 Google 政策。不要为了搜索权重进行互换，优先无徽章且有真实传播价值的站。
- **全站徽章上限 5–6 个（硬上限 6）。** MAYBII 现状：已挂 3 个（ScrollLaunch / Twelve Tools / Startup Fame），Fazier + Neeed 加完共 5 个；PeerPush、SaaSHub 不要徽章不占数。
- 徽章带只挂中英文首页两页，禁止进全站页脚模板、禁止出现在其他页面。
- 后面再找外链优先选不要徽章的；要徽章的，除非权重高、真有流量、dofollow 实测过，否则不交。真要加第 7 个，先摘掉一个几个月没带来任何访问的（摘徽章会失去该站收录/dofollow，摘前报用户）。
- 不偷偷给徽章加 nofollow 躲避：对方验证不过会降级。要么接受交换，要么不交这家。

## 纪律
- 不重复提交已交过的站；提交前先查记录。
- 不注册来路不明的站、不付费、不买外链。
- 报告区分「工具直接查到」和「搜索引擎反查核实」，不把推测说成实测。
- 登录/验证码卡住停下报用户，不绕过。

## 结果核验与持续迭代

- 先查提交记录及公开页面，避免重复提交。对每个机会记录来源页、目标网址、相关性、是否免费、徽章要求、提交日期和当前状态。区分待提交、待审核、已上线与已失效。
- 收录后检查实际指向目标的链接，以及 `rel` 是否含 `nofollow`、`ugc` 或 `sponsored`。公开页面和后台可能有缓存，出现不一致时记录时间并复查。普通可跟随链接也不保证搜索引擎收录、传递权重或提高排名。
- 评级是第三方工具的估计，不是 Google 排名分数。记录工具、受查域名、结果和日期。新链接可能暂未被工具发现，不承诺生效时间。
- 优先选择受众相关、真实维护的资源页、社区和目录。评估免费工具、指南和原创经验能否为该页面的读者提供实际价值。按相关性、可获得性和验证结果排序，不以 DR 单独决定优先级。
- 用户请求持续改进时，把有来源或实际回执支持的方法写回此 skill 的 GitHub 仓库。记录验证日期、适用范围和局限。上传前检查差异并保留其他人的变更。执行外联或提交时遵循用户的实际授权。

### 已核实的示例（2026-12-22）

- Neeed 的 MAYBII 产品页验证徽章后，后台提示链接已可跟随。刷新公开页面后，指向官网的链接 `rel="noopener"`。徽章图地址为 `https://neeed.directory/badges/neeed-badge-light.svg`，旧的 `neeed-badge.svg` 当时返回 404。该结果只证明当时此页面的链接属性。
- Fazier 免费发布页面要求英文页面、徽章、三条评论，以及域名 DR 大于 0。Ahrefs 当时对 `maybii.ddream.top` 显示 DR 0。账号的 My Launches 当时为空，未完成徽章验证或发布。检查时以当前平台要求和实际评级为准。
