# 30-1 OpenRouter
## （一）撰写OpenRouter集成指南

OpenRouter上集成了大量的模型，并提供了功能强大的API调用。但因为模型众多、功能多，因此使用起来存在一定的困难。

当前项目下./open_router下的代码，是经过测试可以正常运行的。

请先阅读该部分的代码，并参考以下OpenRouter的官方文档，完成接下来的任务。

### （1）OpenRouter官方文档：
- 快速开始： https://openrouter.ai/docs/quickstart
- 模型说明： https://openrouter.ai/docs/guides/overview/models
- 多模态概述： https://openrouter.ai/docs/guides/overview/multimodal/overview

#### 多模态
- 多模态-图像输入： https://openrouter.ai/docs/guides/overview/multimodal/images
- 多模态-图像生成： https://openrouter.ai/docs/guides/overview/multimodal/image-generation
- 多模态-PDF输入： https://openrouter.ai/docs/guides/overview/multimodal/pdfs
- 多模态-音频输入： https://openrouter.ai/docs/guides/overview/multimodal/audio
- 多模态-视频输入： https://openrouter.ai/docs/guides/overview/multimodal/videos

### 多种选择
- 自动模型选择： https://openrouter.ai/docs/guides/routing/auto-model-selection
- 模型型号备选： https://openrouter.ai/docs/guides/routing/model-fallbacks
- 提供商选择： https://openrouter.ai/docs/guides/routing/provider-selection

#### 模型型号变体
- free： https://openrouter.ai/docs/guides/routing/model-variants/free
- extended： https://openrouter.ai/docs/guides/routing/model-variants/extended
- exacto： https://openrouter.ai/docs/guides/routing/model-variants/exacto
- thinking： https://openrouter.ai/docs/guides/routing/model-variants/thinking
- online： https://openrouter.ai/docs/guides/routing/model-variants/online
- nitro：https://openrouter.ai/docs/guides/routing/model-variants/nitro

#### 特色
- 预设： https://openrouter.ai/docs/guides/features/presets
- 工具调用： https://openrouter.ai/docs/guides/features/tool-calling
- 结构化输出： https://openrouter.ai/docs/guides/features/structured-outputs
- 模型布线： https://openrouter.ai/docs/guides/features/model-routing

##### 插件
- 插件概述： https://openrouter.ai/docs/guides/features/plugins/overview
- 网页搜索： https://openrouter.ai/docs/guides/features/plugins/web-search
- 响应修复： https://openrouter.ai/docs/guides/features/plugins/response-healing
- PDF： 见**#### 多模态**部分中的"多模态-PDF输入"项

### 支持的模型情况
- 总览： https://openrouter.ai/models
- 图像输出模型： https://openrouter.ai/models?fmt=cards\&output_modalities=image
- 图像输入模型：https://openrouter.ai/models?fmt=cards\&input_modalities=image
- 音频输入模型：https://openrouter.ai/models?fmt=cards\&input_modalities=audio
- 视频输入模型：https://openrouter.ai/models?fmt=cards\&input_modalities=video

### （2）工作任务：

针对刚入职的小白开发者，请以带教导师的视角和身份，以“ OpenRouter的Python API的接入和集成（不需安装SDK）”主题，为他们撰写一份详细的作业指南，方便他们在这个基础上快速实现想要的功能。

指南的要求如下：
1. 详细易懂，多示例。  
2. 需覆盖多种类别的模型，如文本、图像、视频模型。  
3. 需要分类别，来进行详细讲解。  
4. 每一类模型中，给出一些模型选择的推荐（主要角度模型性能和价格）。  

## （二）撰写OpenRouter集成的各子指南
（1）请找出 **字节跳动公司** 的相关模型及使用，将其写成指导文档输出。  
（2）请找出 **google公司 **的相关模型及使用，将其写成指导文档输出。  
（3）请找出可进行 **图像理解 **的相关模型及使用，将其写成指导文档输出。  
（4）请找出可进行 **图像生成** 的主流模型及使用，将其写成指导文档输出。  
（5）请找出可进行 **视频生成** 的主流模型及使用，将其写成指导文档输出。  
