# 02-10 聚合工具站竞争调研：raphael.app 及同类

更新：2026-12-17｜触发：raphael.app 这类"免费 AI 生成 + 工具页矩阵"聚合站，也在截获照片修复/增强需求，且规模不小。
阶段：专项调研一轮完成。与 02-7/02-8 的任务型垂直站初筛池互补——**聚合站是"平台型"竞争，此前只有 Krea、Fotor 以个案身份出现在 02-8 参照里，raphael/ezmaker/flatai/SeaArt 系本轮首次纳入**。

**调研口径：**全部公开信息，未登录、未付款、未上传照片。证据等级：[A-官网公示]=官网页面原文；[B-估算：来源+月份]=第三方流量/价格估算，非真实到达量；[C-第三方叙述]=第三方文章/社区发言，未经官方确认；未查到的写"未查到"。三份原始素材全文见本目录下 [02-10-调研素材/](<02-10-调研素材/>)：

- [素材A 大平台AI套件照片修复工具页.md](<02-10-调研素材/素材A 大平台AI套件照片修复工具页.md>)：Canva、Picsart、Adobe Firefly、Freepik/Magnific、Fotor、jpgHD
- [素材B raphael.app深度调研.md](<02-10-调研素材/素材B raphael.app深度调研.md>)：raphael.app 全量深挖 + raphaelai.org/.app 仿冒站
- [素材C 同类免费生成聚合站调研.md](<02-10-调研素材/素材C 同类免费生成聚合站调研.md>)：flatai、ezmaker、SeaArt、Getimg、Krea、a1.art、morphed、pexo

---

## 〇、对我们的结论

**1. 用户在原假设里说的"聚合站会形成竞争"成立，而且是三圈层结构，不是一个对手。**
- **圈层一：独立聚合站**（raphael.app、ezmaker.ai、SeaArt、Krea 等）：以免费生成为钩子，用工具页矩阵程序化截获"restore/enhance/unblur/colorize"任务词。其中 ezmaker.ai 的修复工具页全家桶与 Krea 的 Enhance 一级功能对我们威胁最直接。
- **圈层二：大平台 AI 套件**（Canva、Adobe Firefly、Picsart、Freepik/Magnific）：域名权重压制搜索结果（canva.com 约 929M、adobe.com 约 360M 月访问，均为 [B-估算：Similarweb，2026-11]），修复页普遍做得薄，但"薄页+强域名"就足以常驻 SERP 前十。
- **圈层三：中型平台里做得最深的**（Fotor）和**纯垂直参照**（jpgHD）：它们才是垂直深度上的真正对标物。

**2. 聚合站和大平台的修复，技术路线清一色是"生成式重绘"，页面话术已经自曝风险——这是我们的信任叙事空位。**
raphael.app 老照片修复页明示用 Seedream 5.0 Flash（生成式），FAQ 原文承认"AI 仍可能改变细节，尤其当破损覆盖面部时，请仔细对照原图" [A-官网公示]；getimg.ai 写"照片由你的扫描件重新生成，输出前请核对眼睛、字迹" [A-官网公示]；Krea 自述"生成新细节" [A-官网公示]。**除 Adobe（强调 facial features 完整性）和 flatai（署名 CodeFormer、强调 identity-safe）外，"严格保真/不改变亲人容貌"在整个竞争场是叙事空白。**这与 02-7 中 PhotoRestore.io 的身份保护做法相互印证，是我们自研修复模型的天然卖点。

**3. "免费修复"流量口已经三强割据，但 getimg 退出免费层留出了空位。**
ezmaker（免注册、宣称无水印）、Krea（免费免注册到 2048px）、SeaArt（150 stamina/日）把"free photo restoration"类搜索意图瓜分；getimg.ai 2026 年砍掉免费层（$15/月起）[A-官网公示]——"免费高质量修复"的搜索位出现了可以承接的缺口。同时警惕：Canva 免费版直接开放修复（第三方 app 承载）、Firefly 每日免费生成，免费锚点在持续下压。

**4. SEO 上不与巨头和矩阵正面对撞，打三段长尾。**主词（photo restoration 等）已被大平台薄页+聚合站矩阵占满；可打的是：损伤类型长尾（water damaged photo restoration、silvering）、场景长尾（genealogy photo restoration、memorial photo）、语区厚内容长尾（Picsart 34 语言但内容薄、聚合站多语言普遍机翻级，厚内容可穿透）。这与 02-9 的结论一致：先验证质量与转化，再做场景内容。

