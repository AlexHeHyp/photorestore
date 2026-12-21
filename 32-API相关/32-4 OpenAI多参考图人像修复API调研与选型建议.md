# OpenAI 多参考图人像修复 API 调研与选型建议

调研日期：2026 年 12 月 20 日  
适用场景：家庭老照片修复、跨年龄人像参考、风景照人脸放大及运镜视频。

> 本报告整理自本次调研。已查阅 OpenAI 官方文档并查询 OpenRouter 公开模型与端点列表，未使用付费密钥进行端到端出图测试。模型可用性、价格和账户权限以接入时为准。

## 1. 调研结论

GPT-6.3 Astra 已提供公开 API，OpenRouter 也列出了该模型。要复现“上传老照片和多张近照，得到一张修复照片”的体验，需要区分图像理解与图像输出：

- **理解照片**：Astra 分析待修复照片与参考照片的对应关系，识别年龄、姿态、表情、光照等差异，生成具体修复指令。
- **输出照片**：通过 OpenAI Responses API 调用图像编辑工具，或直接调用 Images API，由 GPT Image 模型生成修复结果。
- **优先验证**：用官方示例组合 GPT-6.3 Astra + GPT-Image-2.5 Sunburst 完成一次多图修复，再与直接调用 GPT-Image-2.6 Sunburst 的效果比较。

此前聊天中的修复使用了内置 `image_gen` 工具，无法确认其具体底层模型版本。公开 API 可以搭建相似流程，但不能据此保证逐像素复现此前结果。

## 2. 模型及渠道

| 模型 | OpenAI 官方模型 ID | OpenRouter 模型 ID | 用途 |
|---|---|---|---|
| GPT-6.3 Astra | `gpt-6.3-astra` | `openai/gpt-6.3-astra` | 理解多图、编写修复指令；官方 Responses API 支持调用图像生成工具 |
| GPT-Image-2.6 Sunburst | `gpt-image-2.6-sunburst` | 本次未查到 | 精细图像编辑，适合作为保真修复候选 |
| GPT-Image-2.6 Flare | `gpt-image-2.6-flare` | 本次未查到 | 快速迭代与预览 |
| GPT-Image-2.5 Sunburst | `gpt-image-2.5-sunburst` | 本次未查到 | 官方 Responses API 示例采用的编辑模型 |
| GPT-Image-2.5 Flare | `gpt-image-2.5-flare` | 本次未查到 | 快速生成及编辑 |
| GPT-5.4 Image 2 | 未核实同名官方 ID | `openai/gpt-5.4-image-2` | OpenRouter 上支持图片输入和输出的候选 |

“本次未查到”仅表示查询时未在 OpenRouter 公开模型列表中找到相应 ID。它不代表以后不会接入，也不代表其他渠道不可用。

## 3. 既往案例与参考图策略

| 案例 | 参考图数量 | 修复重点 |
|---|---:|---|
| 电路板商品图 | 0 | 降噪、超分；元件文字和线路应与原图核对，避免生成错误标识 |
| 一家三口老照片 | 2 | 成年人参考较近的合影，宝宝只参考一岁左右的近照 |
| 外公外婆合影 | 0 | 减少泛白、轻度去模糊，保留皱纹和神态 |
| 父母 42 年前的合影 | 3 | 清除划痕和破损，参考中年近照中的稳定五官，保留约 24 岁的外貌 |
| 海边人像运镜视频 | 1 | 参考人脸近照修复局部，保留原来的眼镜、发型、表情和光照 |

把原图放在第一位，并在提示词中逐张说明人物的位置和用途。参考照片只提供可借鉴的外貌特征，构图、服装、年龄、视线、表情和光线以原图为准。原图严重缺损时，模型只能推测部分细节，清晰度提高不等于真实信息已经恢复。

## 4. API 接入方案与汇聚平台对比

### 4.1 方案一：Astra + Sunburst，一次请求完成理解和编辑

接口：`POST https://api.openai.com/v1/responses`

适合多人合影、不同年龄的参考照片，以及需要理解复杂自然语言要求的工作流。以下为核心配置，请求还需包含提示词和图片输入，完整示例见第 6 节。

```json
{
  "model": "gpt-6.3-astra",
  "tools": [
    {
      "type": "image_generation",
      "model": "gpt-image-2.5-sunburst",
      "action": "edit"
    }
  ]
}
```

