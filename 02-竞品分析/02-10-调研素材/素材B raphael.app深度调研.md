# 素材B：raphael.app（Raphael AI）深度调研（原始素材）

> 调研日期：2026-12-17｜调研方式：公开信息，未登录、未付费、未上传照片
> 证据等级：[A-官网公示] = 官方页面直接公示；[B-估算：来源+月份] = 第三方流量估算；[C-第三方叙述] = 第三方文章/社区发言，真实性未经官方确认；未查到的写"未查到"
> 本文件为调研原始素材，供 02-10 主文档引用。

**一句话画像**：raphael.app 是一个由中国独立开发者刘小排（Mark Liu）一人起家、靠闲置 A100 GPU 冷启动的"免费无限制 AI 图像生成器"，现已演化为覆盖 32 种语言、图像+视频+工具页矩阵的 AI 聚合站，月访问量第三方估算约 120 万—285 万，它的"老照片修复"是工具页矩阵中较新的一页，走生成式修复路线（Seedream 5.0 Flash），并非其核心竞争力，而是其 SEO 工具矩阵的延伸。

## 一、工具矩阵全清单

### 1.1 工具集合页结构

工具总入口为 `https://raphael.app/tools` 与 `https://raphael.app/image-tools`（两者为同一页面，canonical 指向 /image-tools），页面顶部有 5 个 Tab：**Image tools / Image effects / Video tools / Video templates / Agent skills**（Effects 与 Video 部分内容为客户端渲染，未能在静态抓取中展开）[A-官网公示]。导航栏另出现 **"Create → AI Agent（NEW）"** 入口 [A-官网公示]。

图像工具按 4 个分组展示 [A-官网公示]：

**Editing（编辑）**：
- Image Editor（页脚链接 `/ai-image-editor`）— 用文字描述改图
- Local edit — 局部编辑
- Erase objects — 擦除物体
- Edit text — 编辑图片中文字
- Layer separation — 图层分离（/tools 页新增，image-tools 旧列表中没有）
- Image Expand（`/image-expand`）— 扩图
- AI SVG Generator — AI 矢量图生成（新增）
- AI GIF Generator — AI GIF 生成（新增）
- AI Infographics — AI 信息图（新增）
- Remove Background People — 智能移除背景中人物（新增）
- AI Room Design — AI 室内设计（新增）
- AI Watermark Remover — AI 去水印

**Background（背景）**：
- Remove Background（`/remove-background`）— 一键去背景

**Enhance（增强）——与我们赛道最直接相关的分组**：
- Image Upscaler（`/image-upscaler`）— 图像放大
- AI Old Photo Restoration（`/tools/ai-old-photo-restoration`）— 老照片修复

**E-commerce（电商）**：
- AI Product Photography（`/tools/ai-product-photography`）— 上传产品图 + 9 种预设场景出商业图
- AI Clothes Changer — AI 换装
- Matching Group Outfits — 多人穿搭匹配（新增）
- AI Pose Generator — AI 姿势生成（新增）

**相关工具（老照片修复页 "Related image tools" 内链）**：Photo to Sketch（照片转素描）[A-官网公示]

**页脚完整工具清单**（AI Image 栏）：AI Image Generator、Text to Image、Image to Image、Image Editor、Image Expand、Remove Background、Image Upscaler、AI Clothes Changer、**AI Headshot Generator**、AI Watermark Remover、Image Templates；AI Video 栏：AI Video Generator、Text to Video、Image to Video、Video Editor、**Video Upscaler**、Video templates [A-官网公示]

### 1.2 照片修复/增强类工具页（与我们赛道直接相关）

