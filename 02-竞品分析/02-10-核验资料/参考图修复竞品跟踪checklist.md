# 参考图修复竞品跟踪 checklist

> 用途:[02-10](<../02-10 参考图引导人像修复：竞品功能现状与技术路线调研.md>) 的配套持续跟踪清单。收录 02-5/02-6/02-7/02-8/02-9 存量竞品 ∪ 02-10 各轮核实对象的去重并集(共 96 站 + 2 已死站),按"当前是否支持参考图修复"分层,供后续定期复查对比。
> 首轮基线:2026-12-20(02-10 主调研)与 2026-12-21(补筛轮)。

## 使用说明

**判定口径**(复查时统一,严格执行):
- ✅ **支持**:页面明写可上传**同一人的其他照片**作为修复/身份/长相参考(如 Zero Kit "Add up to 4 photos of the same person"、Kling "additional photos of the same person...as references")。
- ⭐ **疑似/在建**:出现参考图字段或强相关基建,但无明文说明用途(如 restore-old-photos.com 的 Reference Image 字段)。
- ❌ **未提及**:页面无该输入(≠ 站内深处一定没有)。
- ❓ **未取得**:打不开/登录墙/JS 空页。
- **不算命中**:批量上传各自独立、before/after、AI 头像/写真训练(生成向)、风格参考图、文本 prompt 描述长相。

**建议频率与动作**:P0 站点月度复查(重开工具页 + 查其博客/changelog);P1 季度;其余半年。每次复查更新"核查日期"列并保留一句引文;结论变化(尤其 ❌→⭐/✅)时同步更新 02-10 正文。

**对比维度**(复查时可记录):功能有无 | 参考图上限张数 | 计费(credit/条) | 底座模型(自述) | 身份保真措辞(如 "preserve identity" 是否有输入支撑)。

---

## A. ✅ 已支持(直接竞品,3)

| 站点 | 参考图能力 | 底座(自述) | 定价锚点 | 核查日期 | 监控优先级 |
|---|---|---|---|---|---|
| zerokit.ai(/tools/restore) | "Add up to 4 photos of the same person" | OpenAI GPT Image 2 | 2 credits/次,1 credit≈$0.01 | 2026-12-20 | **P0**(小站标杆,观察其迭代与转化设计) |
| kling.ai(/feature/photo-restoration) | "additional photos of the same person...as references" | IMAGE 3.0 Omni | 会员约 $8.8-81/月(二手) | 2026-12-20 | **P0**(头部平台,看是否加大场景投入) |
| evoto.ai(/features/ai-open-eyes) | 修闭眼:"upload 0-3 optional photos of the person with open eyes",合影 up to 3 faces | 专业修图套件 | freemium | 2026-12-20 | P1(功能级样板) |

## B. ⭐ 疑似/在建(1)

| 站点 | 现象 | 核查日期 | 下一步 |
|---|---|---|---|
| restore-old-photos.com | 修复上传区有 "Reference Image (Max 50MB)" 字段,首页与 /face-enhancer 均有,但零说明、未提"同一人" | 2026-12-21 | **P0:注册实测该字段行为**,确认是否为参考图管线 |

## C. ❌ 未提及——修复/怀旧/家庭场景站(25+7)

02-9 八深挖与十二观察的主体,加上 02-8 修复层。全部单图或批量,无参考图输入。

