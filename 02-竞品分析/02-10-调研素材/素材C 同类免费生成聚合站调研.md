# 素材C：同类"免费生成+工具页"聚合站调研（原始素材）

> 调研日期：2026-12-17｜方法：官网页面直读（不登录、不付费）+ 搜索引擎获取 Semrush/Similarweb 公开摘要
> 证据标注：[A-官网公示] = 官网页面原文；[B-估算：来源，月份] = 第三方流量/价格估算；查不到的一律写"未查到"
> 本文件为调研原始素材，供 02-10 主文档引用。

---

## 0. 基准参照：raphael.app

- 定位：免费无限 AI 图像生成器（Nano Banana 2/Pro、Qwen-Image、Seedream 5.0 等模型聚合），靠免费生成引流、付费去水印/加速变现 [A-官网：raphael.app 首页与 /pricing 摘要]。
- 流量：[B-估算：Semrush 公开页，2026-10] 2.09M visits/月，美国排名 #28829，session 14:42；Semrush 竞品页另显示 2.85M visits、2.5 pages/visit、bounce 56.98%（口径/月份略异）[B-估算：Semrush competitors 页]。
- **关键佐证**：Semrush 官方竞品页明文写道 "The closest competitor to raphael.app are flatai.org and ezmaker.ai" [B-估算：semrush.com/website/raphael.app/competitors]——本次调研的优先级排序与 Semrush 数据一致。

---

## 1. flatai.org（Flat AI）

1. **产品定位**：多合一免费 AI 创作工作台——免费图像生成 + AI Chat + 视频工作室，宣称"35 个 AI 工具、110 个 Marketplace 模型、5 个按小时计费的 Studio" [A-官网公示：flatai.org]。
2. **与照片修复/增强的交叠：有，且工具页很对口**。
   - **AI Face Restoration**：`flatai.org/ai-face-restoration-for-damaged-photos-free-no-signup` ——"用 CodeFormer 驱动的 AI 修复模糊人像与受损家庭老照片，免费、免注册"，功能含 Face Upsample（1x/2x）、Background Enhance、Restoration Strength 滑杆（fidelity 0.25 起）[A-官网公示]。
   - **Image Colorizer**：`flatai.org/free-ai-image-colorizer-no-signup`（黑白照自动上色）[A-官网公示]。
   - **Image Enhancer & Upscaler**：`flatai.org/free-ai-image-quality-enhancer-no-registration`，主页同板块还有 "Enhance and Upscale / Watermark Remover" 等编辑工具 [A-官网公示]。
3. **背后技术**：修复明确用 **CodeFormer 专用修复模型**（页面直接署名），并强调 "identity-safe facial detail"；生成侧为聚合模型但官网未点名具体模型 [A-官网公示]。是本次调研中唯一公开宣称用专用修复模型的站。
4. **免费策略**：免注册即可开始；Image Studio 每日 10 张免费图，其他日常工具各有每日限额（工具内显示）；免费版带广告；宣称无强制水印（FAQ 未提水印，仅提广告）[A-官网公示]。
5. **定价**：Unlimited $20/月，年付折合 $15/月（$180/年，另送 $10 余额）；视频类 Studio 按小时计费（Video Studio $2.60/h，订阅用户 $1.80/h）；Marketplace 按次扣余额 [A-官网公示]。
6. **流量规模**：[B-估算：Semrush 公开页，2026-11] **247.6K visits/月**，session 11:32，环比 +22.67%。注意：Semrush 竞品页摘要中另出现 "2.78M visits / authority 38 / bounce 50.16%" 字样，归属与口径不明（可能是另一时间窗或合并口径），取 overview 页 247.6K 为准并在此存疑记录。
7. **SEO/获客打法**：工具页 URL 直接堆砌意图词（`...-free-no-signup`、`...-no-registration`）；WordPress 站 + 独立工具落地页矩阵；有 Explore 社区页（作品带 prompt 一键 remix）、Blog、Developers/API 页；未做大规模多语言（页面为英文为主）。

---

## 2. ezmaker.ai（EzMaker AI）

