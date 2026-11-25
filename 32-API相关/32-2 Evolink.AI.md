# 30-2 Evolink.AI

## （一）撰写EvoLink集成指南
EvoLink上集成了大量的模型，并提供了功能强大的API调用。但因为模型众多、功能多，因此使用起来存在一定的困难。  
请参考以下EvoLink的官方文档，完成接下来的任务。  

### （0） API集成概览
基本网址： `https://api.evolink.ai/v1`  
身份验证：添加到请求标头 `Authorization: Bearer YOUR_API_KEY`  
当前的api_key:  `YOUR_API_KEY`（实际密钥保存在本地密码管理器，不入库）

#### 全流程示例

##### 提交图像生成任务

```Shell
# 提交图像生成任务
curl -X POST https://api.evolink.ai/v1/images/generations \\
  -H "Authorization: Bearer YOUR_API_KEY" \\
  -H "Content-Type: application/json" \\
  -d '{
    "model": "gpt-4o-image",
    "prompt": "一只在草地上奔跑的可爱猫咪，夕阳西下，温暖光线"
  }'
```

EvoLink立即响应 - 任务已创建，json结果

```JSON
{
  "created": 1757156493,
  "id": "task-unified-1757156493-imcg5zqt",
  "model": "gpt-4o-image",
  "object": "image.generation.task",
  "progress": 0,
  "status": "pending",
  "task_info": {
    "can_cancel": true,
    "estimated_time": 100
  },
  "type": "image",
  "usage": {
    "billing_rule": "per_call",
    "credits_reserved": 252,
    "estimated_cost": 0.252,
    "user_group": "default"
  }
}
```

##### 使用返回的任务ID查询状态

```Shell
# 使用返回的任务ID查询状态
curl https://api.evolink.ai/v1/tasks/task-unified-1757156493-imcg5zqt \\
  -H "Authorization: Bearer YOUR_API_KEY"
```

EvoLink任务完成后的响应，json结果

```JSON
{
  "created": 1757156493,
  "id": "task-unified-1757156493-imcg5zqt",
  "model": "gpt-4o-image",
  "object": "image.generation.task",
  "progress": 100,
  "results": [
    "https://tempfile.aiquickdraw.com/s/generated_image_url.png"
  ],
  "status": "completed",
  "task_info": {
    "can_cancel": false
  },
  "type": "image"
}
```

##### 多模态AI能力

（1）图像生成-GPT 4O Image

```Python
import requests

# GPT-4O 图像生成
response = requests.post(
    "https://api.evolink.ai/v1/images/generations",
    headers={"Authorization": "Bearer YOUR_API_KEY"},
    json={
        "model": "gpt-4o-image",
        "prompt": "海面上绚丽多彩的美丽日落",
        "size": "1024x1024",
        "n": 1
    }
)

task = response.json()
print(f"任务ID: {task['id']}")
print(f"预估时间: {task['task_info']['estimated_time']}秒")
```

（2）图像生成-Seedream 4.0

```Python
import requests

# Seedream 4.0 图像生成
response = requests.post(
    "https://api.evolink.ai/v1/images/generations",
    headers={"Authorization": "Bearer YOUR_API_KEY"},
    json={
        "model": "doubao-seedream-4.0",
        "prompt": "未来科技城市，霓虹灯闪烁的夜景"
    }
)

task = response.json()
print(f"任务创建: {task['created']}")
print(f"成本预估: ${task['usage']['estimated_cost']}")
```

（3）视频生成