| 站点 | 一句话证据 | 核查日期 | 备注/监控点 |
|---|---|---|---|
| ezenhancer.ai | "Images per upload: 1–30. Batch processing requires VIP." | 2026-12-21 | 多工具大站(628 页),P1 盯 |
| enhancephoto.ai | "Upload 1–20 images. Batch..." | 2026-12-21 | 多工具站 |
| gigapixelai.com | "Upload an old, damaged...photo to start restoration instantly." | 2026-12-21 | **P0:模型聚合站,已上架 Kling 3.0/Nano Banana 2,接参考图门槛最低** |
| nightmare-ai.com | "Tap to choose a JPG..." 单图 | 2026-12-21 | |
| pixelfox.ai | 无参考图;另有修闭眼 Photo Eye Opener | 2026-12-21 | 人脸工具阵列,P1 盯 |
| memorypanda.com | "We use your uploaded photos solely for restoration." | 2026-12-21 | 家庭包按张计费 |
| restorebunny.com | "tuned to keep identity...natural skin texture"(无输入支撑) | 2026-12-21 | 79 工具 |
| photorestore.io | "Add up to 10 at once"(批量);点脸回退原样交互 | 2026-12-21 | 有 App |
| photorestore.ai | 仅凭单图自身 outline 推断 | 2026-12-21 | 修复长尾页矩阵 |
| restorephoto.org | "AI can reconstruct missing areas..." 单图/次 | 2026-12-21 | |
| www.restore.photo | "analyzes your photo, identifies damage..." | 2026-12-21 | |
| oldphoto.ai | "Upload your old photo into the designated field." | 2026-12-21 | 主打老照片转视频 |
| bestphoto.ai | 修复无参考图;另有 Photo Pack "Train the AI on about ten photos of yourself"(生成向) | 2026-12-21 | **P1:同人训练基建已有,接进修复一步之遥** |
| forevi.ai | "Faces stay true to the original";Add Loved Ones 页 404 未取得 | 2026-12-21 | 补查 Loved Ones 页 |
| magic-memory.dev | FAQ 建议换更高清版本重试 | 2026-12-21 | GFPGAN 单工具 |
| throwbackai.app | "Enhance faces & details" 泛描述 | 2026-12-21 | |
| pixreunion.com | 修复 "Upload Old Photo";Family Portrait "analyzes the unique facial features from each photo"(生成向) | 2026-12-21 | **P1:家庭场景+多图五官分析,技术栈最顺** |
| pixresolve.com | "Up to 10 photos"(批量) | 2026-12-21 | |
| imgkits.com | "precise face enhancement...restoring facial details"(单图内) | 2026-12-21 | 127 工具,P1 盯 |
| beautyf.ai | "Click or drag a file..." 单图/次 | 2026-12-21 | |
| jpghd.com | "If a face is smaller than 256x256..."(无多图) | 2026-12-21 | bigjpg 修复导流目标 |
| unblur-image.io | "keep every face...the same, not to beautify"(单图);另有 Add Person 工具 | 2026-12-21 | |
| unblurimage.ai | "Select the image you'd like to unblur." | 2026-12-20/21 | 专做 unblur |
| restorephotos.io | "Have old and blurry face photos? Let our AI restore them"(输入未说明) | 2026-12-20 | |
| bimg.ai | 修复单图(Nano Banana 2);套餐层参考图属其他生成功能 | 2026-12-20 | |
| bringback.pro | 修复工具 1 credit 单图;8 参考图仅在全家福合成 | 2026-12-20 | **P1:纪念场景+参考图 UX 成熟,修复打通即命中** |
| vanceai.com | "Upload the old or damaged photo..." | 2026-12-20 | |
| restoreold.photos | "A result that changes or invents a face fails the likeness check"(拒修改脸,$0.4-0.6/张) | 2026-12-20 | 合规措辞参照 |
| pinin.ai | "a retoucher can rebuild a missing face...an automated pipeline cannot"(成本科普页) | 2026-12-20 | 同上 |

## D. ❌ 未提及——通用增强/放大/上色/编辑站(32+5)