1. **产品定位**："免注册免费 AI 照片编辑器"工具站矩阵——20+ 独立工具页（擦除、背景、修复、增强、放大、去模糊、上色、换装、婚纱照、头像生成）+ 生成器 [A-官网公示：ezmaker.ai]。
2. **与照片修复/增强的交叠：全场最强，几乎是照片修复工具页全家桶**。
   - **AI Photo Restoration**：`ezmaker.ai/photo-restoration` ——修复划痕/折痕/撕裂/褪色/模糊、人脸锐化、黑白自动上色、**批量修复整本相册**，宣称免注册、无水印、24 小时删图 [A-官网公示]。
   - **AI Photo Enhancer**：`ezmaker.ai/ai-photo-enhancer` ——老照片/模糊照增强到 4K，含降噪、文字/文档增强 [A-官网公示]。
   - **AI Image Upscaler**（`/ai-image-upscaler`，宣称 8x/4K）、**AI Unblur Image**、**AI Photo Colorizer**、**AI Watermark Remover** 均在导航菜单 [A-官网公示：pricing 页导航]。
   - 官网定价页的工具积分表显示：Unblur 2+ credits、Photo Restoration 2+、Photo Enhancer 3+、Upscaler 1+ [A-官网公示]。
3. **背后技术**：页面含"creativity 值越高 AI 越自由发挥"的滑杆，照片编辑主打自然语言 prompt 编辑——即**生成式重绘路线**（Nano Banana/Seedream 类思路），未公开点名模型，仅称 "PRO Models / Studio Models" [A-官网公示]。
4. **免费策略**：宣称"100% 免费、免注册、无水印、最高 8K 下载" [A-官网公示]；但定价页 FAQ 实际机制是"每日免费 credits 优先消耗，耗尽后自动消耗购买的 credits"——即有隐性日额度 [A-官网公示]。支付方式很特别：Telegram Stars、USDT（TRC20）、G2A/SEAGM 礼品卡，无信用卡通道 [A-官网公示]。
5. **定价**：**无订阅**，一次性 Credit Packs（永不过期）：Lite 500 credits $15 / Pro 1200 credits $29 / Ultra 6400 credits $129（圣诞促销价）[A-官网公示]。
6. **流量规模**：**未查到**独立公开估算（Semrush/Similarweb 摘要均未给出数字）；仅有的信号是 Semrush 官方将其列为 raphael.app 最接近竞品之一 [B-估算：Semrush competitors 页]。另注意其站群：**ezenhancer.ai**（photo enhancer，20 次/日免费额度）、**ezremove.ai**（背景/水印工具站）疑似同团队卫星站分担关键词；前端代码含 `GoogleLogin_pixnova` 组件，暗示与 PixNova 品牌共享代码（供进一步核实）[A-官网公示：代码线索]。
7. **SEO/获客打法**：WordPress + Elementor 工具页矩阵；URL 极简任务词（/photo-restoration）；**竞品对比文矩阵**（`/comparison/ezmaker-ai-vs-deepai`、`ezmaker-ai-vs-ezcreate`）；Trustpilot 有评分页（6 条评价，TrustScore 3/5）；支持多语言切换（至少 en/es）[A-官网公示]。

---

## 3. SeaArt.ai

1. **产品定位**：大型 AI 创作社区 + 模型聚合平台（图像/视频/音频/聊天/Agent），聚合 Veo、Sora、Nano Banana 2.1、Seedream 5.0、GPT Image 2、Flux、Kling、MiniMax H3、Seedance 2.5 等 [A-官网公示：seaart.ai]。
2. **与照片修复/增强的交叠：有，修复是附属工具**。
   - **Old Photo Restoration**（Swift App 页）：`seaart.ai/app/cs2fs7de878c73dh3420` ——修复模糊/受损照、去划痕、恢复色彩、**黑白照自动上色**；FAQ："新用户 150 免费 stamina，登录即可开始修复" [A-官网公示]。
   - **AI Image Upscaler**：`seaart.ai/ai-tools/image-upscaler` ——2x/4x/8x，专设 "Bring Life to Your Old Photos" 卖点（褪色恢复、锐化、去瑕疵），下载无水印、宣称完全免费 [A-官网公示]。
   - **AI Photo Enhancer**：`seaart.ai/features/photo-enhancer` ——官方 FAQ：**每用户每日 150 credits 免费探索全部 AI 工具** [A-官网公示]。
   - 另有 4K Image Upscaler、AI Image Enlarger 等 features 页 [A-官网公示：站内搜索确认]。