| 工具 | URL | 承诺功能 | 积分消耗 |
|---|---|---|---|
| **AI Old Photo Restoration** | https://raphael.app/tools/ai-old-photo-restoration | 清理划痕、灰尘、褪色；可选上色；保人脸 | 页面按钮显示 **106**（疑似 106 积分/次，见第二部分） |
| **Image Upscaler** | https://raphael.app/image-upscaler | 2×/4× 放大，最高输出 4096×4096（4K），保持长宽比不裁剪，支持"Portraits & old photos"场景 | **2× = 3 credits，4× = 6 credits** [A-官网公示] |
| Image Editor | https://raphael.app/ai-image-editor | 文字描述改图（含修复类操作） | 未公示 |
| Video Upscaler | 页脚入口 | 视频放大 | 未查到详情页 |

**关键发现**：raphael.app **没有**独立的 "photo enhance / unblur / sharpen（去模糊）" 工具页——搜索 "raphael.app unblur photo enhance sharpen tool" 未返回任何 raphael.app 专属页面，其增强能力全部归口在 Image Upscaler 和通用 Image Editor 两个页面里。它与 SupPixel 的"垂直照片修复/增强"定位形成对照：只把老照片修复当作工具矩阵的一页，没有做深。[C-第三方：基于搜索结果的缺失推断]

## 二、老照片修复工具页细节（https://raphael.app/tools/ai-old-photo-restoration）

### 2.1 修复哪些损伤类型

页面明确承诺处理：**划痕（scratches）、灰尘（dust spots）、折痕（folds）、褪色（fading）、相纸磨损（paper wear）、曝光不均（uneven exposure）** [A-官网公示]。

页面给出 4 组 before/after 实拍对比案例（图片托管在 cdn.raphael.app，标注为 "actual restoration result"）[A-官网公示]：
1. **清理老肖像中的划痕**（黑白肖像：灰尘、细小划痕、相纸磨损）
2. **改善褪色彩照**（褪色色调与表面细节）
3. **修复家庭合照并上色**（修复 + 可选上色）
4. **恢复老街景细节**（建筑、车辆、自行车周围的划痕与褪色）

### 2.2 是否支持上色

支持。修复模式（Restoration mode）提供两种选择 [A-官网公示]：
- 默认"保留原有黑白/彩色处理"
- 可选 "Restore and colorize"（修复并上色）

且对上色做了非常谨慎的诚实披露："Colorization produces plausible colors, not proof of the original clothing, skin tones or surroundings"（上色是合理推测，不是历史真实颜色的证明）[A-官网公示]。

### 2.3 是否强调"保真/不改变人物"

**强调，但用了业内罕见的诚实措辞**。FAQ "Will it keep the same faces?" 原文 [A-官网公示]：

> "The instructions ask to preserve each person's identity, age and expression. **AI may still alter details, especially where damage covers a face**, so compare the output carefully."

（生成指令会要求保留每个人的身份、年龄和表情，但 AI 仍可能改变细节，尤其当破损覆盖面部时，请仔细对照原图。）

页面甚至在街景案例中主动提示用户 "Review the output for altered architectural details"（核查建筑细节是否被改变）。另一条 FAQ 明确说明"**完全缺失的人脸或大面积撕裂无法可靠找回**，模型补出的细节不能当作真实记录"[A-官网公示]。这种"生成式修复有风险"的免责式文案，与 Remini/MyHeritage 等传统修复产品强调"保真还原"的文案形成鲜明差异——因为它底层确实是生成式模型。

### 2.4 背后用什么模型

页面明示：**Model: Seedream 5.0 Flash**（字节跳动 Seedream 图像生成模型的 Flash 轻量变体）[A-官网公示]。即：**生成式修复（把原图作为参考图喂给文生图/图生图模型重新生成）**，不是传统 CV 修复管线。配合上文 FAQ 对 AI 编造细节的免责声明，可以确认其产品本质。

### 2.5 积分消耗/是否免费