**5. 定价上用"一次性按张付费"错位竞争，但要防免费锚点。**大平台把修复锁进 $8.99-45/月订阅；聚合站用积分制（raphael 修复疑似 106 积分/次，是其放大器的 35 倍价格）；jpgHD 用一次性充值包（$0.067-0.10/张）。修复是低频一次性需求——**免费档放"核心修复+水印/低清下载"，付费点放高清/放大/批量**，是 Fotor/jpgHD/PhotoRestore.io 已验证的结构（商业效果仍按 02-9 口径视为待验证，不当成功公式）。

**6. 品牌防御教训：raphaelai.org 曾蹭到 59 万月访问。**[B-估算：Semrush，2025-10] 592.06K visits，一年后跌至 62.46K（2026-10）；官方被迫在 About 页公开打假，连第三方评测站都把仿冒站当成本体写过评测 [C-第三方]。**我们上站前应注册品牌防御域名，并在站内强化"唯一官方网站"信号。**

---

## 一、三圈层总图

| 圈层 | 对象 | 月访问（估算口径） | 免费钩子 | 修复功能形态 | 技术路线 | 对我威胁 |
|---|---|---|---|---|---|---|
| 独立聚合站 | **ezmaker.ai** | 未查到（Semrush 判定为 raphael.app 最近竞品） | 免注册、宣称无水印、隐性日额度 | **修复工具页全家桶**（restoration/enhancer/upscaler/unblur/colorizer/watermark remover） | 生成式重绘（creativity 滑杆） | ★★★★★ |
| 独立聚合站 | **Krea.ai** | 4.9M [B：Similarweb，2026-11]；累计融资 $83M（02-8 已核验） | 免费免注册至 2048px，100 units/日 | **Enhance 为一级导航功能**（放大至 22K+生成补细节），含 colorize/unblur 任务页 | 生成式补全 + 自研模型 | ★★★★★ |
| 独立聚合站 | **SeaArt.ai** | 12.4-21.7M [B：Similarweb/Semrush/ExplodingTopics，2026-10/11] | 150 stamina/日（需登录） | 修复是 100+ 功能之一，三层 URL 工具页（/features/、/ai-tools/、/app/） | 生成式补全 | ★★★★ |
| 独立聚合站 | **raphael.app** | 2.09-2.85M [B：Semrush，2026-10/11] | 免登录生成、登录后基础模式无限 | 老照片修复是工具矩阵一页（Seedream 5.0 Flash） | 生成式重绘 | ★★★ |
| 独立聚合站 | **flatai.org** | 247.6K [B：Semrush，2026-11] | 免注册、免费档带广告 | AI Face Restoration 独立页（**CodeFormer**）、上色、增强放大页 | **专用修复模型（全场唯一署名者）** | ★★★ |
| 独立聚合站 | morphed.app | 未查到 | 无免费试用 | 修复页 + 榜单博客矩阵（Remini alternatives 等） | 生成式聚合 | ★★★ |
| 独立聚合站 | **getimg.ai** | 未查到（Similarweb 类目排名 #3228） | **已无免费层**（2026 改版） | 4K 修复任务页做得精致（仅修复/修复+上色双选项） | 生成式重绘（页面自述） | ★★☆ |
| 独立聚合站 | a1.art | 约 2.2M [B：Semrush/ExplodingTopics，2026-10] | 免费 credits + 每日赠送 | old photo restoration 页实为滤镜玩法页 | 未公开 | ★★ |
| 大平台套件 | **Canva** | 929.1M [B：Similarweb，2026-11] | 免费版可用（第三方 app 承载） | features 薄页（4 条 FAQ）+ Apps Marketplace | 第三方 app，评测指"锐化而非移除" | ★★★★（SEO 压制） |
| 大平台套件 | **Adobe Firefly** | 360.5M [B：Similarweb，2026-11] | 每日免费生成 | **双页布局**夹击 SERP；叙事最全（商业安全、面部完整性、上下文感知） | 生成式（Gemini 3 等伙伴模型）；输出封顶 2000×2000 | ★★★★（SEO 压制+叙事强） |
| 大平台套件 | **Picsart** | 15.4M [B：Similarweb，2026-11] | 免费仅低清保存 | Enhancer 子页，工具链第一环；**34 语言 hreflang**；FAQ 仅 1 条 | 营销话术，无技术描述 | ★★★ |
| 大平台套件 | **Freepik→Magnific** | 口径分歧（Semrush 7.8M 至官方历史口径 158M） | 每日 2 张 2K | **无修复专项页**，Upscaler(16×/10K)+Enhancer+Retouch 组合承接 | Magnific 模式公开卖"生成自由度"（与保真诉求相反） | ★★★ |
| 中型平台 | **Fotor** | 5.5M [B：Similarweb，2026-11] | 赠积分预览，Standard 档锁 Pro+ | **修复页全场最厚**：10+ FAQ、合影逐脸、纪念逝者/系谱场景、翻拍教程 | 深度学习（通用表述）；诚实披露能力边界 | ★★★★★（对标物） |
| 垂直参照 | **jpgHD** | 未查到 | 5 张通用增强，刮擦修复不免费 | 纯垂直：修复+上色+放大+负片转正片（全场独有）+照片驱动；队列任务制 | 专用超分/修复栈（未点名） | ★★（参照物） |