```Python
import requests
import time

# Veo3-Fast 视频生成
def generate_video():
    # 提交视频生成任务
    response = requests.post(
        "https://api.evolink.ai/v1/videos/generations",
        headers={"Authorization": "Bearer YOUR_API_KEY"},
        json={
            "model": "veo3-fast",
            "prompt": "一只猫在花园里追蝴蝶，慢镜头",
            "aspect_ratio": "16:9"
        }
    )
    
    task = response.json()
    task_id = task['id']
    
    print(f"视频任务已创建: {task_id}")
    print(f"预估完成时间: {task['task_info']['estimated_time']}秒")
    print(f"预估成本: ${task['usage']['estimated_cost']}")
    
    return task_id

# 监控任务进度
def monitor_task(task_id):
    while True:
        response = requests.get(
            f"https://api.evolink.ai/v1/tasks/{task_id}",
            headers={"Authorization": "Bearer YOUR_API_KEY"}
        )
        
        task = response.json()
        status = task['status']
        progress = task['progress']
        
        print(f"状态: {status}, 进度: {progress}%")
        
        if status == "completed":
            return task['results'][0]  # 视频URL在results数组中
        elif status == "failed":
            raise Exception(f"任务失败: {task.get('error')}")
        
        time.sleep(10)  # 每10秒查询一次

# 使用示例
task_id = generate_video()
video_url = monitor_task(task_id)
print(f"视频生成完成: {video_url}")
```

---

### （1）EvoLink官方文档：
- 服务介绍：https://docs.evolink.ai/cn  
- 快速开始： https://docs.evolink.ai/cn/quickstart  

#### 图像系列
##### A. Nanobanana
以下Nanobanana型号，均：
- 支持文本转图像、图像转图像、图像编辑和其他生成模式;  
- 异步处理模式，使用返回的任务 ID 进行查询;  
- 生成的图片链接有效期为24小时。  

###### （1）Nanobanana Pro Image Generation：
对应模型：gemini-3-pro-image-preview  
链接：https://docs.evolink.ai/en/api-manual/image-series/nanobanana/nanobanana-pro-image-generate  

###### （2）Nanobanana Pro Image Generation Lite：
对应模型：nano-banana-2-lite

链接：https://docs.evolink.ai/en/api-manual/image-series/nanobanana/nanobanana-pro-lite-image-generate

###### （3）Nanobanana Image Generation：
对应模型：gemini-2.5-flash-image

链接：https://docs.evolink.ai/en/api-manual/image-series/nanobanana/nanobanana-image-generate

##### B. GPT Image
以下GPT Image型号，均：
- 支持文本转图像、图像转图像、图像编辑模式;
- 异步处理模式，使用返回的任务 ID 进行查询; 
- 生成的图片链接有效期为24小时。  
GPT-4o (gpt-4o) 模型除以上能力外，还支持其他生成模式。

###### （1）GPT Image 1.5 Image Generation：
对应模型：gpt-image-1.5  
链接：https://docs.evolink.ai/en/api-manual/image-series/gpt-image-1.5/gpt-image-1.5-image-generation  

###### （2）GPT Image 1.5 Image Generation Lite：
对应模型：gpt-image-1.5-lite  
链接：https://docs.evolink.ai/en/api-manual/image-series/gpt-image-1.5/gpt-image-1.5-lite-image-generation  

###### （3）GPT Image 1 Image Generation：  
对应模型：gpt-image-1  
链接：https://docs.evolink.ai/en/api-manual/image-series/gpt-image-1/gpt-image-1-image-generation  

###### （4）GPT-4O Image Generation：  
对应模型：gpt-4o  
链接：https://docs.evolink.ai/en/api-manual/image-series/gpt-4o/gpt-4o-image-generation  

##### C. Seedream
以下Seedream Image型号，均：  
- 支持文本转图像、图像转图像、图像编辑等生成模式;  
- 异步处理模式，使用返回的任务 ID 进行查询;  
- 生成的图片链接有效期为24小时。  

###### （1）Seedream 4.5 Image Generation：  
对应模型：doubao-seedream-4.5  
链接：https://docs.evolink.ai/en/api-manual/image-series/seedream/seedream-4.5-image-generate  

###### （2）Seedream-4.0 Image Generation：  
对应模型：doubao-seedream-4.0  
链接：https://docs.evolink.ai/en/api-manual/image-series/seedream/seedream-4.0-image-generate  