- 工具页生成按钮渲染文本为 "**Generate106**"（中文版为"**生成106**"），结合页面 FAQ "The button shows the credit cost before generation"（生成按钮会提前显示积分费用）与 AI Models 页 "Nano Banana 2 Lite ... for 11 credits" 的标价格式，**强烈暗示一次老照片修复消耗 106 积分** [A-官网公示，数字以官方按钮为准，登录后才能最终验证]
- 参照系：Image Upscaler 2× 仅 3 积分、Nano Banana 2 Lite 11 积分。若 106 积分属实，老照片修复是**全站单价最高的图像操作之一**，且免费用户每日积分（morphed.app 2026 年 4 月实测约 10 个 fast credits/天）根本覆盖不了一次修复 [C-第三方：morphed.app 评测，2026-04 验证]——**实际是"页面可免费用、修复必付费"的强付费点**。
- 对比之下 Image Upscaler（3/6 积分）免费用户每日积分即可负担。这暗示其定价逻辑：修复被定位为高价值情感场景，愿付溢价。

### 2.6 SEO 页面结构（该页是全部工具页的模板）

标准结构 [A-官网公示]：H1 关键词标题（"Restore Old Photos with AI"）→ 工具主体（上传区+模式选择+模型名+计价按钮）→ 4 组 before/after 案例图 → "How to restore an old photo" 3 步教程 → 6 大卖点 → 6 条 FAQ（含长尾问答，如"黑白照片修复后还是黑白的吗""上色后的颜色就是历史上的真实颜色吗"）→ Related tools 内链（高清放大/图片编辑/扩图/照片转素描）→ 页尾 CTA（"让珍贵的老照片更清楚"）。中文版（/zh/tools/ai-old-photo-restoration）本地化质量高，非机翻腔，独立 title："AI 老照片修复：去划痕、改善褪色与可选上色"。

## 三、定价（https://raphael.app/pricing）

### 3.1 促销

页头横幅：**"Christmas Special · Save 50% on annual plans + unlimited Seedream, MiniMax H3 generation"**，倒计时显示 "Ends in 9d 11:50:57"（按 2026-12-17 读取推算，约 2026-12-27 结束）[A-官网公示]。同款促销横幅也出现在工具页顶部。

### 3.2 付费档（年付标价，月付原价更高）

| 档位 | 促销价（年付） | 原价（月付） | 积分/月 | 产能 | 并发 | 备注 |
|---|---|---|---|---|---|---|
| **Pro** | **$10/月**（$120/年） | $20/月 | 2,000 | 最多 2,000 fast images + 200 basic videos | 图/视频各 2 | Seedream 3.5 无限；Seedream 3.5 Pro、MiniMax H3 系不含 |
| **Ultimate**（推荐） | **$20/月**（$240/年） | $40/月 | 5,000 | 最多 5,000 fast images + 500 basic videos | 各 3 | + Seedream 3.5 Pro 无限 |
| **Max** | **$40/月**（$480/年） | $80/月 | 10,000 | 最多 10,000 fast images + 1,000 basic videos | 各 4 | + MiniMax H3 Turbo、MiniMax H3 无限 |

三档共同权益：Priority queue（优先队列）、**No watermarks（无水印）**、Batch processing with AI tools（工具批量处理）、Full privacy（私密模式）[A-官网公示]。

另有 **Credit Packs（积分包）** 选项卡与 **Enterprise**（发邮件 support@raphael.app 洽谈）[A-官网公示]。

付费档还展示各模型折扣：MiniMax -70%、GPT -50%、Seedream -40%、Seedance -35%、Gemini/Nano/Veo/Kling/Grok/Wan 未标折扣 [A-官网公示]。

### 3.3 免费档

- **免登录可用**：官网首页与 FAQ 强调 "100% Free · No Login Required · Unlimited"，但 FAQ 同时披露真实规则为："signed-in users get truly unlimited free generations **in the basic mode (without Fast Mode)** — you only wait briefly in a short queue. Use your free daily credits to skip the queue or unlock higher-resolution models" [A-官网公示]——即"无限"仅指登录后的基础模型慢速队列，高级模型靠每日积分
- **水印**：定价页原文 "Free images include a watermark. Upgrade for clean outputs, faster generation, and commercial use."（免费图带水印）[A-官网公示]
- **分辨率**：免费基础模型约 8 秒出图，登录后每日积分可解锁最高 2K 分辨率模型 [A-官网公示]；第三方实测免费上限 1024px [C-第三方：morphed.app，2026-04 验证]
- **免费积分额度**：官网未公示具体数字；morphed.app 2026 年 4 月实测约 **10 fast credits/天** [C-第三方：morphed.app]；免费账户每天最多 **10 个免费视频** [A-官网公示：/ai-video-generator 页]
- **商用权**：免费用户仅限个人非商业用途，付费订阅者才有商用权 [A-官网公示：Terms + Pricing FAQ]