3. **背后技术**：页面文案明示"不是简单的无损放大，需要 AI 补充额外细节"——生成式补全思路；官方博客还教用户用 GPT Image 2.0 / Gemini 提示词在站内做老照片修复 [A-官网公示]。未提 GFPGAN/CodeFormer 类专用模型。
4. **免费策略**：免费层 + 每日 Stamina（官方口径 150/日，每日重置）+ 永久 Credits；需登录才能生成/修复；游客可上传预览（guest upload 组件存在）；宣称无水印下载 [A-官网公示]。
5. **定价**：官方 docs 只说明"免费访问 + SVIP 订阅 + Credits 单卖"，**未公开统一价格表** [A-官网公示：docs.seaart.ai]。第三方口径不一：[B-估算：vibevideo.app 评测] Standard $9.99/月（1000 coins）、Pro $29.99/月（3500 coins）；[B-估算：cybernews 评测] $4.79/$15/$30/$75 四档 + 3 天试用；[B-估算：firmcritics] Professional 年付 $467.88、Master 年付 $1,079.88（标签价）。以"多档 SVIP，约 $10-75/月区间"记录。
6. **流量规模**：三个来源交叉——[B-估算：Semrush 公开页，2026-11] **18.8M visits/月**，session 12:26，环比 -13.46%；[B-估算：Similarweb，2026-11] 12.4M visits，9.07 pages，9:45；[B-估算：ExplodingTopics，2026-10] 21.7M。量级稳定在 **1000 万+/月**，为本次调研对象中最大。
7. **SEO/获客打法**：**15+ 语言** hreflang（zh/ja/ko/zhTW/ar/de/fr/ru/es/pt/th/id/it/vi/tr）；三层 URL 工具页矩阵（/features/、/ai-tools/、/app/）覆盖同义词；活跃社区（作品 Remix、排行、签到送 stamina）；博客矩阵（连"ChatGPT 老照片修复 prompt"这种词都做了内容页）；iOS/Android 双端 App；主页展示"被 12 家平台报道"背书 [A-官网公示]。

---

## 4. Getimg.ai

1. **产品定位**：多模型聚合创意平台（图像/视频/音乐/语音，60+ 模型：Google、OpenAI、BFL、ByteDance、Alibaba、Kling、xAI、MiniMax），主打"一句话→自动选模型+改写 prompt"的 AI Actions [A-官网公示：getimg.ai]。
2. **与照片修复/增强的交叠：有专门的修复任务页，质量很高**。
   - **AI Photo Restoration**：`getimg.ai/ai-photo-restoration` ——"修复折痕、撕裂、划痕、污渍与褪色，人脸保持原貌；可选仅修复或修复+上色，最高 4K"；页面明说"照片由你的扫描件**重新生成**，输出前请核对眼睛、字迹等细节" [A-官网公示]。
   - 配套 SEO 内容：博客《How to Restore & Colorize Old Photos with AI (2026 Guide)》+ 指南《Guide to Restoring Old & Damaged Photos》+ "Photo restoration" 一键 Action [A-官网公示]。
   - 编辑工具：Image Upscaler、Video Upscaler、Smart Image Resizer、Background Remover、Relight 等 [A-官网公示]。