顶层模型负责理解和调度。工具中的 `action: "edit"` 指定编辑已有图像，调用时必须提供图像上下文。从响应的 `image_generation_call` 项中取出 Base64 图片并保存。

### 4.2 方案二：直接调用 GPT-Image-2.6 Sunburst

接口：`POST https://api.openai.com/v1/images/edits`  
模型：`gpt-image-2.6-sunburst`

将原图、参考图和明确的修复要求直接交给编辑模型。对于人物对应关系已经标注、提示词相对固定的批量任务，可以省去单独的 Astra 分析步骤。建议先用同一组图片与方案一对照，实测相似度、耗时和成本。

### 4.3 方案三：通过 OpenRouter 接入

本次查询的 [OpenRouter 公开模型列表](https://openrouter.ai/api/v1/models) 显示：

| 模型 | 输入 | 输出 |
|---|---|---|
| `openai/gpt-6.3-astra` | 文本、图片、文件、音频 | 文本 |
| `openai/gpt-5.4-image-2` | 图片、文本、文件 | 图片、文本 |

可将工作流拆成两次请求：先用 Astra 生成修复说明，再将说明、原图和参考图一起交给支持图像输出的模型。仅向上述 Astra 文本输出端点发送照片，不能期待它直接返回修复后的图片。第二步对多图编辑的支持和实际保真度需要单独验证。

若希望指定 Sunburst 版本，建议优先使用 OpenAI 官方接口。若希望统一管理多个模型渠道，可把 OpenRouter 作为独立实验组。

### 4.4 五家补充平台：按“1 张原图 + 3 张参考照”筛选

**选型结论：优先试 EvoLink，使用 fal 做相同图像模型的对照。** 两家都明确支持一次提交 4 张照片。若已有人工标注的人物对应关系，可直接测试图像编辑；若需要模型先分析人物位置和年龄，再加 Astra。以下结论来自公开模型目录和接口说明，没有上传家庭照片或进行付费测试。

| 平台 | GPT-6.3 Astra | GPT-Image-2.6 Sunburst | 对四图修复的判断 |
|---|---|---|---|
| [EvoLink](https://evolink.ai/gpt-6-3-astra) | 已列出 | [已列出](https://evolink.ai/gpt-image-2-6-sunburst) | 编辑接口明确支持 1–16 张输入；可在同一平台分两次请求 |
| [fal](https://fal.ai/models/openai/gpt-image-2.6/sunburst/edit/api) | 本次未核实 | 有专用编辑端点 | 最多 16 张输入，支持局部蒙版，适合只修人脸 |
| [Replicate](https://replicate.com/openai/gpt-image-2.6-sunburst) | 本次未核实 | 有生成与编辑模型 | 明确支持多图参考；未核实该版本数量上限，四图组合需试跑 |
| [Vercel AI Gateway](https://ai-gateway.vercel.sh/v1/models) | 目录已列出 | [目录已列出](https://vercel.com/ai-gateway/models/openai/gpt-image-2.6-sunburst) | 未确认该路由的四图编辑与蒙版透传，适合已有 Vercel 项目的团队验证 |
| [AIHubMix](https://api.aihubmix.com/v1/models) | 目录已列出 | 本次未核实 | [官方编辑示例](https://docs.aihubmix.com/cn/api/GPT-Image-1.md)使用的是 `gpt-image-2`，不能据此视为 2.6 或已验证四图 |

“未核实”不等于不支持。两个模型都在目录中，也不代表平台能在一次 Responses 请求中让 Astra 自动调用指定图像工具。接入时应分别记录模型 ID、端点、输入格式和实际返回类型。

### 4.5 EvoLink：推荐的两步调用流程

1. **可选的照片分析**：依照 [Astra 接入说明](https://evolink.ai/gpt-6-3-astra.md)，请求 `POST https://direct.evolink.ai/v1/responses` 或 `/v1/chat/completions`，模型为 `gpt-6.3-astra`。让其输出人物与参考图的对应关系、哪些特征要保留、哪些地方不确定。先用测试图片验证所选路由支持视觉输入。已有明确修复指令时可跳过。
2. **实际出图**：依照 [Sunburst 接入说明](https://evolink.ai/gpt-image-2-6-sunburst.md) 和 [图像接口 OpenAPI 定义](https://evolink.ai/docs/en/api-manual/image-series/gpt-image-2.6/gpt-image-2.6-image-generation.json)，请求 `POST https://api.evolink.ai/v1/images/generations`。使用 Bearer 密钥，提交 JSON，第一张放原照，后三张放参考照。即使已经调用 Astra，也要把照片传给图像模型。

以下为可改写的 PowerShell 示例。预先设置环境变量 `EVOLINK_API_KEY`，将示例地址替换为平台可直接读取的图片链接。示例只提交一次任务并查询一次状态，不会持续轮询或自动重试扣费。

```powershell
$headers = @{ Authorization = "Bearer $env:EVOLINK_API_KEY" }
$payload = @{
    model = 'gpt-image-2.6-sunburst'
    image_urls = @(
        'https://example.com/original.jpg'
        'https://example.com/reference-1.jpg'
        'https://example.com/reference-2.jpg'
        'https://example.com/reference-3.jpg'
    )
    prompt = '只修复图1，左女右男，约24岁。图2左男右女，图3、4左女右男。后三张仅参考五官，不引入中年特征。去除划痕白斑，保留原表情、年龄、服饰和构图。'
    size = 'auto'
    quality = 'high'
    n = 1
} | ConvertTo-Json -Depth 5
$task = Invoke-RestMethod -Method Post -Uri 'https://api.evolink.ai/v1/images/generations' -Headers $headers -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($payload))
if (-not $task.id) { throw '未获得任务 ID，请检查提交响应' }
$statusUrl = "https://api.evolink.ai/v1/tasks/$($task.id)"
Invoke-RestMethod -Uri $statusUrl -Headers $headers
```

- **输入**：`image_urls` 接受 1–16 张 JPG、PNG 或 WebP，单张不超过 50 MB。不能直接填写 Windows 路径。家庭照优先使用有效期覆盖任务处理时间的临时签名直链，并先验证服务端可以读取。
- **取回结果**：保存任务 ID，按间隔重复最后一行 GET。出现 `completed` 后从 `results` 或 `result_data` 获取文件地址并及时下载；出现 `failed` 时查看 `error`。链接一般有效 7 天，部分上游链接可能更早失效。见[任务查询说明](https://evolink.ai/docs/en/api-manual/task-management/get-task-detail)。
- **局部编辑**：`mask_url` 使用与原图同尺寸、带 Alpha 通道的 PNG，透明区域重绘，不透明区域保留。先用非敏感样片确认蒙版方向，再处理家庭照片。

### 4.6 其他平台的接入差异

- **fal**：使用 `openai/gpt-image-2.6/sunburst/edit`，将原图及参考图传入 `image_urls`，读取返回的 `images` 列表。其 [编辑接口](https://fal.ai/models/openai/gpt-image-2.6/sunburst/edit/api) 约定蒙版白色重绘、黑色保留，与 EvoLink 的透明度约定不同，切换平台时要转换蒙版。
- **Replicate**：使用 `openai/gpt-image-2.6-sunburst` 的 `input_images` 数组，不要沿用 EvoLink 的字段。其[模型说明](https://replicate.com/openai/gpt-image-2.6-sunburst)明确支持多张参考图，输入自动按高保真处理，无需传 `input_fidelity`。输出张数由 `number_of_images` 控制，不是输入上限。
- **Vercel AI Gateway**：目录中的 ID 分别是 `openai/gpt-6.3-astra` 和 `openai/gpt-image-2.6-sunburst`。可从[图像调用指南](https://vercel.com/docs/ai-gateway/getting-started/image)开始，验收时检查多张输入是否都被使用，而不只测试文生图。
- **AIHubMix**：文档示例通过 `POST https://aihubmix.com/v1/images/edits` 提交 multipart 图片文件，从 `data[0].b64_json` 取回图片。适合作为本地文件上传的备选，先验证多文件字段和账户可用模型。

### 4.7 汇聚平台的价格比较

以下为调研时公开标价，单位统一为美元／百万 Token，均为普通档或起价，不是单张图片价格。各平台来源见上文模型页及价格目录。

| 平台 | Astra 输入 / 输出 | Sunburst 2.6 图像输入 / 输出 | 比价注意事项 |
|---|---:|---:|---|
| EvoLink | 7.042 / 35.20 起 | 未核实 / 27 起 | 图像输出标价为每千 Token 0.027 美元；参考图另计 |
| fal | 未核实 | 8 / 30 | 另计文本等用量，质量档影响成本 |
| Vercel AI Gateway | 8 / 40 | 未单列核实 / 30 | 目录通用 input 价格不能直接当作图片输入价 |
| Replicate、AIHubMix | 未完整核实 | 未完整核实 | 暂不据此做价格排名 |

例如输出 5,000 个图像 Token 时，按上述单价，EvoLink 输出部分约 0.135 美元，fal 约 0.150 美元，差额为 0.015 美元。未计入原图和三张参考图、提示词、Astra 分析以及重试成本。建议以**总支出 ÷ 人工验收通过的照片数**比较平台。

## 5. 费用与预算

以下为调研时的美元单价，每百万 Token 计费。Astra 调用图像工具的费用另计。

| 模型 | 文本输入 | 文本输出 | 图像输入 | 图像输出 |
|---|---:|---:|---:|---:|
| GPT-6.3 Astra | $8 | $40 | 按视觉输入规则 | 工具另计 |
| GPT-Image-2.6 Sunburst | $5 | — | $8 | $30 |

以“Astra 分析 + 单独调用 2.6 Sunburst 编辑”为例，假设一次任务的计费用量如下。**这不是方案一中 2.5 Sunburst 的报价，也不是实际账单。**

| 项目 | 假设 Token 数 | 费用（美元） |
|---|---:|---:|
| Astra 输入（假设按标准输入单价折算） | 5,000 | 0.040 |
| Astra 输出 | 1,000 | 0.040 |
| Sunburst 文本输入 | 1,000 | 0.005 |
| Sunburst 图片输入 | 6,000 | 0.048 |
| Sunburst 图片输出 | 5,000 | 0.150 |
| **合计** | | **0.283** |

估算公式：各项费用相加，每项费用 = Token 数 × 对应单价 ÷ 1,000,000。实际成本受图片尺寸、参考图数量、生成质量、推理用量和重试次数影响。批量上线前建议按成功交付的照片数量分摊总费用，包含未被采用的候选图。

## 6. Python 调用示例：父母年轻时的合影

安装 SDK：`pip install -U openai`。在运行环境中配置 `OPENAI_API_KEY`，并确认账户具备相应模型权限。示例会将四张本地照片发送至 OpenAI，输出到当前工作目录。以下代码按官方接口结构整理，未进行付费调用验证。

```python
import base64
import mimetypes
from pathlib import Path

from openai import OpenAI

client = OpenAI()


def load_image(path):
    mime_type = mimetypes.guess_type(str(path))[0] or "image/jpeg"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return {
        "type": "input_image",
        "image_url": f"data:{mime_type};base64,{encoded}",
    }


folder = Path(r"C:\WorkCode\MyModels\DateSet\家庭照片\母亲")
images = [
    folder / "刚结婚时老照片.jpg",
    folder / "七宝1.JPG",
    folder / "万华岩1.jpg",
    folder / "泰晤士小镇3 - 副本.JPG",
]

prompt = """
请对第一张老照片进行高保真人像修复，只输出一张修复后的照片。
第一张是唯一修复目标，人物约24岁；其余三张是同一对夫妻45至55岁时的参考照。
第一张、第三张、第四张：左侧女性，右侧男性。第二张：左侧男性，右侧女性。
1. 清除原照划痕、污渍、白斑，修补破损。
2. 参考近照中相对稳定的眼距、鼻型、唇形和脸部轮廓。
3. 保留原照中的年轻面貌，不引入中年皱纹、发型或年龄特征。
4. 保留原照的神态、视线、姿势、服装、构图、光照、背景和年代感。
5. 不美颜、不过度磨皮、不放大眼睛、不改变笑容。
6. 以人物保真为先。无法确定的细节宁可保留自然柔和感，也不要虚构。
"""

response = client.responses.create(
    model="gpt-6.3-astra",
    input=[{
        "role": "user",
        "content": [
            {"type": "input_text", "text": prompt},
            *[load_image(path) for path in images],
        ],
    }],
    tools=[{
        "type": "image_generation",
        "model": "gpt-image-2.5-sunburst",
        "action": "edit",
        "quality": "high",
    }],
)

results = [
    item.result for item in response.output
    if item.type == "image_generation_call" and item.result
]
if not results:
    raise RuntimeError(response.output_text or "没有返回修复图片")

output = Path("刚结婚时老照片_API修复.png")
output.write_bytes(base64.b64decode(results[0]))
print("修复完成：", output.resolve())
```

## 7. 工程化建议：局部修复与原图融合

保真优先时，尽量保留背景、服装和原本清楚的区域。只对缺失或严重模糊的区域进行生成式修复，再将修复结果对齐并融合回原图。以下是可测试的架构，不要求每张照片都经过全部模块。

```mermaid
flowchart TD
    A[原始照片] --> B[退化分析与基础复原]
    B --> C[人脸定位与局部裁剪]
    C --> D[Astra 分析人物对应关系]
    E[同一人物的参考照片] --> D
    E --> F[Sunburst 局部修复]
    C --> F
    D --> F
    F --> G[关键点对齐与相似度检查]
    G --> H[色彩匹配与边缘融合]
    B --> H
    H --> I[人工核对原图与修复图]
    I --> J[输出照片或运镜视频]
```

| 模块 | 候选技术 | 用途 |
|---|---|---|
| 基础复原 | BasicSR、Real-ESRGAN、SwinIR | 去噪与基础超分，保留原图作为对照 |
| 破损修补 | LaMa | 在划痕、缺损蒙版内补全 |
| 人脸定位 | RetinaFace、SCRFD | 检测人脸和关键点 |
| 多图理解 | GPT-6.3 Astra | 分析人物位置、年龄和参考关系 |
| 人像重建 | GPT Image Sunburst | 利用参考图重建缺失细节 |
| 身份一致性评估 | ArcFace | 辅助筛查明显偏离参考人物的结果 |
| 局部融合 | OpenCV、多频段融合 | 对齐人脸，匹配色彩，淡化边缘 |
| 运镜视频 | FFmpeg | 动态裁剪、平滑推近、视频编码 |

跨年龄、幼儿和严重破损场景应以人工核对为主。相似度分数只能辅助筛选，不能证明模型还原了当年真实的面貌。

对于海边人像视频，可先生成一张稳定的高清特写，再随镜头推进逐渐融合。避免逐帧独立生成导致五官漂移和闪烁。示例节奏为全景静止 5 秒、平滑拉近 10 秒、特写静止 5 秒。

## 8. 推荐实验与验收

| 组别 | 模型组合 | 验证目标 |
|---|---|---|
| A | GPT-Image-2.6 Sunburst | 直接多参考图编辑的基线效果 |
| B | GPT-6.3 Astra + GPT-Image-2.5 Sunburst | 验证交互式理解和编辑流程 |
| C | 基础复原 + Astra + Sunburst + 局部融合 | 验证原图保留、人物一致性与融合质量 |

建议先跑 B 组确认流程，再跑 A 组比较直接编辑效果，最后用 C 组评估工程化价值。A、B 两组同时改变了图像模型版本和调用方式；若要单独判断 Astra 的贡献，应增加相同版本 Sunburst 直接编辑的对照组。

固定原图、参考照片、输出尺寸和评审标准，记录每次的模型版本、提示词、耗时、费用和重试次数。优先核对人物是否像本人、年龄与表情是否正确，再检查眼镜、头发、手部、背景和融合边缘。保留原件并单独保存修复版。

## 9. 参考资料

- [OpenAI：GPT-6.3 Astra 模型能力、工具与定价](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
- [OpenAI：图像生成与编辑指南](https://developers.openai.com/api/docs/guides/image-generation)
- [OpenAI：GPT-Image-2.6 Sunburst 模型与定价](https://developers.openai.com/api/docs/models/gpt-image-2.6-sunburst)
- [OpenAI：模型目录](https://developers.openai.com/api/docs/models/)
- [OpenRouter：GPT-6.3 Astra](https://openrouter.ai/openai/gpt-6.3-astra)
- [OpenRouter：GPT-5.4 Image 2](https://openrouter.ai/openai/gpt-5.4-image-2)
- [OpenRouter：公开模型列表 JSON](https://openrouter.ai/api/v1/models)
- [OpenRouter：Astra 服务端点 JSON](https://openrouter.ai/api/v1/models/openai/gpt-6.3-astra/endpoints)