### 3.4 积分单价参照系

- Nano Banana 2 Lite：11 credits [A-官网公示：/ai-models]
- Image Upscaler：2× = 3 credits，4× = 6 credits（失败按张独立退款）[A-官网公示]
- 老照片修复：按钮显示 106（见 2.5）
- 换算：Ultimate 档（5,000 credits/$20）下若修复确为 106 积分/次，**单次修复约 $0.42，约可修 47 张/月**

### 3.5 其他关键条款

- **无公共 API**："No, we don't have a public API at the moment but will be offering one in the near future."（但第三方 apis.io 已自建了它的非官方 API 文档页）[A-官网公示 + C-第三方]
- 数字商品原则上不退款；可直接取消续订；可能涨价（FAQ 原文 "Probably..."），买年付锁定价格 [A-官网公示]

## 四、公司背景

### 4.1 运营方与创始人

- **运营方**：官方表述为"**独立开发者** Xiaopai 'Mark' Liu（刘小排）"，无公司注册名公示。Terms of Service（最后更新 2026-04-21）未披露任何公司实体/注册地址，联系方式仅 support@raphael.app；页面 meta 中 twitter:creator 为 **@bourneliu66** [A-官网公示：/about、/terms]
- **创始人 X 账号**：@bourneliu66，公开营造（build in public）[A-官网公示]
- **命名由来**：以文艺复兴三杰之一的拉斐尔（Raffaello Sanzio, 1483–1520）命名，"希望每个人都能把脑子里的画面变成成品" [A-官网公示：/about]

### 4.2 起源故事（官方口径）

官方 About 页"Our story"四步曲 [A-官网公示]：
1. **2025 年 1 月上线**，当时是全球首个"免费、免登录、无生成上限"的 AI 图像生成器——底气是创始人"恰好有一批闲置的 NVIDIA A100 GPU"
2. 因为是第一个，AI 创作者和科技媒体迅速自发传播，"口碑就是我们的冷启动"
3. 用量增长后无法全部免费，但免费生成从未消失（免登录可试 + 免费账户无限基础质量图 + 每日免费视频）
4. 自有+租用 GPU 昈贵，加入商业化：Veo、Kling、Nano Banana Pro 等高级模型消耗积分，"这些收入维持 Raphael AI 运转、也维持免费层免费"

**时间线备注**：官方 About 与 Indie Hackers 产品页均写 2025 年 1 月启动，但创始人在 Indie Hackers 的首发帖为 2025 年 4 月（"introduce Raphael - probably the world's first completely free, unlimited, no-login-required AI image generator powered by Flux.1-DEV"），morphed.app 评测也记载 "launched in April 2025"——1 月/4 月之差可能是内部启动与公开发布之别 [A-官网公示 + C-第三方：Indie Hackers、morphed.app]

### 4.3 技术演化

- **2025 年 4 月**：自优化的 **Flux.1-Dev** 管线跑在闲置 A100 上；创始人在 Indie Hackers 称"目前只付电费"——免费的经济基础是**过剩 GPU 产能而非融资** [C-第三方：morphed.app 转述创始人 Indie Hackers 帖]
- **2026 年（当前）**：营销口径变为"智能多模型路由"，聚合 Nano Banana 家族（Gemini）、GPT Image（OpenAI）、Seedream（字节）、以及视频侧 Seedance、Veo、Kling（快手）、MiniMax Hailuo、Wan（阿里）、Grok [A-官网公示：/about、/ai-models]。Terms 原文："Raphael is an independent product and interface layer built around in-house systems and third-party model providers; **unless explicitly stated otherwise, Raphael is not affiliated with or endorsed by the underlying model providers**."（独立产品与界面层，不隶属于底层模型厂商）[A-官网公示：/terms]
- 技术栈：Next.js + Cloudflare CDN + Cloudflare Web Analytics（Indie Hackers 于 2026-11-14 检测）[C-第三方：Indie Hackers]