3. **背后技术**：**生成式重绘**（页面自述 "generated again from your scan"），基于其 48+/60+ 模型池自动路由 [A-官网公示]。
4. **免费策略**：**2026 年改版后已无免费层**——官方 FAQ："Is getimg free? No. getimg doesn't have a free plan or free monthly credits." [A-官网公示]；旧免费层（100 credits/月）已被退役 [B-估算：wink.ai / vmake.ai 评测，2026]。使用需注册付费。
5. **定价**：[A-官网公示：getimg.ai/pricing 摘要] Entry $15/月（首月 $11.25）、Core $35/月（首月 $26.25），更高档位存在（本调研 IP 口径下另见四档 20/45/100/250 当地货币显示，货币随地区变化）；年付约 75 折；API 单独计费。
6. **流量规模**：**未查到**公开月访问量数字（Semrush/Similarweb 页面直读均被拦截，搜索摘要无数字）；仅见 [B-估算：Similarweb，2026-10] 其在 "Programming & Dev Software" 类目全球排名 #3228、直接流量占 36.11%。
7. **SEO/获客打法**：10 语言站（de/es/nl/fr/pl/it/ja/ko/pt）；博客+指南内容矩阵；目录收录广泛（Futurepedia、AIToolsDirectory、Gitnux 榜单均见其身影）；联盟计划 + MCP/API 生态；主打专业/商业用户 [A-官网公示]。

---

## 5. Krea.ai

1. **产品定位**：面向专业创作者的 AI 生成/增强聚合套件（Image、Video、**Enhancer**、Edit、Motion、Ad Studio、Realtime、Agent），聚合 Nano Banana 3、Seedance 2.5、Kling 4、Veo 3.1 及自研 Krea 2/3，宣称 40M+ 创作者 [A-官网公示：krea.ai]。
2. **与照片修复/增强的交叠：强，Enhance 是平台一级导航功能**。
   - **Enhancer（主功能）**：`krea.ai/enhancer` ——"图像放大至 22K、视频至 8K，并添加新细节" [A-官网公示：搜索摘要确认]。
   - **Photo Enhancer app 页**：`krea.ai/apps/enhance` ——免费、无需注册/信用卡，**免费档最高 2048px，付费档 4K/8K**；对比样例专设 "Old photos: Scans and family prints" 场景（1960 年代家庭合影修复样例）[A-官网公示]。
   - **Image Upscaler**：`krea.ai/apps/enhance/image-upscaler` ——"放大时**生成**新细节，效果如同原生高清" [A-官网公示]。
   - **Colorize Photo**：`krea.ai/apps/edit/colorize-photo` ——"修复老家庭照片、历史照片与老式快照，免费即时" [A-官网公示]。
   - 另有 Unblur Image、Video Upscaler、Background Remover、AI Vectorizer 等任务页（footer "Enhance" 栏目整组）[A-官网公示]。