---

## 二、raphael.app 深析（触发本轮的对象）

详细证据见 [素材B](<02-10-调研素材/素材B raphael.app深度调研.md>)。这里只放影响决策的事实。

**画像：**中国独立开发者刘小排（Mark Liu，X 账号 @bourneliu66）一人起家，2025 年 1-4 月上线，靠闲置 A100 GPU 承诺"免费、免登录、无生成上限"冷启动 [A-官网公示 /about]。现聚合 Nano Banana 2/Pro、GPT Image 2、Seedream 5.0、Qwen-Image 及 Seedance/Veo/Kling 等视频模型，32 种语言 [A-官网公示]。

**规模：**Semrush 估算 2026-10 为 2.09M（环比 +12.63%）、2026-11 为 2.85M；MRRTrack 约 1.2M（2026-08）——各工具口径在 1.2M-2.85M 之间，均非官方披露。核心受众 **美国>日本>法国**；Direct 45.33%+Google 26.01%，**品牌直接访问是第一大来源，不靠投放**（MRRTrack 监测 0 条活跃 Meta 广告）。[B-估算]

**与我们赛道的交叠：**
- 它有 [AI Old Photo Restoration](https://raphael.app/tools/ai-old-photo-restoration)（处理划痕/灰尘/折痕/褪色，可选上色）和 [Image Upscaler](https://raphael.app/image-upscaler)（2×/4×，4096×4096，2×=3 积分、4×=6 积分）[A-官网公示]；
- **没有** photo enhance/unblur/sharpen 独立页——增强归口在放大器和通用编辑器里 [C：搜索结果缺失推断]；
- 修复用 **Seedream 5.0 Flash 生成式重绘**，生成按钮显示疑似 **106 积分/次**（对比：放大 2× 只要 3 积分）——修复被定价为全站最贵的情感场景操作之一，免费日额度（第三方实测约 10 credits/日）覆盖不了，实际是"页面免费、修复必付费" [A-官网公示+待验证]；
- 修复页 FAQ 用罕见的诚实措辞承认"AI 仍可能改变细节，尤其当破损覆盖面部"，上色也声明"是合理推测，不是历史真实颜色的证明" [A-官网公示]。

**可学的打法（不为规模背书，按 02-9 纪律，页面做法≠已跑通的增长）：**
1. **工具页统一模板**：关键词 H1 → 上传工具 → 4 组 before/after 实拍 → 3 步教程 → 卖点 → 6 条 FAQ → Related tools 内链。低成本程序化扩展到 32 语言（中文版非机翻腔，title 独立写"AI 老照片修复：去划痕、改善褪色与可选上色"）。
2. **诚实披露写进 FAQ**：它把生成式修复的风险写成 FAQ，反而规避了"AI 换脸亲人"的差评雷区——这种话术我们做得会更实（专用修复模型确实更保真）。
3. **计价透明**："生成按钮提前显示积分费用"，付费前无歧义。
4. **高价值操作高定价**：修复（106 积分）vs 放大（3 积分）的定价差，说明市场对"情感场景"的付费意愿显著高于"技术场景"——我们的定价分层可参照。

**仿冒站教训（raphaelai.org / raphaelai.app）：**官方 About 页公开声明 raphael.app 是唯一官网。raphaelai.org 2025-10 曾做到 592.06K visits/月（约为官方站当时体量的 1/4），2026-10 已跌至 62.46K；raphaelai.app 仅 1.7K/月 [B-估算：Semrush/Similarweb]。不构成竞争威胁，但揭示免费 AI 工具的品牌截胡风险真实存在——**我们上站时同步注册防御域名，并像它一样在 About 页写明唯一官方域名。**

---

## 三、威胁排序的理由

### 3.1 独立聚合站内排序（详细证据见素材C）

1. **ezmaker.ai（★★★★★）**：修复工具页全家桶 + "免注册/免费/无水印/批量修相册"最激进钩子 + 卫星站群（ezenhancer.ai、ezremove.ai 分摊关键词，前端代码含 `GoogleLogin_pixnova` 组件，疑似与 PixNova 共用代码 [A：代码线索]）。无订阅、一次性 Credit Packs（$15/500 起永不过期），支付通道是 Telegram Stars/USDT/礼品卡，无信用卡 [A-官网公示]——**用户群偏灰色市场，信任感差（Trustpilot 3/5，6 条评价）**。威胁在关键词覆盖广度，弱在品牌与信任，我们以"可核查的专业性与正规支付/隐私政策"对打。
2. **Krea.ai（★★★★★）**：Enhance 是一级功能（22K 放大+生成补细节），/apps/enhance/* 任务页直接参与 enhancer/upscaler/unblur/colorize 词竞争，4.9-5.5M/月+11 语言，且 footer 直接放"Ask ChatGPT/Claude about Krea"做 AI 搜索优化 [A-官网公示]。**它是质量标杆型威胁——用户对比修复效果时的默认参照物。**
3. **SeaArt.ai（★★★★）**：12-22M/月流量碾压+15 语言+三层工具页矩阵+150 stamina/日。但修复需登录、只是 100+ 功能之一、产品重心在社区生成——**单点深度可被垂直站超越**。
4. **flatai.org（★★★）**：流量小（247.6K/月）但**打法最值得抄**——工具页 URL 直接堆意图词（`/ai-face-restoration-for-damaged-photos-free-no-signup`），且是全场唯一公开署名 CodeFormer、讲 identity-safe 的站 [A-官网公示]。它证明了"专用修复模型+保真话术+免注册试用"这条路的页面写法。
5. **morphed.app（★★★）**：修复页+榜单博客在主动抢词（《10 Best Remini Alternatives》自称"restoration/colorization/upscaling 一个池子"），但付费墙前移、无免费试用。
6. **getimg.ai（★★☆）**：4K 修复页最精致（仅修复/修复+上色双选项、内容配套全），但 2026 年砍掉免费层后主动让出"免费修复"流量位。
7. **a1.art（★★）**：约 2.2M/月+16 语言，但 old photo restoration 页实为"和周杰伦合影"类滤镜玩法页，专业修复人群不是它的用户 [A-官网公示]。
8. **pexo.ai（★）**：视频向，无照片修复工具页，不同向。

### 3.2 大平台（详细证据见素材A）

- **SEO 压制是结构性事实**：canva.com 929M/月、adobe.com 360M/月，用 4-5 条 FAQ 的薄页就常驻 "photo restoration / restore old photos" 前十（本轮多组搜索验证 [C-SERP观察]）；Adobe 更用双页布局占两个坑位、Picsart 用 34 语言铺语区。
- **但产品深度普遍留白**：Canva 修复是 marketplace 第三方 app（评测指"锐化而非移除"）；Picsart FAQ 只有 1 条；**Freepik/Magnific 干脆没有修复专项页**，且其 Magnific Creative 模式公开把"改变原图"当卖点——与修复人群"忠实还原"的核心诉求相反；Adobe 叙事最强但输出封顶 2000×2000 且本质是生成式重建。
- **两个需要同步团队的事实**：① **Freepik 已更名 Magnific**（官方页自称 2026-04-28 把平台名给了 Magnific [A-官网公示]；注意 02-8 曾把"Freepik 更名日期"列为原文明确错误，两处口径需在复核时以 magnific.com/freepik 为准对齐）；② 02-2 调研过的 Magnific（放大器）如今即整个平台，其"高潜客户群"结论（创意专业人士、电商等）迁移到新语境仍可用。
- **Fotor 是中型平台里把修复做深的样本**（也是 02-8 参照之一）：10+ 条实战 FAQ、合影逐脸恢复、纪念逝者/系谱/打印场景矩阵、翻拍五步教程、诚实披露修不了的情况、24 小时删图隐私承诺。**我们的修复页深度对标对象不是 Canva，是 Fotor；要超越的信任细节是 Fotor 没做的样张可复现验证。**
- **jpgHD 是垂直定价参照**：免费档只给通用增强（刮擦修复必须付费）、一次性充值包 $0.067-0.10/张、负片转正片全场独有、队列任务制+出错退款。

---

## 四、技术路线分野：我们的位置

| 路线 | 采用者（页面自述） | 页面话术特征 | 弱点 |
|---|---|---|---|
| 生成式重绘 | raphael（Seedream 5.0 Flash）、ezmaker、getimg、Krea、SeaArt、morphed、Adobe Firefly | "重新生成/生成新细节/creativity 滑杆"，部分自带"请核对人脸"免责 | 改变人物细节，重度修复人群天然戒心 |
| 专用修复模型 | **flatai（CodeFormer 署名）**、jpgHD（未点名）、Fotor（"deep learning"通用表述） | identity-safe、保真、自然不假 | 效果上限受模型能力约束，叙事分散 |
| 第三方 app 承载 | Canva（marketplace） | 零技术描述 | 评测指只锐化不修复 |

**位置判断：**我们自研的修复/增强技术（明犀/XPixel 系，见 02-9 结论 6）属于第二路线。在"生成式会换脸"已成公共知识的当下（连 raphael 都要在 FAQ 里免责），**"专用修复、严格保真"是可核验的技术差异化**——flatai 已用这个话术但规模小、品牌弱；我们有技术+可以做出同样的页面叙事+更好的验证机制（同图样例、可复现）。

---

## 五、SEO/获客打法拆解（可对标执行）

从全部对象提炼出的共性打法，与我们 02-7/02-9 的获客结论合并使用：

1. **工具页 URL 内嵌意图词**：flatai 的 `/ai-face-restoration-for-damaged-photos-free-no-signup` 是极端样本；ezmaker 的极简任务词 `/photo-restoration` 是另一极。我们按 02-7 的"任务词→页面→上传/购买"路径设计，URL 同时含任务词+免费意图。
2. **一个动作一个落地页**：restore/enhance/unblur/colorize/upscale 各自独立页，互相内链（Raphael 的 Related tools、Picsart 的工具链互跳都是这个结构）。
3. **多语言厚内容**：聚合站多语言普遍是"广而薄"（32 语言 × 机翻级文案）。02-7 已确认西语等语区有真实需求——**选 3-5 个有需求的语言做"厚"本地化**（独立 title/FAQ/样例说明），比铺 30 种薄语言有效。
4. **竞品对比内容**：ezmaker 的 vs 系列、morphed 的 Remini alternatives 榜单、Krea 的 Alternatives 页——对比词是低竞争高意图词，可为我们所用（写真实对比，遵守 02-9 的"如实说明差异"纪律）。
5. **"最好软件"型 FAQ 抢精选摘要**：Canva/Adobe 的 FAQ 第 1 问都是"最好的照片修复软件是什么"并自答——低成本高回报的写法。
6. **AI 搜索优化动作**：Krea footer 放"Ask ChatGPT/Claude/Gemini/Perplexity about Krea"；raphael 已出现在 ChatGPT 引荐流量里（2K visits/月，绝对量小 [B-估算：Semrush]）。llms.txt 的效果按 02-9 结论 5 处理：小预算兼容性实验，不当增长引擎。
7. **目录收录与 .edu 背链**：raphael 靠 devhunt/webcatalog 等目录+一条香港都会大学 .edu 背链；listing 提交是低成本常规动作。

---

## 六、定价与免费层对照（金额照抄页面）

| 对象 | 免费层 | 付费结构 | 对我的参照点 |
|---|---|---|---|
| raphael.app | 免登录生成（带水印）；登录后基础模式无限+每日积分（第三方实测约 10/日） | Pro $10/月（年付，原 $20）→ Ultimate $20 → Max $40；积分制，修复疑似 106 积分/次 | 情感场景高定价可行 |
| ezmaker.ai | 每日免费 credits（隐性日额度） | 一次性积分包 $15/500 起，永不过期；USDT/礼品卡支付 | 一次性包对低频需求更友好，支付通道反面教材 |
| Krea.ai | 100 units/日，免注册试用至 2048px | Basic $9/月（年付 $5.25）→ Pro $35 → Max $70-165 | 免费试用深度决定转化漏斗口宽 |
| SeaArt.ai | 150 stamina/日（需登录） | SVIP 多档约 $10-75/月（口径不一） | 社区签到送额度的留存钩子 |
| flatai.org | 免注册+每日限额+广告 | Unlimited $20/月（年付 $15） | 免费档带广告是第三种免费变现结构 |
| getimg.ai | **无免费层**（2026 改版） | $15/月起 | 反面教材：主动让出免费流量口 |
| Canva | 免费版可用修复（第三方 app） | Pro $18/月（修复本身不收费） | 免费锚点下压的源头之一 |
| Adobe Firefly | 每日免费生成 | Standard $9.99/月 2000 积分起 | 若"不限量促销"常态化会挤压按张付费 |
| Picsart | 免费仅低清保存 | Pro $15/月（年付 $10.5） | 高清下载是天然付费点 |
| Freepik/Magnific | 每日 2 张 2K | Premium+ $45/月（年付 $33.75） | 高价位天花板参照 |
| Fotor | 赠积分预览，Standard 档锁 Pro+ | Pro $8.99 / Pro+ $19.99（月） | 免费预览+分层解锁的成熟结构 |
| jpgHD | 5 张通用增强，核心修复不免费 | 充值包 $5/50 张起（$0.067-0.10/张，1 年有效） | 按张计价+免费档不含核心功能的垂直样板 |

---

## 七、行动建议（并入现有研究待办）

1. **把 ezmaker 系站群（ezmaker+ezenhancer+ezremove）与 Krea /apps/enhance/* 纳入 02-7 的 B 池观察对象**，跟踪其修复词排名与页面积变化；raphael/SeaArt/a1.art 作为"平台型竞争"背景盘持续记录，不进垂直深研池（研究价值在打法，不在逐站深挖）。
2. **修复页深度对标 Fotor，信任叙事超越全场**：10+ 条实战 FAQ（含"什么修不好"+翻拍教程）、同图可复现样例、严格保真的技术说明、明确删除期限——这四件事在聚合站和大平台页面中同时缺位的组合。
3. **免费层设计采用"核心修复+水印/低清下载"**，付费点放高清/放大/批量/上色（多工具交叉），对齐 02-7 中 PhotoRestore.io 的积分结构研究结论。
4. **域名与品牌**：上站前注册主要 TLD+常见混淆变体，About 页写明唯一官方域名（raphael 打假案例）；避免与现有品牌（Raphael/Magnific/Remini 等）名称近似。
5. **复核清单**（沿用 02-9 的证据纪律）：raphael 修复"106 积分"需登录验证；ezmaker/SeaArt/getimg/morphed/jpgHD 的流量公开估算缺失，需要时用付费工具补；Freepik→Magnific 更名时间与 02-8 的历史修正记录对齐；a1.art 与字节关系（CDN 线索）未证实。

## 八、与既有调研的衔接

- **02-7（初筛）**：A/B 池是任务型垂直站；本轮聚合站是新竞争类型，威胁排序独立维护，不与 P01-P28 混编。
- **02-8（分层清单）**：Krea（$83M 融资）与 Fotor 已在参照层出现，本轮补充了它们的修复功能细节与当前定价；其余聚合站均为本轮新增。
- **02-9（快速爬坡新站）**：EzEnhancer 站在 02-9 已深挖过——本轮确认它与 ezmaker.ai 疑似同属一个站群（共享支付/页面结构线索 [A：代码线索]），02-9 关于其规模与归因的核验结论继续有效。
- **02-2（Magnific 高潜客户群）**：Freepik 更名 Magnific 后，02-2 的客户群结论迁移适用；Magnific 补做修复专项页是需跟踪的窗口变量。

---

*本报告全部流量数字为第三方估算（来源+月份见文内标注），页面信息为 2026-12-17 抓取快照；官网表述不证明履约质量，商业效果未经验证不写为成功公式。*