### 4.4 团队与收入线索（均非官方财务披露）

- Indie Hackers 产品页：**自报 $10k/mo**（2025 年 4 月自报）、Founders: 1、员工数 1 人起家 [C-第三方：Indie Hackers 自报数据]
- Indie Hackers 产品发起账号为 **yukiji0701（Yuki Ji）**，devhunt.org 收录页 maker 也为 "Yuki Ji @YukiJi_34d"（2026-10-11）——与官方创始人"刘小排"是否同一人/团队成员未查到说明 [C-第三方：未查到]
- 中文即刻（账号"刘小排"）发言："Raphael AI 是我创业后发布的第一款产品，从 0 起步，到**超过 100 万月活**" [C-第三方：即刻，约 2025 年发布]
- 第三方中文自媒体称其"年入接近 1000 万""上线第一个月日均收入 600$"目前在北京做一个叫 SCAI 的创业孵化器 [C-第三方：中文自媒体文章，未经证实]
- morphed.app 评测（2026-04）引用官方口径："约 **300 万用户**、每分钟生成约 **1,530 张图**" [C-第三方：morphed.app 转述官方]

### 4.5 官方打假声明（对第七部分重要）

About 页专设"The only official website"一节 [A-官网公示]：

> "Raphael AI is available only at https://raphael.app. **Websites, apps or accounts that use the Raphael AI name on any other domain are not run by us and are not affiliated with us.**"

并附三条承诺：永不为基础生成收费、永不要求注册后才能开始、从不发送要求验证/升级的垃圾邮件。

## 五、流量规模（多来源估算，均非官方披露）

| 来源 | 数据月份 | 月访问量 | 关键指标 | 备注 |
|---|---|---|---|---|
| **Semrush** 公开总览页（页面更新 2026-11-11） | 2026-10 | **2.09M** | 平均停留 **14:42**；环比 9 月 **+12.63%**；美国排名 #28,829 | 来源构成：**Direct 45.33%、google.com 26.01%** |
| **Semrush** 竞品页（页面更新 2026-12-11） | 2026-11 | **2.85M** | 全球排名 **#18,931**；US #21,202；**Authority Score 42**；Pages/Visit 2.5；**Bounce 56.98%** | 最接近竞品：ezmaker.ai（2.78M）、flatai.org（247.6K） |
| **MRRTrack** 详情页（更新 2026-09-01） | 约 2026-08 | **1.2M**（-2.9% MoM） | 平均时长 3m40s；US #41,225 | US 14.6%（168k）、DE 7.8%（89k）、FR 6.1%（70k） |
| MRRTrack 搜索摘要 | 未注明 | 2.3M | — | 与其详情页 1.2M 不一致，照录存疑 |
| morphed.app 转述官方 | 2026-04 | — | "约 300 万用户，1,530 图/分钟" | 官方口径，非第三方监测 |
| 即刻创始人发言 | 约 2025 | — | "超过 100 万月活" | 官方口径 |

**地区分布**：Semrush 判定核心受众 **United States > Japan > France** [B-估算：Semrush，2026-10]；MRRTrack 判定 **US 14.6% > DE 7.8% > FR 6.1%** [B-估算：MRRTrack，2026-09]。两工具一致指向美欧为主要市场，德法占比可观（与官网 32 语言含大量欧洲小语种一致）。