##### D. Z Image Turbo  
Z Image Turbo是一款速度极快、质量卓越的文本转图像生成模型；异步处理模式，使用返回的任务 ID 进行查询;生成的图片链接有效期为24小时。  
对应模型：z-image-turbo  
链接：https://docs.evolink.ai/en/api-manual/image-series/z-image-turbo/z-image-turbo-image-generate  

##### E. Qwen-Image  
以下Qwen Image型号，均：  
- 支持支持图像编辑、图像到图像等模式;  
- 异步处理模式，使用返回的任务 ID 进行查询;  
- 生成的图片链接有效期为24小时。  

###### （1）Qwen Image Edit Plus：  
对应模型：qwen-image-edit-plus  
链接：https://docs.evolink.ai/en/api-manual/image-series/qwen/qwen-image-edit-plus  

###### （2）Seedream-4.0 Image Generation：  
对应模型：qwen-image-edit  
链接：https://docs.evolink.ai/en/api-manual/image-series/qwen/qwen-image-edit  

##### F. Wan-Image  
###### （1）Wan2.5 Text to Image：  
WAN2.5（wan2.5-text-to-image）模型支持文本转图像生成模式；异步处理模式，使用返回的任务 ID 进行查询;生成的图片链接有效期为24小时。  
对应模型：wan2.5-text-to-image  
链接：https://docs.evolink.ai/en/api-manual/image-series/wan2.5/wan2.5-text-to-image  

###### （2）Wan2.5 Image to Image：  
WAN2.5（wan2.5-image-to-image）模型支持图像到图像、图像编辑和其他生成模式；异步处理模式，使用返回的任务 ID 进行查询;生成的图片链接有效期为24小时。  
对应模型：wan2.5-image-to-image  
链接：https://docs.evolink.ai/en/api-manual/image-series/wan2.5/wan2.5-image-to-image  

---

#### 视频系列
##### A. Sora2
以下Sora2型号，均：  
- Sora 2 (sora-2) 型号支持文本转视频、图像转视频等多种模式；
- 异步处理模式，使用返回的任务 ID 进行查询；
- 生成的视频链接有效期为24小时，请及时保存。

笔记：  
- 目前Sora2的内容审核机制非常严格，任务可能会因此失败。
- 目前不支持输入包含真实人物的图像。

###### （1）Sora-2 Video Generation Lite：
对应模型：sora-2  
链接：https://docs.evolink.ai/en/api-manual/video-series/sora2/sora2-video-generate  

###### （2）Sora-2 Video Generation：
对应模型：sora-2-preview  
链接：https://docs.evolink.ai/en/api-manual/video-series/sora2/sora-2-preview-video-generate  

###### （3）Sora-2-Pro Video Generation：
对应模型：sora-2-pro  
链接：https://docs.evolink.ai/en/api-manual/video-series/sora2pro/sora2pro-video-generate  

##### B. Veo3.1
以下Veo3.1型号，均：
- Veo 3.1 Pro (veo3.1-pro) 型号支持文本转视频、首帧和末帧图像转视频等模式；
- 异步处理模式，使用返回的任务 ID 进行查询；
- 生成的视频链接有效期为24小时。
GPT-4o (gpt-4o) 模型除以上能力外，还支持其他生成模式。  

###### （1）Veo3.1-Pro Video Generation Lite：  
对应模型：veo3.1-pro  
链接：https://docs.evolink.ai/en/api-manual/video-series/veo3.1/veo3.1-pro-video-generate  

###### （2）Veo3.1-Fast Video Generation Lite：
对应模型：veo3.1-fast  
链接：https://docs.evolink.ai/en/api-manual/video-series/veo3.1/veo3.1-fast-video-generate  

###### （3）Veo3.1-Pro Video Generation：
对应模型：veo-3.1-generate-preview  
链接：https://docs.evolink.ai/en/api-manual/video-series/veo3.1/veo-3.1-generate-preview-generate  