3. **背后技术**：**生成式增强**（自述 "generates new detail"）；多模型聚合 + 自研模型；修复/增强走大模型补全路线，无专用修复模型的表述 [A-官网公示]。
4. **免费策略**：Free 档 100 compute units/日，无需信用卡，但仅"Limited image upscaling"（2048px）；增强工具页宣称 "no sign up, no credit card" 可试用；需注册解锁完整功能 [A-官网公示：krea.ai/pricing 与 /apps/enhance]。
5. **定价**：[A-官网公示：pricing 页 FAQ 原文] Free $0；Basic $9/月（年付 $5.25）；Pro $35/月（年付 $21）；Max 40k-100k 档 $70-165/月；Business $200+/月；compute 加量包 $19.99/万 units。
6. **流量规模**：[B-估算：Similarweb，2026-11] **4.9M visits/月**，4.83 pages，4:23；[B-估算：ExplodingTopics，2026-10] 5.5M/月，全球 #10319。
7. **SEO/获客打法**：11 语言；30+ 任务页矩阵（/apps/enhance/*、/apps/edit/*）；"Krea Alternatives" 对比页；ChatGPT 集成（"Get Krea into ChatGPT"）+ Claude/MCP；Adobe 全家桶插件（Photoshop/AE/Premiere）；Discord 社区；Footer 直接放 "Ask ChatGPT/Claude/Gemini/Perplexity about Krea" 的 AI 搜索优化动作 [A-官网公示]。

---

## 6. a1.art（补充站）

1. **产品定位**："Everyone's art station"——AI 图像/视频**滤镜 App 平台 + 社区**，用户可自建和发现数百万滤镜 app，疑似字节系（CDN 资源走 BytePlus）[A-官网公示：a1.art]。
2. **交叠**：有 SEO 专页 `a1.art/features/ai-old-photo-restoration-art-generator`（"Best AI Old Photo Restoration Generator Online for Free"）——但实际形态是**滤镜玩法页**（示例 app 是 "Photo with Jay Chou""3 sisters photo"），修复以社区 App 形式存在，非专业修复工具 [A-官网公示]。
3. **技术**：未公开（仅称 "advanced AI algorithms"）[A-官网公示]。
4. **免费策略**：免费 credits + 每日赠送 + 抽奖；有订阅版 [A-官网公示]。
5. **定价**：订阅版具体档位**未查到**。
6. **流量规模**：[B-估算：Semrush/ExplodingTopics Visual Art 全球榜，2026-10] **约 2.2M visits/月**，全球 Visual Art 类第 14 名；分国数据：印度 522.41K/月（2026-09，该类目第一），巴基斯坦、巴布亚新几内亚等多国类目第一，YoY 增长常超 200% [B-估算：Semrush trending-websites 页，2026-09/10]。
7. **SEO/获客打法**：**16+ 语言**重度本地化（zh/th/vi/es-mx/ar/ms/zh-tw/tr/ko/ru/de/hi-in/ja/pt-br/id）；海量 UGC App 页 × 多语言 = 长尾 SEO 矩阵；移动端为主（印度 91.75% mobile）。

---

## 7. morphed.app（补充站）

1. **产品定位**：多模型图像+视频生成站（Veo、Kling、Seedance、Flux 等 100+ 模型），附带 headshots/product shots 等场景 [A-官网公示：morphed.app]。
2. **交叠**：有专门修复页 `morphed.app/ai-photo-restoration`（"Restore old, faded, scratched, and blurry photos with AI. Repair damage, sharpen detail... Upscale"）+ 内建 upscaler [A-官网公示：该页搜索摘要]；更值得注意的是其**博客矩阵在主动抢修复/增强关键词**：《11 Best AI Photo Enhancers & Upscalers》《10 Best Remini Alternatives》（文中自称"Morphed 是最强全能替代——unblur、restoration、colorization、upscaling 一个池子"）[A-官网公示：morphed.app/blog]。
3. **技术**：生成式（多模型聚合路由）[A-官网公示]。
4. **免费策略**：注册 + agent 聊天免费，但**渲染消耗 credits、无免费试用** [B-估算：morphed.app/pricing 摘要]。
5. **定价**：$9/月起 [A-官网公示：pricing 页标题]。
6. **流量规模**：**未查到**公开估算。
7. **SEO/获客打法**：对比/榜单博客（包括评 raphael.app 的文章）、场景页矩阵。

---

## 8. pexo.ai（补充站，简短）

1. **定位**：AI Video Agent（对话式端到端做视频），EXTREMO LIMITED 运营 [A-官网公示]。
2. **交叠**：弱。有 `pexo.ai/tools/ai-video-enhancer`（视频增强），**未见照片修复/增强工具页**；与照片修复赛道基本不同向 [A-官网公示]。
3-5. 技术/免费/定价：多模型聚合（Seedance、Nano Banana、Seedream 等）；免费起步（Start for free）；9 语言；Product Hunt #1、Trustpilot 4.4 [A-官网公示]。定价档位未查到（未深入，因交叠弱）。
6. **流量**：未查到。

---

## 横向对比小结：谁真的在抢"照片修复/增强"流量

### 威胁排序（针对照片修复/增强垂直定位）

| 排名 | 站点 | 威胁级别 | 核心理由 |
|---|---|---|---|
| 1 | **ezmaker.ai** | ★★★★★ | 修复工具页全家桶（restoration/enhancer/upscaler/unblur/colorizer/watermark remover）+ "免注册免费无水印"最激进钩子，与 raphael.app 被 Semrush 判定为最近竞品；还有 ezenhancer.ai/ezremove.ai 卫星站分词。弱点：品牌弱、Trustpilot 3 分、无信用卡支付渠道（用户群偏灰色市场），垂直站可在信任感和专业性上打差异。 |
| 2 | **Krea.ai** | ★★★★★ | Enhance 是一级功能（22K 放大+生成补细节），/apps/enhance 任务页直接参与 photo enhancer/upscaler/unblur/colorize 词竞争，免费免注册到 2048px；流量 4.9-5.5M/月 + 11 语言。它是**质量标杆型威胁**：用户拿修复效果对比时的默认参照物。 |
| 3 | **SeaArt.ai** | ★★★★ | 流量碾压（12-22M/月）+ 15 语言 + 三层工具页矩阵 + 150 免费 stamina/日，其 old photo restoration / upscaler / enhancer 页面天然带高权重。但修复只是其 100+ 功能之一、需登录、产品重心在社区与生成——**单点深度可被垂直站超越**。 |
| 4 | **flatai.org** | ★★★ | 有 CodeFormer 人脸修复独立工具页（免注册免费），与核心场景最"同款"；但流量小（247.6K/月）、修复更像引流附属。它是**打法最值得抄的样本**（URL 关键词化、无登录试用），而非最强对手。 |
| 5 | **morphed.app** | ★★★ | 有 ai-photo-restoration 页 + Remini alternatives/best enhancers 榜单博客，抢词意图明确；但无免费试用、付费墙前移，C 端转化漏斗先天吃亏。 |
| 6 | **getimg.ai** | ★★☆ | 专门的 4K photo restoration 页做得很精致（restore/restore+colorize 双选项），内容配套全；但 2026 年砍掉免费层（$15/月起）后，在"免费修复"的 C 端流量争夺中主动让位——它现在主要威胁付费高要求用户。 |
| 7 | **a1.art** | ★★ | 2.2M/月 + 16 语言的大流量体，old photo restoration 页是模板化 SEO 页、实际是滤镜玩法，修复专业度低；干扰主要在长尾词与信息流。 |
| 8 | **pexo.ai** | ★ | 视频向 agent，无照片修复工具页，方向不同。 |

### 关键洞察（供策略参考）

1. **"免费修复"流量口已经三强割据**：ezmaker（免注册免费无水印矩阵）、Krea（免费免注册 2048px）、SeaArt（150 stamina/日）。而 getimg 退出免费层，恰恰给"免费 photo restoration" SERP 位留出了空缺——垂直站上站时可以直接承接的位置。
2. **技术路线分两派，页面话术可直接判断**：专用修复派（flatai 的 CodeFormer，强调 identity-safe/自然不假）vs 生成式重绘派（ezmaker 的 creativity 滑杆、getimg 的 "generated again from your scan"、Krea 的 "generates new detail"、SeaArt 的"需要补充额外细节"）。生成派效果惊艳但会改变人脸细节，**"保真/不改变亲人容貌"是专用修复派可打的信任点**——flatai 已经在用这个话术。
3. **SEO 打法共性**（可直接对标执行）：工具页 URL 内嵌 "free / no sign up" 意图词（flatai 最典型）；restore/enhance/unblur/colorize 每个动作一个独立落地页；多语言 hreflang（SeaArt 15+、a1.art 16+、Krea 11、getimg 10）；竞品对比内容（ezmaker 的 vs 系列、morphed 的 Remini alternatives、Krea 的 Alternatives 页）。
4. **站群矩阵是灰色打法新趋势**：ezmaker 系（ezmaker + ezenhancer + ezremove + 疑似 PixNova 共用代码）用多域名分摊关键词、互相导流，值得持续监控。
5. **垂直纵深仍是空位**：以上所有站的修复/增强均为"附属功能"，没有一个把"老照片修复"作为主品牌定位做深（无相册管理、无家族故事、无打印交付等纵深场景）。流量巨头（SeaArt/Krea）赢在权重与广度，弱在单点体验——这正是垂直站的机会所在。