**渠道结构** [B-估算：Semrush，2026-10]：
- Direct 45.33% + Google 26.01% ≈ 71%：**品牌直接访问是第一大来源**，说明其流量一半靠"回访/口碑/品牌词"，不是纯 SEO 驱动
- 有机搜索流量环比 -3.69%（10 月）
- **AI 渠道引荐**：ChatGPT 2K visits、creen.ai 696、Gemini 602（绝对量小，但已进入 AI 回答生态）
- 离开去向：google.com、waffo.ai

**外链规模** [B-估算：Semrush，2026-10]：反链总数 **905.47K**（环比 -3.36%），referring domains **2.3K**（环比 +18.45%）——外链域名增长快而快照微降，处于持续获链期。

**增长曲线** [B-估算：Indie Hackers 引 Google Chrome 流量排名]：2025-01 至 2025-11 全部 Top 500k；**2025-12 首次进入 Top 100k**；2026-01 至 06 维持 Top 100k；2026-07 至 09 回落 Top 500k；**2026-10 重回 Top 100k**。即上线约 11 个月进入十万名内，2026 年中有过一次下滑后回升。

**结论**：各工具口径在 **1.2M—2.85M/月** 区间，全部为估算且相互差异明显（Semrush 用 clickstream 外推、MRRTrack 数据源不同）。综合 10 月 +12.63% 与 11 月 2.85M 的 Semrush 数据，当前月访问量大概率在 **250 万上下量级、且处于上行通道**。

## 六、增长 / SEO 打法

### 6.1 多语言站群（程序化 SEO 基建）

- **32 种语言**（og:locale:alternate 共 31 个 + 英文主站）：zh、zh-Hant、ja、ko、de、fr、it、es、pt、hi、ar、bn、id、ms、th、he、ru、ur、tr、vi、fa、mr、ta、pl、te、ne、da、fi、nl、no、sv [A-官网公示：各页 metadata]
- 覆盖大量**南亚/东南亚/中东小语种**（印地、孟加拉、马拉地、泰米尔、泰卢固、尼泊尔、乌尔都、波斯、印尼、马来、泰、越、土）——与美欧主力受众互补，用于截获新兴市场长尾
- 技术上规范：每个语言路径（如 /zh/tools/ai-old-photo-restoration）独立 canonical、完整 hreflang alternate 列表、界面与内容全量本地化（中文版文案非机翻腔，含本地化关键词如"AI 老照片修复"）[A-官网公示]

### 6.2 工具页矩阵 = 程序化落地页工厂

每个工具一个 SEO 落地页，统一模板（详见 2.6 节）：关键词 H1 → 案例图（before/after）→ 教程 → 午点 → FAQ → 内链。工具页 URL 模式有两套：老牌页在根路径（/image-upscaler、/ai-image-editor、/image-to-video），新工具在 /tools/ 剌缀下（/tools/ai-old-photo-restoration、/tools/ai-product-photography）[A-官网公示]。

**内容页延伸**：/prompts/ 提示词模板库（如 raphael.app/prompts/web-ui-summary-click-interaction-gif-prompt）、按模型组织的提示词内容页（/gpt-image-2-6-prompts/infographics，含 zh-Hant 版本 8 个案例）——用"模型名 + prompts"截获模型相关搜索流量并导流到生成器 [A-官网公示：页面标题与内容]。

**模型导购页**：/ai-models 列全部模型，每个模型卡是独立 SEO 入口 [A-官网公示]。

### 6.3 第三方收录与背链

**AI 工具目录**（均可公开访问）[C-第三方：各目录页]：
- devhunt.org/tool/raphael-ai（2026-10-11 收录，标注 maker Yuki Ji）
- productwatch.io/products/raphael
- ailistingo.com/directory/raphael-ai（目录提交服务）
- refto.one（AI & Generative Tools 目录）
- mcpservers.org/servers/raphael-app（MCP 服务器目录）
- webcatalog.io/en/apps/raphael-ai（桌面应用封装目录）
- pollo.ai/im/raphael-ai（竞品对比页）
- apis.io/providers/raphael-ai（非官方 API 文档页）
- **hkmu.edu.hk/oetools/raphaelai**——香港都会大学 OET 工具推荐页收录，稀有 .edu 背链 [C-第三方]