###### （4）Veo3.1-Fast Video Generation：  
对应模型：veo-3.1-fast-generate-preview  
链接：https://docs.evolink.ai/en/api-manual/video-series/veo3.1/veo-3.1-fast-generate-preview-generate  

##### C. Seedance  
###### （1）Seedance-1.0-Pro-Fast Video Generation：  
- 该型号支持多种生成模式，包括文字转视频和图片转视频。  
- 异步处理模式，使用返回的任务 ID 进行查询。  
- 生成的视频链接有效期为24小时。  
对应模型：doubao-seedance-1.0-pro-fast  
链接：https://docs.evolink.ai/en/api-manual/video-series/seedance1.0/seedance-1.0-pro-fast-video-generate  

##### D. Hailuo
###### （1）Hailuo-02 Video Generation：
- Hailuo 02 (MiniMax-Hailuo-02) 支持 T2V（文本转视频）、I2V（图像转视频）和 FLF（首尾帧）模式；  
- 自动模式检测：0 张图像=T2V，1 张图像=I2V，2 张图像=FLF；
- 功能齐全，支持 512P 分辨率（仅限 I2V 模式）；
- 支持 15 种相机运动命令，例如`[Pan left]`，`[Push in][Static shot]`；
- 异步处理，使用返回的任务 ID询状态；
- 生成的视频链接有效期为24小时。
对应模型：MiniMax-Hailuo-02  
链接：https://docs.evolink.ai/en/api-manual/video-series/hailuo/hailuo-02-video-generate

###### （2）Hailuo-2.3 Video Generation：  
- Hailuo 2.3 (MiniMax-Hailuo-2.3) 支持 T2V（文本转视频）和 I2V（图像转视频）模式；
- 自动模式检测：0 张图像=T2V，1 张图像=I2V；
- 遵循SOTA指令，高质量输出；
- 支持 15 种相机运动命令，例如`[Pan left]`，`[Push in][Static shot]`；
- 异步处理，使用返回的任务 ID查询状态；
- 生成的视频链接有效期为24小时。  
对应模型：MiniMax-Hailuo-2.3  
链接：https://docs.evolink.ai/en/api-manual/video-series/hailuo/hailuo-2-3-video-generate  

###### （3）Hailuo-2.3-Fast Video Generation：
- Hailuo 2.3 Fast (MiniMax-Hailuo-2.3-Fast) 仅支持 I2V（图像转视频）模式；
- 最快的生成速度，极致的物理效果；
- 支持 15 种相机运动命令，例如`[Pan left]`，`[Push in][Static shot]`；
- 异步处理，使用返回的任务 ID查询状态；
- 生成的视频链接有效期为24小时。  
对应模型：MiniMax-Hailuo-2.3-Fast  
链接：https://docs.evolink.ai/en/api-manual/video-series/hailuo/hailuo-2-3-fast-video-generate  

##### E. Wan
###### （1）Wan2.6 
###### Wan2.6 Text to Video：
- WAN2.6（wan2.6-text-to-video）模型支持文本转视频生成。  
对应模型：wan2.6-text-to-video  
链接：https://docs.evolink.ai/en/api-manual/video-series/wan2.6/wan2.6-text-to-video  

###### Wan2.6 Image to Video：
- WAN2.6（wan2.6-image-to-video）模型支持首帧图像到视频的生成。  
对应模型：wan2.6-image-to-video  
链接：https://docs.evolink.ai/en/api-manual/video-series/wan2.6/wan2.6-image-to-video  

###### Wan2.6 Reference Video：
- WAN2.6（wan2.6-reference-video）模型支持参考视频到视频的生成；
- 上传参考视频，模型将提取角色外观和声音以生成新视频。  
对应模型：wan2.6-reference-video  
链接：https://docs.evolink.ai/en/api-manual/video-series/wan2.6/wan2.6-reference-video  