| 站点 | 一句话证据 | 核查日期 | 备注 |
|---|---|---|---|
| imgupscaler.ai | "Maximum 3 images allowed one time"(待修图批量) | 2026-12-21 | |
| imgupscaler.com | 无 restore 入口 | 2026-12-21 | |
| imageupscalerai.com | "rebuilds each face...with RestoreFormer++"(单图内) | 2026-12-21 | |
| letsenhance.io | /restore-old-photos 单图+批量 | 2026-12-21 | |
| bigjpg.com | 修复导流至 jpghd | 2026-12-21 | |
| waifu2x.online | "Face Enhancement uses AI..."(另有 Face Swap 入口) | 2026-12-21 | |
| upscale.tools | "doesn't include a dedicated face-restoration pass" | 2026-12-21 | |
| imgupscaling.com | /image-repair 单图 ≤50MB | 2026-12-21 | |
| upscaleimage.ai | "Restore old broken photos" 入口指向 /login | 2026-12-21 | 登录后未核实 |
| upscaleai.ai | "sharpen facial features...without altering identity"(单图) | 2026-12-21 | |
| photoenlarger.com | 仅链站外换脸站 changefaces.com | 2026-12-21 | 可补查 changefaces |
| freeupscaler.app | "relies solely on the AI model's learned knowledge of faces" | 2026-12-21 | |
| magickimg.com | "upload your damaged or blurred photos" 单图 | 2026-12-21 | |
| pixelmax.art | "reference images" 仅用于生成/Advanced Edit,不用于修复 | 2026-12-21 | 基建已有 |
| foneoai.com | 修复接受文本 prompt+年龄数值引导,**离参考图只差一个输入框** | 2026-12-21 | **P1:形态最近** |
| enhancerfree.com | "Upload up to 10 old photos at once"(批量) | 2026-12-21 | |
| mejorarimagen.org | 仅 "Mejorar retrato" 开关 | 2026-12-21 | |
| krea.ai | Enhancer 单图+Resemblance 参数 | 2026-12-21 | **P1:平台有角色一致性基建** |
| photoroom.com | 无 restore/face 工具 | 2026-12-21 | 电商向 |
| pixelcut.ai | 有 AI Actors/Personas 身份一致性(生成向) | 2026-12-21 | |
| insmind.com | "Bulk upload up to 30 images"(批量) | 2026-12-21 | |
| clipdrop.co | 无 restore/face 工具 | 2026-12-21 | |
| beautyplus.com | 单图+Bulk 50;唯一 "upload a reference" 在 AI Replace | 2026-12-21 | |
| airbrush.com | "Select your image from files" 单图 | 2026-12-21 | |
| photiu.ai | 无 restore/face 工具 | 2026-12-21 | |
| vmake.ai | /ai-avatar、/image-enhancer 无参考图 | 2026-12-21 | |
| cleanup.pictures | 去物 inpainting | 2026-12-21 | |
| colorize.cc | "preserves identity..."(单图+文件夹批量;另有 /aiavatar/) | 2026-12-21 | |
| imagecolorizer.com | FAQ:"another photo of the person can help you **judge**"(仅人工验收,非输入) | 2026-12-21 | 已意识到信息缺口 |
| kolorize.cc | 单张黑白照 | 2026-12-21 | |
| palette.fm | 仅颜色关键词 | 2026-12-21 | |
| picpicai.com | /restore-old-photos 单图 | 2026-12-21 | |
| fotor.com | 单图;批量 50 各自独立;严重缺损用"周边纹理"填补 | 2026-12-20 | |
| picsart.com | 单图;Pro 批量 | 2026-12-20 | |
| media.io | 教程按单张描述 | 2026-12-20 | |
| freepik.com | Upscaler 批量各自独立(未见独立 restore 页) | 2026-12-20 | |

## E. ❌ 未提及——大厂/桌面/专业工具(7)

| 站点 | 一句话证据 | 核查日期 | 备注 |
|---|---|---|---|
| remini.ai | "Upload your image, tap one single button";AI Photos(参考图仅生成向) | 2026-12-20 | App 侧另见 02-10 App 快筛节 |
| myheritage.com | Photo Enhancer/Repair 页未提及(日区页较薄,结论偏弱) | 2026-12-20 | |
| cutout.pro | "Scan your physical photo...and upload" | 2026-12-20 | |
| picwish.com | "Click to upload...an old photo to be restored" | 2026-12-20 | |
| ai.nero.com | "Upload the old photo you want to restore" | 2026-12-20 | |
| hotpot.ai | "Each photo gets a separate result."(明说批量独立) | 2026-12-20 | |
| topazlabs.com / magnific.com / upscayl.org / aiarty.com | 前期 02-1/02-2/02-6 已核:桌面/本地单图为主 | 02-10 前已有 | 低优先 |
| Adobe Photoshop 修复滤镜 | 单图;参考图仅在风格/颜色迁移滤镜 | 2026-12-20 | B 级 |