**"best free AI image generator" 榜单文章**收录（截获品类词流量）[C-第三方]：morphed.app/blog/best-free-ai-image-generators、whichoneisreal.com/compare/best-free-ai-image、zsky.ai/blog/free-ai-image-generator-no-credits-2026、vmake.ai、content24.ai/blog/raphael-ai、Facebook "AI for unlimited image generation" 问答页（与 Perchance AI 并列提及）。

### 6.4 社交媒体与 KOL

- **官方自营阵地薄弱**：未查到官方 YouTube/TikTok/Instagram/小红书账号。创始人主要在 **X @bourneliu66** build in public [A-官网公示：/about 明示"follow @bourneliu66 on X"]
- **中文渠道**：创始人个人在**即刻**（账号"刘小排"）与 **V2EX** 发帖推广 [C-第三方：中文社区]
- **增长引擎是第三方 KOL 自发传播**：MRRTrack 追踪到 **12 个 YouTube 创作者视频**链接到 raphael.app，合计 **174.9k 观看** [B-估算：MRRTrack]；单条最大的为**泰语教程**"Raphael AI สร้างภาพฟรี 100%"（ครูยู ดูแล YouTube 频道，458k 订阅，117.9k views，2025-01-27）——与 Semrush 显示日本/东南亚受众呼应；另有繁中频道 AI老爸（16.9k 订阅）教程、多条英文评测视频；Instagram 上有营销号以 "Comment 'AI' and I'll DM you the link" 话术推广 [C-第三方：各社媒]
- Meta 投放：MRRTrack 监测 **0 条活跃 Meta 广告** [B-估算：MRRTrack]——付费投放不是其增长手段
- **冷启动方法论**（官方口径）：靠"全球首个免费无限制"的定位声明 + 首发帖（Indie Hackers/X）触发科技媒体与 AI 创作者自来水 [A-官网公示 + C-第三方]

**打法小结**：免费钩子 → 品牌口碑/Direct 流量（45%）→ 32 语言 × 工具页/内容页矩阵承接 Google 流量（26%）→ 高价值操作（修复 106 积分、Pro 模型）收费变现。几乎不买量，靠产品自传播与 SEO。

## 七、仿冒/相似域名站（raphaelai.org 与 raphaelai.app）

### 7.1 官方关系定论

raphael.app 官方明确声明 raphael.app 是**唯一官方网站**，其他任何使用 Raphael AI 名字的域名"不是我们运营、与我们无关联" [A-官网公示：/about]。**因此 raphaelai.org 和 raphaelai.app 是不同运营方的仿冒/蹭品牌站点**。

### 7.2 raphaelai.org（危害较大的仿冒站）

- **形态**：Nuxt 前端，自称 "Raphael AI - Free Unlimited **Nano Banana** AI Image Generator & Photo Editor"，主打 Nano Banana 生成+编辑，声称"无水印下载"、上传 4 参考图、**自称 2M+ 月活用户、50M+ 已生成图片、4.9 评分**（无法验证的自我标榜）[C-第三方：raphaelai.org 首页]
- 语言：英文 + zh/ja/hi/zh-TW 四个 alternate，本地化远不如官方的 32 语言
- **流量** [B-估算：Semrush]：
  - **2025-10：592.06K visits**（全球 #77,005；US #75,123；平均停留 06:55；受众 US 15.77% / India 14.61% / Germany 8.09% / Brazil 5.87% / Pakistan 4.23%）——一度达到官方站约 1/4 的体量
  - **2026-10：62.46K visits**（US 排名跌至 #280,734）——**一年内流量下跌约 90%**，萎缩成边缘站