###### （2）Wan2.5
###### Wan2.5 Text to Video：
- WAN2.5（wan2.5-text-to-video）模型支持文本转视频生成。  
对应模型：wan2.5-text-to-video  
链接：https://docs.evolink.ai/en/api-manual/video-series/wan2.5/wan2.5-text-to-video  

###### Wan2.5 Image to Video：  
- WAN2.5（wan2.5-image-to-video）模型支持首帧图像到视频的生成。  
对应模型：wan2.5-image-to-video  
链接：https://docs.evolink.ai/en/api-manual/video-series/wan2.5/wan2.5-image-to-video  

##### F. Kling  
###### Kling-O1 Image to Video：  
- Kling-O1 图像转视频 (kling-o1-image-to-video) 模型支持图像转视频生成。  
对应模型：kling-o1-image-to-video  
链接：https://docs.evolink.ai/en/api-manual/video-series/kling/kling-o1-image-to-video  

###### Kling-O1 Video Edit：  
- Kling-O1 视频编辑（kling-o1-video-edit）型号支持视频编辑。  
对应模型：kling-o1-video-edit  
链接：https://docs.evolink.ai/en/api-manual/video-series/kling/kling-o1-video-edit  

###### Kling-O1 Video Edit (Fast)：  
- Kling-O1 Video Edit Fast (kling-o1-video-edit-fast) 型号支持快速视频编辑。  
对应模型：kling-o1-video-edit-fast  
链接：https://docs.evolink.ai/en/api-manual/video-series/kling/kling-o1-video-edit-fast  

##### G. OmniHuman
###### （1）OmniHuman-1.5 Digital Human Video Generation
- OmniHuman-1.5 (omni human-1.5) 模型生成由音频驱动的数字人类视频。
- 异步处理模式，使用返回的任务 ID 进行查询。
- 生成的视频链接有效期为24小时，请及时保存。  
笔记：  
- 音频时长限制：最长 35 秒
- 支持的音频格式：MP3、WAV
- 计费方式为音频时长（向上取整到最接近的秒）。  
对应模型：omnihuman-1.5  
链接：https://docs.evolink.ai/en/api-manual/video-series/omnihuman/omnihuman-1.5-video-generate  

---

#### 音频系列
##### A. Suno
###### （1）Suno Music Generation
- Suno AI音乐生成模型，支持根据文本描述或歌词生成完整的音乐。
- 支持自定义模式（可精细控制样式、标题、歌词）和简易模式（AI自动生成）。
- 异步处理模式，使用返回的任务 ID查询状态。
- 生成的音频链接有效期为72小时，请及时保存。
- 每个请求都会生成多个音乐变奏。  
链接：https://docs.evolink.ai/en/api-manual/audio-series/suno/suno-music-generation

---

#### 文本系列
##### A. GPT-5.2
- 使用 OpenAI SDK 格式调用 GPT-5.2 模型
- 同步处理模式，实时响应
- 文本对话：单轮或多轮上下文对话
- 系统提示：自定义 AI 角色和行为
- 多模态输入：支持文本+图像混合输入   

对应模型：gpt-5.2  
参考文档链接：  
- 快速入门：https://docs.evolink.ai/en/api-manual/language-series/gpt-5.2/gpt-5.2-quickstart
- 完整参考：https://docs.evolink.ai/en/api-manual/language-series/gpt-5.2/gpt-5.2-reference

##### B. Claude
- 发送包含文本和/或图像内容的结构化输入消息列表，模型将生成对话中的下一条消息。
- Messages API 可用于单个查询或无状态多轮对话。  
对应模型：claude-sonnet-4-5-20250929  
参考文档链接：https://docs.evolink.ai/en/api-manual/language-series/claude/claude-messages-api  