## F. ❌❓ 未取得/异常(7)

| 站点 | 原因 | 首查日期 | 复查建议 |
|---|---|---|---|
| photoflipai.com | HTTP 403 | 2026-12-21 | 换网络环境/浏览器 UA |
| imagewith.ai | TLS 连接失败 ×3 | 2026-12-21 | 同上 |
| upscale.media | HTTP 403 ×3 | 2026-12-21 | 同上 |
| imageupscaler.com | HTTP 429 限流 | 2026-12-21 | 隔日再试 |
| upscalepics.com | JS 渲染空页 | 2026-12-21 | 需浏览器实测 |
| upscaleimage.ai(工具内) | restore 入口指向 /login | 2026-12-21 | 注册后补查 |
| forevi.ai(/add-loved-ones) | 页面 404 | 2026-12-21 | 定期重试该路径 |

## G. 🪦 已死站(2,从活跃名单剔除)

| 站点 | 状态 | 证据 |
|---|---|---|
| face26.com | 已关站 | 页面横幅 "Face26 has closed and is no longer operating."(2026-12-21) |
| imggen.net | 域名赎回期、不可达 | 02-9(RDAP,2026-12) |

## H. ⏳ 待首查(存量清单中尚未用"参考图"镜头核过的,13)

| 站点 | 来源 | 类型(按存量文档) | 首查日期 | 结论 |
|---|---|---|---|---|
| codeformer.io | 02-7 | CodeFormer 在线版 | 待查 | |
| gfpgan.io | 02-7 | GFPGAN 在线版 | 待查 | |
| diffbir.com | 02-7 | DiffBIR 在线版 | 待查 | |
| bianqingxi.com | 02-7 | 变清晰(中文向) | 待查 | |
| deep-image.ai | 02-7/02-8 | 放大+修复 | 待查 | |
| jpghi.com | 02-8 | JPGHD 姊妹站 | 待查 | |
| clarpex.com | 02-8 | 图像工具 | 待查 | |
| photo-refiner.com | 02-8 | 修复向 | 待查 | |
| image-upscaling.net | 02-8 | 放大 | 待查 | |
| omnienhancer.ai | 02-8 | 增强 | 待查 | |
| picma.magictiger.ai | 02-8 | PicMA 增强 | 待查 | |
| videoconverter.wondershare.com | 02-5 | 万兴转换器附带的修复 | 待查 | |
| bulkimageupscaler.com | 02-6 | 批量放大 | 待查 | |

(注:codeformer/gfpgan/diffbir 为单模型在线版,先验上单图概率极高,优先级最低,放最后批量过一遍即可。)

## I. 消费端与底座(非"站",复查时一并看)

| 对象 | 当前状态 | 核查日期 | 监控点 |
|---|---|---|---|
| Gemini App(Nano Banana 3,2026-12-08 上线) | 官方支持页明写 "Upload multiple images...create a new image based on your uploaded images"+"subject consistency";附件上限 10 文件/prompt | 2026-12-21 | **P0:官方是否开始做"修复老照片"场景示范**(目前空白) |
| ChatGPT(消费端) | 帮助文档 "you can add a reference image"(单数,无数字);公告称可从上下文多图保持一致性 | 2026-12-21 | P1 |
| OpenAI / Google / BFL / Qwen API 底座 | GPT Image "one or more"参考图;Nano Banana 14 张;FLUX.2 API 8 张;Qwen-Edit-2509 开源 1-3 图 | 2026-12-20 | 季度看规格变化 |

---

**基线小结(2026-12-21)**:并集 96 站 + 消费端/底座 4 项,其中 ✅3(Zero Kit/Kling/Evoto)、⭐1(restore-old-photos.com)、❌69、❓7、⏳13、🪦2。下一次复查的最小动作:过一遍 P0 名单(B 表注册实测 + gigapixelai + kling/zerokit 动态 + Gemini 官方场景化)+ H 表 13 站首查。