- 两个站点的混淆已公开化：YouTube 存在专门对比视频 "Raphael.app vs RaphaelAI.org"（@AIWithTechZnap，688 views）[C-第三方]
- **品牌混淆已波及第三方媒体**：ottermind.ai 2026-11-11 发布的"Raphael AI Review"所描述的产品（Nano Banana 驱动、无定价页、无积分、512px 输出、无水印、匿名首试即遇配额墙）与 raphael.app 官网实况（有定价页/积分/水印/2K-4K）完全不符，而与 raphaelai.org 的特征吻合——**该评测站大概率把仿冒站当成了 Raphael AI 本体** [C-第三方：ottermind.ai 评测与官网实况交叉比对推断]

### 7.3 raphaelai.app（边缘仿冒站）

- **形态**：WordPress 7.1.1 站（首发 2025-03-07），自称 FLUX 模型、无水印、免费无限制，页面带明显 SEO 农场特征（页脚 "Partner" 友链区：Equestrian Wholesale、Custom Flag、Lovevoice AI、Gigapixel AI 等）[C-第三方：raphaelai.app 首页]
- **流量** [B-估算：SimilarWeb，2026-11]：**仅 1.7K visits/月**，全球排名 **#7,438,837**，平均停留 00:59——基本无实质流量
- 其泰语等多语言页面存在，但影响力可忽略

### 7.4 对 SupPixel 的含义（供竞品文档引用）

仿冒站本身不构成竞争威胁（一个 62K/月且持续下滑、一个 1.7K/月），但它们揭示了两件事：其一，"Raphael AI"品牌搜索流量存在被截胡的历史（raphaelai.org 2025 年 10 月曾做到 59 万/月），官方被迫在 About 页公开打假；其二，免费 AI 工具名称高度同质，第三方评测都难以分辨——做垂直站时应尽早注册品牌防御域名并强化"官方网站"信号。

## 附：数据缺口与未查到项

1. **免费每日积分的官方精确数字**——官网未公示，仅有第三方 2026-04 实测约 10/天的记录 [C-第三方]
2. **老照片修复"106"是否确为 106 积分**——页面按钮渲染"Generate106/生成106"，与 FAQ"按钮显示积分费用"的表述互相印证，但未登录验证，报告按"疑似 106 积分"处理 [A-官网公示+待验证]
3. **运营公司注册名/注册地**——官网 Terms/Privacy 均未披露，公开搜索未查到（未查到）
4. **MRR/收入官方数据**——无官方披露；仅 Indie Hackers 2025-04 自报 $10k/mo 与中文自媒体"年入近 1000 万"之说，均为不可验证的自述/传闻
5. **SimilarWeb 对 raphael.app 的估算**——网页被反爬拦截无法直接读取，未查到；MRRTrack 数据源疑似 SimilarWeb（其国别分布格式一致），故 1.2M 数字可视为 SimilarWeb 系估算的近似 [B-估算]
6. **Image effects / Video tools Tab 的完整工具列表**——客户端渲染未能静态抓取（未查到）
7. **Indie Hackers 发起人 yukiji0701（Yuki Ji）与创始人刘小排的关系**——未查到公开说明

**主要来源 URL 清单**：
- 官网：raphael.app（首页）、/image-tools、/tools、/tools/ai-old-photo-restoration、/zh/tools/ai-old-photo-restoration、/image-upscaler、/pricing、/about、/terms、/ai-models、/ai-video-generator、/ai-image-editor
- 流量估算：semrush.com/website/raphael.app/overview/（2026-11-11 更新，10 月数据）、semrush.com/website/raphael.app/competitors（2026-12-11 更新，11 月数据）、semrush.com/website/raphaelai.org/overview/、similarweb.com/website/raphaelai.app、mrrtrack.com/saas/raphael.app
- 第三方：morphed.app/blog/raphael-ai-image-generator（2026-04-14）、ottermind.ai/blog/raphael-ai-review（2026-11-11）、indiehackers.com/product/raphael-ai、devhunt.org/tool/raphael-ai、content24.ai/blog/raphael-ai、hkmu.edu.hk/oetools/raphaelai、即刻/V2EX 中文社区讨论