##### C. Gemini-2.5-pro  
###### （1）OpenAI SDK格式
- 使用 OpenAI SDK 格式调用 Gemini-3.0-pro 模型。
- 同步处理模式，实时返回对话内容。
- 纯文本对话：单轮或多轮上下文对话，请参阅代码示例中的 simple_text 和 multi_turn 示例。
- 系统提示：自定义 AI 角色和行为，请参阅代码示例中的 system_prompt 示例。
- 多模态输入：支持文本+图像混合输入，请参阅代码示例中的视觉和多图像示例。

对应模型：gemini-2.5-pro  
参考文档链接：  
快速入门：https://docs.evolink.ai/en/api-manual/language-series/gemini-2.5-pro/openai-sdk/openai-sdk-quickstart  
完整参考：https://docs.evolink.ai/en/api-manual/language-series/gemini-2.5-pro/openai-sdk/openai-sdk-reference  

###### （2）Google Native API格式
- 使用 Google Native API 格式调用 Gemini-2.5-pro 模型
- 可以使用同步处理模式，实时返回对话内容
- 纯文本对话：单轮或多轮上下文对话，请参阅代码示例中的 simple_text 和 multi_turn 示例。
- 多模态输入：支持文本 + 图像/音频/视频混合输入，请参阅代码示例中的 audio_analysis、image_understanding 和 multi_file 示例。
- 参数调优：通过 generationConfig 控制生成质量
- 流式传输：通过方法参数选择生成模式
- 异步处理：通过请求头启用异步模式`X-Async-Mode`，立即返回任务 ID

参考文档链接：  
快速入门：https://docs.evolink.ai/en/api-manual/language-series/gemini-2.5-pro/native-api/native-api-quickstart  
完整参考：https://docs.evolink.ai/en/api-manual/language-series/gemini-2.5-pro/native-api/native-api-reference  

##### D. Gemini-2.5-flash
###### （1）OpenAI SDK格式
对应模型：gemini-2.5-flash  
参考文档链接：  
https://docs.evolink.ai/en/api-manual/language-series/gemini-2.5-flash/openai-sdk/openai-sdk-quickstart  
https://docs.evolink.ai/en/api-manual/language-series/gemini-2.5-flash/openai-sdk/openai-sdk-reference  

###### （2）Google Native API格式
参考文档链接：  
https://docs.evolink.ai/en/api-manual/language-series/gemini-2.5-flash/native-api/native-api-quickstart  
https://docs.evolink.ai/en/api-manual/language-series/gemini-2.5-flash/native-api/native-api-reference  

##### E. Gemini-3.0-pro
###### （1）OpenAI SDK格式
对应模型：gemini-3-pro-preview  
参考文档链接：  
https://docs.evolink.ai/en/api-manual/language-series/gemini-3.0-pro/openai-sdk/openai-sdk-quickstart  
https://docs.evolink.ai/en/api-manual/language-series/gemini-3.0-pro/openai-sdk/openai-sdk-reference  

###### （2）Google Native API格式
参考文档链接：  
https://docs.evolink.ai/en/api-manual/language-series/gemini-3.0-pro/native-api/native-api-quickstart  
https://docs.evolink.ai/en/api-manual/language-series/gemini-3.0-pro/native-api/native-api-reference  

##### F. Gemini-3.0-flash
###### （1）OpenAI SDK格式
对应模型：gemini-3-flash-preview  
参考文档链接：
https://docs.evolink.ai/en/api-manual/language-series/gemini-3.0-flash/openai-sdk/openai-sdk-quickstart  
https://docs.evolink.ai/en/api-manual/language-series/gemini-3.0-flash/openai-sdk/openai-sdk-reference  

###### （2）Google Native API格式
参考文档链接：
https://docs.evolink.ai/en/api-manual/language-series/gemini-3.0-flash/native-api/native-api-quickstart  
https://docs.evolink.ai/en/api-manual/language-series/gemini-3.0-flash/native-api/native-api-reference  

##### G. Kimi-K2
###### （1）Kimi K2 - Complete API Reference
- 使用 OpenAI SDK 格式调用 Kimi-K2 模型
- 同步处理模式，实时响应
- 文本对话：单轮或多轮上下文对话，请参阅 simple_text 和 multi_turn 示例。
- 系统提示：自定义 AI 角色和行为，请参阅 system_prompt 示例
- 多模态输入：支持文本+图像混合输入，请参见视觉示例
- 工具调用：支持函数调用，请参阅 tool_use 示例
- 部分模式：支持预填充模式，请参阅 partial_mode 示例

对应模型：kimi-k2-thinking  
参考文档链接：https://docs.evolink.ai/en/api-manual/language-series/kimi-k2/Kimi-K2-api

##### H. GPT-5.1
###### （1）GPT-5.1 - Complete API Reference
- 使用 OpenAI SDK 格式调用 GPT-5.1 系列模型
- 同步处理模式，实时响应
- 可用模型：gpt-5.1（基础版）、gpt-5.1-chat（针对对话优化版）、gpt-5.1-thinking（带推理输出版）
- 文本对话：单轮或多轮上下文对话
- 系统提示：自定义 AI 角色和行为
- 多模态输入：支持文本+图像混合输入
- 工具调用：支持函数调用
- 推理输出：gpt-5.1-thinking 返回 reasoning_content 字段，显示思维过程
对应模型：从gpt-5.1、gpt-5.1-chat、gpt-5.1-thinking 中选一个  
参考文档链接：https://docs.evolink.ai/en/api-manual/language-series/gpt-5-1/gpt-5-1-api  

---

### （2）其它：

#### 账号管理
查询当前用户和代币积分余额及使用情况信息。  
链接：https://docs.evolink.ai/en/api-manual/account-management/get-credits。  

#### 任务查询
通过任务 ID 查询异步任务的状态、进度和结果信息。  
链接：https://docs.evolink.ai/en/api-manual/task-management/get-task-detail  

#### 文件管理
##### A. Base64文件上传
- 支持 Base64 编码和数据 URL 格式  
- 自动识别文件类型并对存储空间进行分类  
- 返回可访问的文件 URL 和下载链接  
- 文件将在 72 小时后过期  
- 当前用户配额有限。配额用尽后，上传将失败。  
链接：https://docs.evolink.ai/en/api-manual/file-series/upload-base64

##### B. 文件流上传
- 使用 multipart/form-data 格式上传文件  
- 支持下划线和驼峰式参数命名  
- 适合直接上传本地文件  
- 文件将在 72 小时后过期  
- 当前用户配额有限。配额用尽后，上传将失败。  
链接：https://docs.evolink.ai/en/api-manual/file-series/upload-stream

##### C. URL文件上传
- 通过提供远程文件 URL 进行上传  
- 系统将自动下载并存储远程文件  
- 适用于从其他服务器迁移文件  
- 文件将在 72 小时后过期  
- 当前用户配额有限。配额用尽后，上传将失败。  
链接：https://docs.evolink.ai/en/api-manual/file-series/upload-url  

---

## （二）撰写EvoLink集成的各子指南
客户想请软件开发公司开发一套软件，具体需求如下：请针对evolink上的图像模型，实现一套方案来方便地接入和测试这些图像模型。要求用pythonw为开发语言，tkinter作为界面开发，尽量少依赖其它python包。该软件开发公司撰写了一个方案，但因为开发团队规模较小、也不够资深，因此可能存在一些问题。请从资深软件架构的视角和专业软件开发专家的身份，先阅读 ./evolink/下的 文档《EvoLink_API学习指南.md》，了解Evolink下API的情况。然后review  该软件开发公司提交在 ./evolink/下docs/下的方案文档《EvoLink图像模型测试工具-技术方案.md》，尽可能地指出其中的问题，并提出改进建议。输出一个新的方案文档给该公司。  
请你牢记并最好写到你的长期记忆和Antigravity这个IDE的长期记忆中。  
在和本账号用户，进行会话和输出文档时，请使用中文，他的母语是中文。  