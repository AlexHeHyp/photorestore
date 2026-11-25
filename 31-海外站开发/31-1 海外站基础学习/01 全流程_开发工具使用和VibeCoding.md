# 03-全流程:开发工具使用和AI VibeCoding相关

# 第一部分：准备
电脑：强烈推荐Macbook 。Windows 电脑也可。  
网络环境：能够稳定访问海外网络。  
免费工具 (按照顺序执行)：
- 注册Github.com账号
- vercel.com (点击右上角Sign  Up,选择Hobby  Plan,再点击Continue with GitHub使用你的GitHub 账号登录)
- v0.dev  (点击右上角Sign in,点击Continue with GitHub 使用你的GitHub 账号登录)
- 下载 GitHub Desktop 桌面端

付费工具：
- 付费版v0.dev 账号$20/月 ( 必买，如果不方便用信用卡，可以淘宝/闲鱼)
- 付费版Cursor 账号$20/月 ( 必买，如果不方便用信用卡，可以淘宝/闲鱼；如果是第一次注册，Cursor 提供免费14天的 使用权限，你可以用完使用额度再购买。)
- [https://www.volcengine.com](https://www.volcengine.com) 火山引擎账户
- [https://openrouter.ai](https://openrouter.ai) 充值5美金内

## 我们要做啥?

我们要做一款面向全球用户的MicroSaaS 产品，通过订阅支付的方式，收取用户月费。  
这里澄清几个基础概念。  
产品=一个具体问题的解决方案  
好产品=一个具体问题的优雅的解决方案  

MicroSaaS 产品=用户登录+用户订阅支付+核心功能  
核心功能=产品设计+ API  

例如 [https://anyvoice.net](https://anyvoice.net) 就是一款典型的MicroSaaS 产品。  
它的核心功能是“声音克隆”。允许免费用户使用一部分功能，付费用户可以使用全部功能；如果付费的话，月费是$14.99美 元，每月自动扣款续费。  
它解决的具体问题是： 一部分人需要用最简单快捷的方式，进行声音克隆；以前的声音克隆产品，不够优雅，往往需要用户念 十几句话，全程需要几十分钟，才能克隆完成。而我的方案相当简单快捷——只需要用户说一句话10秒钟左右的话，说完就克 隆好了。(我这里强调了“一部分人”,因为，几乎没有什么产品是针对所有人的，我们只需要服务需求最强烈的那部分人群即 可。)  
这个产品的用户包括：短视频博主、影视工作者等等。  
怎么做这样的产品呢?我们需要找到一个声音克隆的API,然后通过优雅的产品设计，让普通用户能够不看说明书就会使用、有 很好的产品体验。再叠加上用户登录系统、用户订阅支付系统，就完成了。  
当然，产品是否能够赚钱，取决于你是否能找到并解决一个具体问题、让目标用户认可它的价值，而不是随便做个自嗨的东西。

---

# 第二部分：体验Vibe  Coding只靠聊天做产品!
打开 [https://v0.dev](https://v0.dev)    (再次强调：记得按照上文“准备”的内容，先登录好账号， 需要用Github 登录v0！ 不用用其他方式登 录，否则后面不容易衔接)  
随便输入你想要做的内容。  
我只是简单输入了：  
做一个记忆力配对游戏，游戏界面是一个4x4 的方格，用户需要靠自己的记忆力做配对。  

关键点： 要保证你描述的需求，对于任何人来说，都没有歧义。  
**反例：“我要做一个改变图片大小的网页”,这是一个非常有歧义的表达。“通过降**低画质的方式改变图片大小”,可以理解为 “裁剪图片”也可以理解为“压缩尺寸”还可以理解为“改变图片分辨率从而压缩图片文件的大小”等等。  

更多反例：
“下班顺路买一斤包子带回来，如果看到卖西瓜的，买一个。”  
“小明无法将奖杯放到口袋里，因为它太大了。”  
“小明无法将奖杯放到口袋里，因为它太小了。”  
上面的几句话是有歧义的。你不妨琢磨一下歧义在哪儿。  
当你构思了一句需求，不妨先找线下课的同学帮你挑挑刺，直到所有人都挑不出来歧义~~  

点击回车，就出来了。  

---

# 第三部分：AI工具快速学习
## （1）Dia Browser - 必备
Dia 浏览器是目前最好用的Al浏览器!如果下面工具只推荐一个，我只推荐它。  
下载地址：[https://www.diabrowser.com/](https://www.diabrowser.com/)  
美中不足是： Dia 浏览器只支持苹果芯片的Mac 电脑使用，不支持Windows电脑。  
如果你不方便使用Dia, 你可以考虑平替：豆包电脑版、Comet 浏览器  [https://www.perplexity.ai/grow/comet](https://www.perplexity.ai/grow/comet)  

## （2）ChatGPT-5
演示ChatGPT-5  

什么时候用Thinking，什么时候不用？
- 分析竞品
- 技术概念
- 分析打法
- 分析技术方案

## （3）Claude
- 快速学习，做知识卡片
- 设计界面
- 写文章
- 快速做demo

## （4）Claude for Chrome
实用价值一般，比如Dia Browser快，但是它能完成自动操作流量的工作。
可能有朋友看到过我用Claude  for  Chrome回复微信。
它是用Claude  for  Chrome完成的。
**调皮的示例：用Claude for Chrome自动完成一些网页动作**

---

# 第四部分：什么是AI产品?如何开发AI产品?
从文本是理解，使用 AI 技术(人工智能技术)的产品就是AI 产品，不使用AI 技术产品的就不是AI 产品。  
比如说，10年前，你拨打10086,它会先告诉你“中文，请按1,英文，请按2……”,当你按1之后，它会接着说“话费查  
询，请按1;开通漫游，请按2……转人工，请按0”。那个时候我们没有人工智能技术，产品只能按照机械化、公式化的方式 执行任务，它们的基本运行方式是死板的规则逻辑。  

## 第一个信息源：Toolify

网址： [https://www.toolify.ai/zh/](https://www.toolify.ai/zh/) 推它有以下理由： 
- 1、它在源源不断地收集市面上新出现的 AI 产品，无论是国内的还是国外的。
- 2、全中文界面，阅读起来更轻松。
- 3、每个产品的信息都收录得很完整，包括截图、用户数、用户趋势等等。
- 4、它每个月都提供排行榜，可以从总流量、地区流量、流量趋势、预估收入等多个方面进行排行，让你知道世界上正在发生什 么、什么AI 产品有用户、什么国家的用户喜欢什么样的产品、什么 AI 产品赚钱。 

## 第二个信息源：TAAFT
网址：[https://theresanaiforthat.com/](https://theresanaiforthat.com/)  
我推荐它的理由如下：  
- 1、它是全世界最大的 AI 应用导航产品，收录的产品比 Toolify 更全。
- 2、支持自然语言搜索。你不需要知道产品名字，只需要描述功能，就能搜索到提供相关功能的 AI 产品。如下图所示。

---

# 第五部分：API新手入门
- 什么是API
- API中转平台
- 从API出发的抽象层面看待Al产品
- 程序调用API四要素
- 用Postman调试API

## （1）什么是APl?
APl就是Application   Programming    Interface  (应用程序编程接口)。  
简单理解：API就像餐厅的菜单。  
- 你不需要知道厨房怎么做菜  
- 你只需要看菜单，点你想要的菜  
- 厨房按照你的要求做好菜，端给你  

## （2）知名的API平台
- [https://openrouter.ai/](https://openrouter.ai/) 海外最大的一个，可以优先用
- [https://www.volcengine.com/](https://www.volcengine.com/)  (国内产品！这不是一个聚合平台，而是字节的火山引擎。适合小白。字节已经有全系模型，无论是大语言模型、生图、生视频，都是相对头部水平)
- [https://evolink.ai](https://evolink.ai)  文档写的最好，复制起来最方便

## （3）中转的API怎么工作?
OpenRouter.ai 是一个AI模型的"中转站",它提供API让你访问各种AI模型。  
实际流程：  
- 1.你发送请求：告诉OpenRouter 你想用哪个AI模型，问什么问题
- 2.OpenRouter处理：把你的请求转发给对应的AI模型
- 3.返回结果：把AI的回答返回给你

就像点外卖：  
- 你：顾客(开发者)
- OpenRouter:  外卖平台 (API 服务商)
- 各种AI模型：不同的餐厅 (Claude、GPT-5、nana-banana等)

## （4）为什么要用API平台?

### 从API的角度看待Al产品
1. 🚀 简单的AI产品
    - 简单交互 + 单一API = 入门级产品
    - 专注于单一功能场景，通过简洁的用户界面调用特定API，降低用户学习成本，快速解决特定问题。
    典型案例：
    - ChatPDF - 文档对话工具
    - Notion AI - 智能写作助手
    - Grammarly - 语法检查工具

2. 🔧 复杂的AI产品
    - 个性化交互 + 多API串联 = 专业工具
    - 通过工作流设计将多个API有机结合，支持复杂业务场景，提供端到端的解决方案。

    实现方式：
    - Workflow型 - 如Zapier、n8n等自动化平台
    - Agent型 - 如Manus、Genspark、Lovart、等智能代理

3. 🎯 顶级的AI产品
    - 沉浸式交互 + 自有API生态 = 行业标杆
    - 拥有自主技术壁垒，构建完整的API生态系统，从基础能力到应用层面形成闭环，引领行业发展。

    代表产品：
    - OpenAI ChatGPT - 对话AI的行业标杆
    - Midjourney - 图像生成领域领导者
    - Anthropic Claude - 安全AI助手
    - 蝉镜数字人 - 数字人领域领导者
    - Runway - 视频AI创作平台  

### 如何用程序调用API？
调用所有API都一样，需要凑齐以下要素。  
只要凑齐以下要素，无论是人类程序员还是AI程序员，都可以一次性调试API成功。  
反之，如果API调用不成功，往往是这四个要求的一个或多个有问题。  
- 1.API KEY（有些平台叫令牌、有些叫API Secret）
- 2.API调用的示例代码
- 3.API调用的示例输入
- 4.API调用的示例输出
我们可以使用Postman，提前测试，「四要素」是否有问题。  

#### 演示：使用Postman调试大语言模型API 
为什么需要这一步？因为如果我们「在实际写代码之前」，就先把API调通，会对AI写代码增加很大的确定性。  
通过Postman的测试，我们可以「在实际写代码之前」，就集齐上文提到的「API调用四要素」。把四要素全部给到AI编程工具，大概率可以一次做对。  

本次航海主要用[这家](https://docs.evolink.ai/cn/api-manual/language-series/gemini-2.5-flash/openai-sdk/openai-sdk-quickstart)的预制菜，大家可以去这里看文档 -> https://docs.evolink.ai/cn/api-manual/language-series/gemini-2.5-flash/openai-sdk/openai-sdk-quickstart

先去自己注册创建API Key 或者临时用我们的，之前文档里找
https://docs.evolink.ai/cn/api-manual/language-series/gemini-2.5-flash/openai-sdk/openai-sdk-quickstart  

进去点击API，复制CURL示例代码。（注：这是四要素里的「示例代码」）  

打开 https://www.postman.com/  
- 登陆
- 点击 Send Request
- 点击 Import，把你刚才复制的CURL代码粘贴给它
- 粘贴后，界面如下
- 可以点击 Import Without Saving。 （点击Import Into Collection也可以）
- 点击 Headers，把里面的 $OPENROUTER_API_KEY 改成你真实的KEY
  + （注：这是「四要素」里的「API KEY」）

- 点击Body，在里面修改你实际的「请求」（Request Body）。
  + （注：这是「四要素」里的「示例输入」）

注意：
- 1.你也可以不修改，直接用给的默认值。
- 2.格式是JSON格式。如果不明白什么是JSON，可以问问ChatGPT-5。
点击Send，就可以看到API的返回结果了。包括「状态码」和「返回内容」（Response Body）  
（注：这是「四要素」里的「示例输出」）  

Postman有多种形态，包括网页版、电脑客户端、Cursor插件等等。我建议新手用网页版Postman，https://www.postman.com/。  
因为在网页版上，我们可以借助Dia等优秀的浏览器，帮助我们更好的学习。如下图所示。  

【重要】构造API四要素，保存下来  

调试完成后，构造我们需要的完整API说明备用，后面的课程会用到。请不要复制我的！你自己完成。
你可以参考我的格式：  
- API 代码 （curl代码）--上文已经讲了。
- API Key --上文已经讲了。
- API示例输入 (postman请求的body)
- API示例输出 (postman返回结果里的body)

构造后是这样。你找一个地方存起来，推荐飞书文档或者其他笔记软件。
```JSON
## API 代码 （curl代码）
curl https://openrouter.ai/api/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -d '{
  "model": "google/gemini-2.5-flash",
  "messages": [
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "What is in this image?"
        },
        {
          "type": "image_url",
          "image_url": {
            "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/dd/Gfp-wisconsin-madison-the-nature-boardwalk.jpg/2560px-Gfp-wisconsin-madison-the-nature-boardwalk.jpg"
          }
        }
      ]
    }
  ]  

}'

## API Key
粘贴你自己的KEY

## API示例输入 (postman请求的body)
{
  "model": "google/gemini-2.5-flash",
  "messages": [
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "What is in this image?"
        },
        {
          "type": "image_url",
          "image_url": {
            "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/dd/Gfp-wisconsin-madison-the-nature-boardwalk.jpg/2560px-Gfp-wisconsin-madison-the-nature-boardwalk.jpg"
          }
        }
      ]
    }
  ]
  
}

## API示例输出 (postman返回结果里的body)
{
    "id": "gen-1760339238-BG4KZ6dgEfrjoMCRwMlQ",
    "provider": "Google AI Studio",
    "model": "google/gemini-2.5-flash",
    "object": "chat.completion",
    "created": 1760339238,
    "choices": [
        {
            "logprobs": null,
            "finish_reason": "stop",
            "native_finish_reason": "STOP",
            "index": 0,
            "message": {
                "role": "assistant",
                "content": "This image shows a **wooden boardwalk cutting through a vibrant green field under a wide, blue sky with scattered clouds**.\n\nHere's a breakdown of the key elements:\n\n*   **Sky:** The upper portion of the image is dominated by a bright blue sky with numerous white and light grey clouds, some stretched thinly, others forming more distinct shapes. The overall impression is good weather.\n*   **Field/Meadow:** A vast expanse of lush, green grass fills the majority of the lower image. The grass appears tall and somewhat wild, suggesting a natural or semi-natural landscape rather than a manicured lawn. The sunlight catches the blades of grass, highlighting their green color.\n*   **Boardwalk:** A light-colored wooden boardwalk stretches from the bottom center of the image and recedes into the distance, appearing to curve slightly to the right. It provides a clear path through the tall grass. The planks show some signs of age or weathering.\n*   **Trees/Shrubs:** In the middle ground, on either side of the field and further along the horizon, there are clusters of trees and bushes. On the left side, the trees are predominantly green, while on the right, some of the bushes have reddish-brown foliage, possibly indicating a different species or seasonal color.\n\nThe image has a bright, natural, and inviting atmosphere, suggesting a peaceful walk through a natural landscape.",
                "refusal": null,
                "reasoning": null
            }
        }
    ],
    "usage": {
        "prompt_tokens": 265,
        "completion_tokens": 287,
        "total_tokens": 552,
        "prompt_tokens_details": {
            "cached_tokens": 0
        },
        "completion_tokens_details": {
            "reasoning_tokens": 0,
            "image_tokens": 0
        }
    }
}
```

**演示：使用Postman调试图片生成模型API**

下面以火山引擎 https://www.volcengine.com/ 的Seedream模型为例。  
Seedream模型是世界一流的图片类AI模型，如果是文字转图片还是图片编辑，都很能打，不亚于Google Nano Banana。  
我们注册、登录火山引擎，到首页，点击选择 豆包·Seedream模型。 点击后，它会带我们来到这个地址 https://www.volcengine.com/experience/ark?launch=seedream。  
- 右上角接入
- 创建API，如果好了直接复制
- 复制到postman运行
- 找两张图片，一张是电商模特照，一张是衣服
- 写提示词 

```Plain Text
让图片1里的人穿上图片2的衣服
```

https://pic1.zhimg.com/v2-1b2e5b5432e2ea5b76abbeff63cc5ac0_1440w.jpg  
https://www.syq666.com/file/upload/202009/09/17344612749.jpg  

信息卸完妆，应该长这样，丢去postman，打开import粘贴  
```SQL
curl --request POST \
  --url https://api.evolink.ai/v1/images/generations \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '{
  "model": "doubao-seedream-4.0",
  "prompt": "让图片1里的人穿上图片2的衣服",
  "image_urls": ["https://pic1.zhimg.com/v2-1b2e5b5432e2ea5b76abbeff63cc5ac0_1440w.jpg",
  "https://www.syq666.com/file/upload/202009/09/17344612749.jpg"]
 
}'
```

evolink是异步返回的。  
看文档，拿这个taskid去调结果。  
https://docs.evolink.ai/cn/api-manual/task-management/get-task-detail  

```Plain Text
curl --request GET \
  --url https://api.evolink.ai/v1/tasks/task-unified-1763611880-q3ugnj5v \
  --header 'Authorization: Bearer <token>'
```

结果在这里https://ark-content-generation-v2-cn-beijing.tos-cn-beijing.volces.com/doubao-seedream-4-0/0217636118811992a9fb38b620c73fa572da26e86a1db91c02e27_0.jpeg?X-Tos-Algorithm=TOS4-HMAC-SHA256\&X-Tos-Credential=<REDACTED>\&X-Tos-Date=20251120T041136Z\&X-Tos-Expires=86400\&X-Tos-Signature=<REDACTED>\&X-Tos-SignedHeaders=host  

大航海的朋友们，是不是这是你做的第一个AI API产品开发？以前都是在用别人的，现在通过API也可以自己做了  

---

# 第六部分：第一个AI产品-吵架包赢

使用 v0.dev 完成 。
💡首先构思完整的 Prompt。
**要点 1：没有歧义**
说人话就好。核心追求是：没有歧义。
**“没有歧义”的意思是，任何人看着你这一段话，都不会有不同的理解。**
如果你跟人说“我要一个吵架包赢神器”，这是一次有很大歧义的沟通。人家可能会问，界面长啥样？具体有哪些按钮？是怎么吵架的、打字吵还是电话吵还是当面吵？ 等等等等。
同样，“我想要界面设计高端大气上档次”，也是一个非常有歧义的沟通，每个人都会有不同的理解，我们应该避免这样的沟通。 当然，也有例外： 在某些场景下，你需要 AI 发挥创造力，那么你可以故意使用有一定歧义的话。
总的来说，我们可以分不同的角度，从多方面去降低歧义。

**要点 2：强调使用的技术栈用到 Next.js(App Router) + TypeScript + TailwindCSS + shadcn/ui**
为了避免做得太重，也可以强调一句“暂时不需要用数据库”。
这是为了后续我们继续打磨的方便。

当你写好 Prompt，你可以发给程序员朋友（如果你有的话），让他帮你看看你写得是否有歧义。
如果没有程序员朋友，那你可以发给 AI（比如 ChatGPT），问它的意见。直到修改得没有歧义。就简单问它“以下这段 prompt，有没有歧义？是否足以让程序员开工？“ 就可以了。
如果报错，你可以点击fix with v0，往往能自动修复。
下面我的prompt，如果有你看不懂的部分，你先直接照抄，不要改。只改你能看懂的部分。
就是上次的作业3里面的第1题。

---

# 第七部分：第二个AI产品-哄老板模拟器  
就是上次的作业3里面的第2题
演示要点:
- 飞书完成需求文档
- AI完善需求
- AI可视化需求
- v0.dev 完成产品MVP
- 部署到Vercel
- Vercel排查问题

## **（1）完成需求文档初稿**
要点：
- 1.说清楚，让任何人看都没有歧义。越详细越好。
- 2.多花时间，写需求环节多花10分钟，以后可以省好几小时。
你可以分别从产品需求、技术要求、设计要求等等多个角度去描述你的需求。
如果还能给出参考图（你甚至可以在纸上画），就更好了。这也是为了消除歧义。
记得挑选一款合适的API。（我们仍然采用的是https://docs.evolink.ai/cn/api-manual/language-series/gemini-2.5-flash/openai-sdk/openai-sdk-quickstart）

操作建议：
- 如果你是新手 你可以第一次直接复制我的。跑通。
- 然后，你可以尝试新建聊天，重新写一个需求。最好能稍微做修改，适当发挥你的创造力。比如，如果你是女生，考虑下为你男朋友定制一个，专门哄你开心的模拟器？其中语言风格、对话场景，都更像你。
- v0不适合做复杂项目，请你先跑通，代码能运行、没有明显的bug，就继续学后面。产品细节可以到Cursor里打磨。

以下是我的prompt，你可以直接复制参考。
> 我想要做一个哄哄模拟器，但是不针对女朋友、而是针对老板，请帮我设计「极简MVP版」需求文档。 
> 
> 请你先调研什么是“哄哄模拟器”，了解他的所有功能。
> 
> ##产品需求
> 
> 1.AI模拟老板，用户通过选择题的方式来应对这些场景。老板的满意值默认是0分，用户需要在10次问答之内，把老板的满意值刷到100分。
> 
> 2.有四个场景可以让用户选择：
> 
> a.你今天约客户在公司开会，但是你迟到了两小时，老板很生气。
> 
> b.你连续一周没有发日报。
> 
> c.老板昨天晚上有紧急的事情找你，发微信，你没有及时回复。
> 
> d.老板认为使用AI工具可以提效1000%，而你使用AI工具只提升了10%
> 
> 3.用户选择一个场景后，程序通过大模型接口自动生成后续题目和选项。“题目”代表老板说的话，“选项”表示用户打算如何回复老板。
> 
> 4.选项：每次生成6个选项，有好有坏，有不同的分值（分值不要展示给用户看，也不要通过任何方式提示用户不同选项的潜在影响），对老板的情绪造成不同影响。后续题目需要与之前的对话有连贯性，模仿同一个连续的对话。 2个是加分项，4个是减分项。减分项里需要设计个别回答足够奇葩、好笑。选项如果超过一行，需要换行。
> 
> 5.界面：界面应该像微信私聊的界面，老板说的话出现在左侧，用户说的话出现在右侧。对话的两方，分别需要做一个头像，你可以用SVG模拟。要越像微信越好。
> 
> 6.题库：不需要预先生成题库，而且根据每次用户的回答（选择），通过大模型API，动态生成下一题。不能出现重复的题目，老板每次新说的话，应该是根据前面的回答，重新生成、不重复的问题。
> 
> 7.文风俏皮，搞笑，给职场人轻松的感觉。
> 
> ##界面要求
> 
> 8.VI绿色为主色
> 
> 9.界面需要高端大气，苹果公司的设计风格
> 
> 10.尽可能增加动效
> 
> 11.注意界面适配不同的分辨率，保证使用电脑和使用手机浏览器，都美观协调。
> 
> ##技术栈
> 
> 12.技术栈是Next.js(App Router)、TailwindCSS、shadcn/ui
> 
> 13.你需要用到大模型API，请使用这个接口 https://openrouter.ai/google/gemini-2.5-flash， 详细API信息见下面
> 
> #API
> 
> 【复制上面课程构造的API四要素】
> 
> 

## （2）用AI完善需求文档（可选）
注意：必须在「你自己手写的需求、已经足够详细、完全没有歧义」的前提之下，再进行。否则AI会越改越乱。  
如果你想打磨需求文档，可以先发给ChatGPT-5-Thinking，询问它的意见。  
把AI当成你的产品合伙人。  
AI会给你提出很多很多的意见，帮助你把需求描述得更加清楚。  
经过几轮沟通后，请你重新整理你的需求文档。  
保存你最终生成需求文档prompt。  

## （3）需求文档可视化 （可选）
这是一个可选步骤！ 我比较喜欢做这一步，因为方便我自己理解需求，也方便找朋友讨论询问意见。  
把需求文档，用Claude-sonet-4.5进行可视化。  
然后会变成这样。  
如果觉得哪里不好，可以继续聊天，让它修改。  

## （4）用 v0.dev 完成产品MVP

打开：https://v0.dev

把需求文档复制到v0里，回车  
（如果你有可视化的需求文档，也可以把它作为图片，放进去，方便它理解）。  
v0会提示我们，输入API-Key  。（有可能刚开始就提示，也有可能最后再提示）。  
如果遇到问题，点击**Fix with v0** 按钮 ，让v0自动修。  
一般来说，遇到1～2次问题，都是正常的。 如果你遇到了超过5次问题、点了5次fix with v0，都还没有修好。那么，可能是你最初的产品需求prompt不够明确，请重新编辑产品需求，然后打开新窗口，重新聊。  

**当程序运行稳定后，你可以点击V0最左侧面板****Design按钮****，对****元素样式进行微调****。**

在V0.dev测试好以后，点击右上角的**Deploy**（新版按钮叫Publish），可以部署到vercel。新版按钮叫**Publish**。  
*注意：vercel默认域名，需要合理配置网络环境，才能打开。*  
配置你的域名，就可以访问了。  

## **（5）在Vercel中排查问题**  
有可能会出现一种情况：你的代码在v0中预览运行，毫无问题；但是部署到vercel后，就出现问题了。  
这个时候，可以用Vercel的日志（Logs）功能进行排查。

在导航栏里面输入vercel.com，因为之前有链接过，所以一打开就如下图所示：
- 选中你的项目，点击Logs，看看是否用红色的报错日志。
- 可以点击日志，复制出来问ChatGPT，从而定位到具体的问题。
注意：由于ChatGPT不知道你全部代码，你可以先问它可能的方向，然后拿着它的回答，到Cursor里尝试。

---

# 第八部分：打通V0/GitHub/Vercel
- 线下演示要点
- Github基础知识
- Vercel基础知识
- 演示打通v0/Github/Vercel

## （1）GitHub 基础知识讲解
一句话了解什么是GitHub：  GitHub是代码的网盘  
在开始实际操作前，我们先了解几个基本概念。别担心，我会用生活中的例子来解释：
- 仓库（Repository）：就像一个特殊的文件夹，里面包含了你的项目文件和所有的修改历史。
    - 生活例子：想象它是一个魔法相册，不仅保存了最新的照片，还记录了每张照片所有的修改过程。
- 提交（Commit）：相当于保存一个新的版本，并添加说明。
    - 生活例子：就像在写日记，"今天我修改了第三段的错别字，并添加了一个新角色"。
- 分支（Branch）：同一个项目的不同版本线。
    - 生活例子：想象你在写一本书，不确定结局应该是大团圆还是悲剧，所以你复制了一份手稿，在两个版本上分别尝试不同的结局。
- 拉取请求（Pull Request）：请求把你的修改合并到主项目中。
    - 生活例子：你在朋友的食谱上做了改进，然后问："嘿，我加了点香料，你要不要也加到你的食谱中？"
- 克隆（Clone）：复制一份仓库到你的电脑上。
    - 生活例子：借一本书回家，你可以在家里看和做笔记，之后再把你的笔记分享给大家。
- 推送（Push）：把你本地的修改上传到 GitHub。
    - 生活例子：把你修改后的食谱发给所有的朋友。
- 拉取（Pull）：从 GitHub 上下载最新的修改。
    - 生活例子：从群聊中获取朋友们最新分享的照片。
为了让你在本环节充分彻底的掌握 GitHub，让我们来学习 GitHub 的整个界面操作  
- Git 和 GitHub
    我们先来了解一下 Git 和 GitHub 是什么，有什么功能  
    先说结论，Git 和 GitHub 是两个东西，Git 是一个软件/工具/系统，GitHub 是一个网站/平台，GitHub 这个网站使用了 Git 这个工具。  
- Git 是一个分布式版本控制系统。  

    > 版本控制系统（version control system）像个数据库，它会记录所有对项目文件的更改（比如一个文件，前天加了三段文字，昨天删了一句话，今天改了几个词，这三个版本历史都能保存下来）。 版本控制系统不仅可以应用于软件源代码的文本文件，而且可以对任何类型的文件进行版本控制。
    > 
    > 
    > 
    > 使用版本控制系统可以协同合作（多人编辑文件或代码而不出错），版本存储（你改动的每一版本都保存下来，如果改错可以回到之前的版本，如果想加上删除的内容也可以返回去找，也可以对比现在和之前的版本，看改了什么），文件备份（服务器和本地都有完整的历史版本，如果服务器坏了，本地还有一份完整的历史记录）。
    > 
    > 

    总之， Git 可以避免文件丢失，改错，多人合作不同步导致的后果 。

- GitHub 是通过 Git 进行版本控制的软件源代码托管服务平台，可以理解成放代码的地方，但往上放代码时用 Git 进行了版本控制。也就是 GitHub 使用了 Git 完成版本控制，下面来看看 GitHub 有哪些有用的功能！

    > 代码托管：可以单纯地把它当成一个网盘放你的代码，同时使用 Git 功能记录你的代码历史。当然除代码外还能放其他文件。
    > 
    > 学习优秀的开源项目：学习别人优秀的源码，写代码之前看别人是怎么写的（比如写作业的时候参考参考），看论文也可以上 GitHub 找源代码，还能找一些开源的软件，插件用。
    > 
    > 当资料库：可以查资料，GitHub 上有总结好的面试宝典，入门指南，技术分析，论文合集，课程资料等。这些博客、公众号上有的内容 GitHub 上也有，还可能更全。
    > 
    > 多人协作：多个人要一起写个程序，一起写本书，一起翻译一篇文章等，用 GitHub 可以管理项目保证你们的文件同步，写好后提交合并成一个完整的项目。
    > 
    > 搭建博客：基于 GitHub Pages 搭建属于你的博客，你可以随心所欲的定制自己的样式，这是一个属于你的空间。
    > 
    > 社交：就像微博、知乎一样，在这个网站你可以关注（following）别人，也可以有自己的粉丝（followers），看到好的开源项目可以给他点赞（star），你有啥想法还可以给这个项目改进改进（fork）。
    > 
    > 个人简历：如果你的 GitHub 上有不错的项目，或者你改进过别人的项目，这些都能反映到你的账号上。GitHub 一定程度可以反反映你的能力，如果你的项目点赞多（star），还有很多粉丝关注（followers），你就像个大 V 一样，这就是你的另一份简历。
    > 
    > 写作：GitHub可以写电子书。有一款叫Gitbook的专门用于写电子书的产品，也是依附于GitHub功能的。
    > 
    > GitHub 能做的还远不止这些，等待你的探索发现！
    > 
    > 

注册  
打开这个网址 https://github.com/，如果没有登陆的话，就会看到下面的主界面。  
首先，Sign in 用来登陆，Sign up 用来注册账号。  

登录  
当你有账号后，你就可以登陆啦。  
登陆是点击上面任意页面的 Sign in 按钮，进入下面这个界面（登录网址：https://github.com/login）。  
输入用户名或邮箱，密码，点击 Sign in 或者回车即可。  
目录展开的按钮，我们会用到的功能如下：  
- Home ：进入你的 GitHub 主页，查看动态、推荐项目、关注人的更新等。  
- Projects ：项目管理工具。可以用看板（类似 Trello）方式管理任务、进度和优先级，适合团队协作。  
- Repositories 区域 ：显示你常用或最近访问的代码仓库（项目），点击可以快速进入对应项目。  
搜索框，和搜索引擎一样用来搜索（搜源码，搜资料）。  
新建，初期常用的是新建仓库 New repository。  

再来看看下面的一大块。
- 左边是你的项目。
- Repository：翻译为仓库，也是你的项目。你可以理解成一个大的文件夹，或者笔记本。一个项目对应一个 Repository。
- 中间是 Home 和 Feed 功能，用于帮助你快速了解项目动态、获取学习资源。
- Home 是你的个人工作台，聚合常用入口和学习资源，提升效率。
- Feed 是你的信息流，帮你追踪社区动态、发现新项目，保持技术敏感度。

右侧的“Latest changes”和“Explore repositories”用来了解发现优质开源项目  
Latest changes（最新变化） ：可以第一时间看到 GitHub 推出的新特性、修复的 bug、重要的安全提示等  
Explore repositories（探索仓库） ：这里会推荐一些优质、热门或与你兴趣相关的开源项目（Repository）  

**个人界面**
右上角那个头像就是个人  
- 1.点击个人头像，展开个人目录
- 2.个人目录详情
    目录展开后，我们会用到的功能  
    > Your profile：查看和编辑你的 GitHub 个人主页，包括头像、简介、项目展示等。
    > 
    > Your repositories：快速访问你拥有或参与的所有代码仓库（项目）。
    > 
    > Your projects：查看和管理你创建或参与的项目管理面板（Project），用于任务规划和进度跟踪。
    > 
    > Your stars：查看你“收藏”过的项目（Starred repositories），方便以后快速找到感兴趣的开源项目。
    > 
    > Your organizations：查看你加入的所有组织（Organization），适合团队或公司统一管理多个项目和成员。
    > 
    > GitHub 官方支持区域
    > 
    > Settings：进入个人设置页面，管理账号信息、安全、通知、API 密钥等。
    > 
    > Sign out：退出当前 GitHub 账号，安全登出。
    > 
    > 

**项目界面**
下面我们看看项目界面。  
我们使用 GitHub ，无论存放东西，还是查资料，主要都是看自己或别人的项目/仓库，所以这个界面一定要熟悉。  
你可以通过搜索项目、点击别人的界面、推荐页面打开一个项目。  
我们以 Python 为例介绍界面，你可以在搜索框输入 Python 搜索，选择第一个项目，看点赞数就知道它是最欢迎的一个。  
点进去就是项目/仓库界面啦，我们认识一下主要功能。  
首先项目标题的一条我们可以看到这个仓库的信息，像关注点赞都是按钮，点击可以看具体的人。
这里涉及到两个新词语。  
- Watch：关注观察 ，也就是你既可以关注（follow）一个人，也可以关注（watch）一个项目，你关注内容的动态都会显示在主页面。
- Fork：直译是刀叉，它是指将 GitHub 的某个特定仓库（所有文件）原封不动地复制到自己的账户下。比如你想改进这个项目，加点儿自己的东西，就可以复制一下整个仓库再修改，但是不影响原作者的仓库，你点击 Fork 就能复制。
最上方是标签页，比如默认的一个标签页 Code 就是展示代码的页面；如果你想看别人提的问题就点击 Issues 页，也许你遇到的问题别人提过并且解决了；有的人想参与这个项目，他改好后就向作者发起了 Pull Requests，希望作者接受他的改进，点进去可以看谁提交过什么样的改进，作者是否采纳。  

下面这个主要部分就是仓库里的东西了，你可以看到就是一个个文件夹或文件，里面可能是代码文件，也可能是其他文档，图片什么的。  
点击可以看，你也可以点击 Clone or downloads 下载到本地，具体学习。  
滑到最下面，可以看到一个叫 README.md 的一段文字，仔细看，它就是仓库里的一个文件，只不过展示出来了。它就像产品说明书，或者是一个介绍页，告诉你这个仓库的有关信息，让你对仓库有了简单的了解。  
以后你要建个仓库（Repository），为了方便别人了解，也要写这样的文件。  

## （2）Vercel是啥？
一句话了解什么是Vercel：  Vercel是网站的自动发布机器！  

## （3）打通v0.dev/vercel/Github
在刚才v0.dev的界面，点击下图所示的Github图标、选择你的Git账号，然后输入这个repo的名字，我们假设叫做“v0-blabla”。  
选择main作为默认分支 (Set Active Branch)。  
注意，由于v0该功能还不够稳定，你有可能会遇到下面两种情况。  
- 1.Select a Branch的时候，下拉菜单中没有出现“main”。
    - a. 解决方案：自己输入“main”
- 2.点击后提示Fail to Load Github
    - a. 解决方案：打开你的Github.com 你的个人页面，看看这个repo是不是已经存在了。如果已经存在，其实该步骤已经成功，只是v0提示得不对。
打开你的Github.com 你的个人页面，就可以看到这个repo了。  
我们可以观察一下repo地址的构成：https://github.com/用户名/仓库名。  

打开 vercel.com，用和你刚才登录v0.dev所使用的同款的Github账号登录，会发现，刚才我们的项目、已经和github的仓库绑定了。  
我可以回到v0.dev 继续打磨我的产品。  
*备注：细节打磨在cursor里更好，大家不是全程v0的，记住了啊。*  
改完后，再次Deploy。  
你会发现，这次和上次不一样：不仅上线地址更新、而且Github里的代码仓库也更新了，有一笔新的代码的提交。  

## （4）域名连接  
找到真的项目再去注册啦，选域名如果没有手感，不要花大价钱买，理论上超过10刀你都可以来问问  
任务：
- 1.注册一个心仪的域名，用户访问域名就可以看到你的产品！
- 2.在 Cursor 里提交代码更改，立即上线最新版本！

### 域名讲解
#### **A. 域名是什么？**
域名就像是你网站在互联网上的"门牌号码"。想象一下，如果互联网是一座巨大的城市，那么每个网站就是这座城市里的一栋建筑，而域名就是这栋建筑的地址。当人们想要访问你的网站时，他们只需要在浏览器中输入这个域名，就能直接找到你。  
例如，你可能经常使用的网站域名有：baidu.com（百度）、taobao.com（淘宝）、bilibili.com（哔哩哔哩）。  
没有域名，人们就需要记住复杂的 IP 地址（如193.168.1.1）才能访问你的网站，这显然不够友好和专业。  

#### **B. 域名的组成部分**
一个完整的域名通常包含几个部分，以shop.example.com为例：
- 顶级域名（TLD，Top-Level Domain）：最右侧的部分，如.com、.org、.cn等 
- 二级域名（Second-Level Domain，SLD）、主域名：中间部分，如example    
*你注册购买的域名，从学术意义上讲叫做二级域名。我们一般也称为“主域名”。*

*在中文世界大家日常使用里，常常把“主域名”称为“顶级域名”，其实是不正确的。不过大家已经习惯这么说了，不影响日常交流。为了避免歧义，我主张讲它称为“主域名”。*

- 三级域名（Subdomain）、子域名：最左侧的部分，如shop 。 
*也有人习惯将"www"这个子域名，当成主域名来用。得到类似于**www.example.com** 的效果。*

不同的顶级域名有不同的含义和用途：
- .com：最常见，适合各类商业网站
- .org：通常用于非营利组织
- .edu：教育机构专用
- .gov：政府部门专用
- .cn、.jp：国家或地区专用
- .io、.dev：.ai常被技术类网站使用
- .shop、.store：适合电商网站

#### **C. 如何选择适合自己的域名？**
选择一个好域名就像给你的网站起一个好名字，应该考虑以下因素：
- 1.简短易记：越短的域名越容易被记住，如apple.com比applecomputersinc.com更好
- 2.相关性：与你的网站内容、品牌或名字相关
- 3.易于拼写：避免使用容易拼错的单词或太长的组合
- 4.避免歧义：注意域名的不同解读方式（例如expertsexchange.com可能会被误读）
- 5.考虑关键词：包含相关关键词有助于搜索引擎优化
- 6.考虑长期使用：选择一个你能长期使用的域名，避免频繁更换

对于初学者项目，如果你的理想域名已被注册，可以考虑：
- 使用不同的顶级域名（如.net、.io、.dev代替.com）
- 添加前缀或后缀（如my-、get-、-app）
- 使用相近的同义词

记住，一个好的域名应该是你网站身份的延伸，能够帮助用户记住并找到你。  

### **域名购买**
#### **A. 使用域名搜索工具查询可用域名**
在购买域名之前，你需要先确认你心仪的域名是否已被他人注册。互联网上的域名是独一无二的，就像每个人的身份证号码一样，不可能有两个完全相同的。  

#### **B. 推荐工具：Instant Domain Search**
这个工具的优势在于：
- 即时反馈：当你输入时就能立即看到结果，不需要等待
- 替代建议：如果你想要的域名已被注册，它会推荐类似的可用域名
- 多种顶级域名：可以同时查看多种后缀（如.com、.net、.org 等）的可用性
- 价格估算：显示不同域名的预估价格

#### **C. 如何使用域名搜索工具：**
- 1.打开 Instant Domain Search 网站
- 2.在搜索框中输入你想要的域名（不需要输入.com 等后缀）
- 3.系统会立即显示该域名在各种后缀下的可用状态
- 4.绿色表示可注册，红色表示已被注册
- 5.浏览推荐的替代域名，可能会有更好的选择

#### **D. 从哪里购买域名**
找到心仪且可用的域名后，你需选择一个域名注册商进行购买。  
域名注册商是经过授权可以销售和管理域名的公司。  
推荐平台：Namecheap  

Namecheap 的优势：
- 价格实惠：相比其他大型注册商，价格通常更便宜
- 免费隐私保护：提供免费的 WhoisGuard 服务，保护你的个人信息
- 简单易用：操作界面友好，适合新手
- 客户支持：提供 24/7 的客服支持
- 自动续费选项：可设置自动续费，避免域名过期

域名价格与注意事项：
- 常见域名（如.com）首年价格通常在 60-100 元人民币
- 注意查看续费价格，有些平台首年优惠但续费较贵
- 大多数域名需要按年付费，可以选择一次性购买多年
- 部分特殊域名（如.io、.app）价格会更高
- 查看是否包含隐私保护服务，保护你的个人信息不被公开

### **域名连接到你的网站**
首先在vercel中打开，用v0创建的项目，接下来按照以下顺序进行
- vercel 后台，setting -> domain
- 点击 **add domain**，输入购买的网址
- 选择第二项 (DNS相关 A)
- 打开 namacheap，在购买的域名界面点击 MANAGE
    - 更改 DNS 配置
    - 删除默认的内容
- 返回 vercel，复制相关信息
- 回到 namacheap，进行填写
- 点击保存，即可等待自动刷新
- 在 Vercel 中添加自定义域名
    - 设置 DNS 记录
    - 验证域名所有权
---

# 第九部分：Next.js
## （1）为什么要选择Next.js
一句话总结： Next.js 特别适合小团队、一人公司、Vibe Coding，因为它是被使用最广泛的全栈框架。  
我发现，从2023年起，新冒出头的AI产品，超过80%都是Next.js做的！  
包括chatpdf.com 这种小团队产品，也包括lovable.dev 这样的大团队产品！  

为什么会出现这种情况呢？

在以前的互联网公司，我们提到“程序员”的时候，至少包括三种不同的程序员： 前端程序员、服务端程序员(后端程序员)、算法程序员。 他们一般分属于三个不同的团队。他们一般在产品经理/项目经理的管理下，进行协同工作。

对于大公司来说这很好。但是对于小公司、一人公司来说，这样的架构未免有点太臃肿。

这正是Next.js在今天大行其道的原因—— 在Next.js里，我们可以只用一种语言、一个项目，同时搞定前端开发和服务端开发。

未来三节课，我们要实现的功能
- 给现有项目增加一个博客中心
- 把博客中心替换成真实读取数据库
- 用户注册和登录功能
- 非登录用户/登录用户， 有不同的功能权限

Next.js新手入门三件事

## （2）操作流程
### **A. 理解Route/SSR/Data Fetching**
我们找到以前的项目，比如「吵架包赢」。
```Markdown
## 需求

我们要为这个项目添加「博客」功能。
首页顶部右上角出现导航栏 - 博客。

## Route 路由

/blog - 这里是博客列表的地址
/blog/[id] - 这里是单篇博客的地址，显示博客的一切内容


## 渲染方式 

SSR，服务端渲染

## 数据来源

使用 https://jsonplaceholder.typicode.com/guide/  的API数据
```

出现的结果如下:

- 让我们仔细查看代码、博客的URL，理解Route的概念

- 让我们仔细查看代码中关于数据获取部分，理解数据获取和SSR的概念

### B. Next.js 的路由（Route）

在 Next.js 中，文件夹结构就是网站的路由结构。

**基本路由:**

- app/blog/page.tsx        → 访问 /blog

- app/about/page.tsx       → 访问 /about

- app/contact/page.tsx     → 访问 /contact

**动态路由:**

图中的 \[id\] 文件夹是动态路由：

- app/blog/\[id\]/page.tsx   → 访问 /blog/1、/blog/2、/blog/999...

\[id\] 是一个占位符，可以匹配任何值：

- 用户访问 /blog/1，id = 1

- 用户访问 /blog/999，id = 999

### **C. SSR 服务端渲染**

什么是 SSR？

传统网页的两种渲染方式：

客户端渲染（CSR）

- 浏览器下载空白 HTML

- 浏览器下载 JavaScript

- JavaScript 运行后才显示内容

→ 用户要等待，SEO 不友好

服务端渲染（SSR）

- 服务器先获取数据

- 服务器生成完整 HTML

- 浏览器直接显示内容

→ 用户立即看到内容，SEO 友好

怎么理解「SEO友好」？是指页面内容可以被搜索引擎的爬虫阅读和理解。

SEO 友好 = 让搜索引擎容易找到、看懂、放心推荐你的网站。

### D. 数据获取（Data Fetching）

图中的代码展示了如何在服务端获取数据：

**两个数据获取函数**

// 获取博客文章

async function getPost(id: string) \{

const res = await fetch(`https://jsonplaceholder.typicode.com/posts/${id}`, \{

cache: "no-store",

\})

return res.json()

\}

// 获取作者信息

async function getUser(userId: number) \{

const res = await fetch(`https://jsonplaceholder.typicode.com/users/${userId}`, \{

cache: "no-store",

\})

return res.json()

\}

**页面组件使用数据**

export default async function BlogPostPage(\{ params \}: \{ params: \{ id: string \} \}) \{

// 1. 获取文章数据

const post = await getPost(params.id)

// 2. 获取作者数据

const author = await getUser(post.userId)

// 3. 渲染页面

return (

\<div>

\<h1>\{post.title\}\</h1>

\<p>\{post.body\}\</p>

\<AuthorCard \{...author\} />

\</div>

)

\}

### E. 工作流程

用户访问 /blog/1 时发生了什么：

1. Next.js 读取 params.id（值为 "1"）

2. 服务器调用 getPost(1) 获取文章数据

3. 服务器调用 getUser(作者ID) 获取作者数据

4. 服务器生成完整 HTML

5. 浏览器显示完整页面（图3）

**关键概念**

async/await

// 等待数据返回后再继续执行

const post = await getPost(params.id)

cache: "no-store"

fetch(url, \{ cache: "no-store" \})

// 每次都获取最新数据，不使用缓存

params 参数

\{ params: \{ id: string \} \}

// Next.js 自动把 URL 中的 \[id\] 传给组件

**数据来源：JSONPlaceholder API**

这是一个免费的测试 API：

- 获取所有文章：https://jsonplaceholder.typicode.com/posts

- 获取单篇文章：https://jsonplaceholder.typicode.com/posts/1

- 获取用户信息：https://jsonplaceholder.typicode.com/users/1

**总结**

在Next.js中

- 1.文件夹结构 = 路由结构

- 2.\[id\] = 动态路由，可匹配任何值

- 3.SSR = 服务器先生成 HTML 再发送给浏览器

- 4.async/await = 在服务端获取数据后再渲染

### F. 理解Components

完成后，请阅读代码，理解组件(components)的意思。

**什么是组件（Components）？**

想象搭乐高积木：你不会把整个城堡做成一大块，而是先做好门、窗户、塔楼这些小部件，然后组装起来。

组件就是网页的"小部件"。

图中的三个组件：

- author-card.tsx（作者卡片）

    - 用途：显示作者信息

    - 包含：姓名、用户名、邮箱、电话、网站

- blog-card.tsx（博客卡片）

    - 用途：显示博客文章预览

- navigation.tsx（导航栏）

    - 用途：网站顶部菜单

**为什么用组件？**

- **可重复使用：**有100个作者要展示，只需调用 AuthorCard 组件100次

- **易于维护：**想改所有作者卡片的颜色，只需在 author-card.tsx 改一次

- **团队合作方便：**不同人负责不同组件，互不干扰

**代码结构**

图中的 author-card.tsx 做了三件事：

> // 1. 定义组件需要什么数据（Props）
> 
> interface AuthorCardProps \{
> 
> name: string
> 
> username: string
> 
> email: string
> 
> phone: string
> 
> website: string
> 
> \}
> 
> 

> // 2. 创建组件
> 
> export function AuthorCard(\{ name, username, email, phone, website \}) \{
> 
> // 3. 返回 HTML 结构
> 
> return (
> 
> \<Card>
> 
> \<h3>\{name\}\</h3>
> 
> \<p>@\{username\}\</p>
> 
> \{/\* ...其他内容 \*/\}
> 
> \</Card>
> 
> )
> 
> \}
> 
> 

**如何使用**

> \<AuthorCard
> 
> name="张三"
> 
> username="zhangsan"
> 
> email="zhangsan@example.com"
> 
> phone="123-456-7890"
> 
> website="zhangsan.com"
> 
> />
> 
> 

刚才我们做的博客，完全是用了“假数据”。接下来我们改成用“真数据”。

把博客换成“真数据”我们需要三步：

- 第一步：在项目中集成Supabase

- 第二步：使用Supabase的数据库功能，建立数据表，并且写入一些博客内容

- 第三步：修改项目代码，使它从数据库中读取博客数据，而不再使用假数据

---



# 第十部分：数据库和Supabase



见昨天的内容[Supabase和注册登录\[含20251119作业\]](https://yunyinzhizao.feishu.cn/wiki/BAQVwbyFViPzrYk79IVcSsKInnh)



## 环境变量

我们怎么如何让代码操作数据库的呢？这里需要了解一个新的概念——环境变量。

环境变量就像你家的钥匙和密码——每个家庭（开发环境）都不一样，不能公开，也不能上传到GitHub。

为什么需要环境变量？

- 🔐 保护敏感信息（API密钥、数据库密码）

- 🌍 不同环境用不同配置（本地/测试/生产）

- 👥 团队协作时每个人配置不同

就拿刚才我们的项目来说，我们的V0是怎么连接上数据库、怎么使用我们的API的？

我们并没有这几把API KEY和数据库链接密码写到代码里，而是放到了环境变量里管理。

在V0的侧边栏中，可以打开Vars ，看到这些环境变量

如果我们要在本地开发，那我们我们需要在本地，也管理这些环境变量。



刚才我们用到的环境变量主要是Supabase的授权，我们可以在Supabase管理里，整体复制。

点击下图的**Manage**，可以看到所有环境变量。

并且它已经贴心的标识了，这些是用到.env.local里的。

我们点击右上角的复制，找个地方存下来，下次要用。

---



# 第十二部分：在自己的电脑上开发

你可能已经听说过Cursor/Claude Code等开发工具，它们都需要：在你自己上的电脑上开发代码，而不是使用v0。

在上一节课，我们已经打通了V0/Github/Vercel，接下来，我们把代码下载到本地（自己的电脑），为后续的Cursor开发做准备。

刚才提到一个词“本地”。什么叫“本地”？

**"本地" = 你面前这台电脑**

就像：

- 本地文件 = 保存在你电脑硬盘里的文件

- 云端文件 = 保存在网上（别人的服务器）的文件

把编程比作写作：

- 本地 = 用你电脑上的 Word 写文章，文件在你的电脑里

- 云端 = 用在线文档（如腾讯文档）写文章，文件在网上

## 为什么要强调"本地"开发

因为 Cursor/Claude Code 这类工具需要：

- 1.代码文件在你的电脑上

- 2.它们直接读取/修改你电脑上的代码

- 3.而不是像 V0 那样在浏览器里操作

简单说："本地"就是"在你自己的电脑上"，而不是在网页上或云端服务器上。

## 把代码克隆到本地

安装Github Desktop，软件下载地址： https://desktop.github.com/download/

使用你的GitHub账号登录。

打开上节课中，你的项目的Github仓库地址，点击用Github Desktop打开。

选择一个你电脑上的文件夹，存放代码。

克隆完成后，可以点击Open in Cursor，用Cursor打开，准备进入下一环节！

## 安装运行环境

在本地开发，我们需要在电脑上安装环境。

需要安装的内容是

- NodeJS

- npm

- pnpm

最好的方法：问ChatGPT-5，然后跟着做。



问ChatGPT-5

「我使用的电脑是Macbook Air M4， 正打算开发NextJS。 老师说需要安装NodeJS、npm、pnpm，请你告诉我如何安装。 要详细一点，因为我是小白，而且我不懂任何技术术语。我连这3个词是什么意思都不知道。」

（注：请根据你的电脑环境，对这个prompt做微调。如果不会，请教助教的帮助。）



### node 安装

后续我们会使用 Next.JS 框架开发，Next.JS 依赖 Node.JS 作为运行和构建环境，所以开发 Next.JS 项目必须先安装 Node.JS

访问 Node.JS 官网：https://nodeJS.org/en/download，下载安装包：

- Windows 系统选择 .msi 安装包

- macOS 系统选择 .pkg 安装包

- Linux 系统选择 .tar.gz 包

下载后，按照提示进行安装

验证安装：

打开 Cursor 终端，输入以下命令：

node -v

如果能看到版本号，说明安装成功

### git 安装

为实现代码的协作与版本管理，你需要安装 git，实现对不同代码版本的灵活管理

安装网址：https://git-scm.com/downloads

验证安装，在终端输入以下命令

git --version



初始配置，设置你的用户名称

> 配置用户名和邮箱
> 
> git config --global user.name "替换为你的名字"
> 
> git config --global user.email "替换为你的邮箱"
> 
> 
> 
> 查看配置
> 
> git config --list
> 
> 

pnpm 可以靠 Cursor 生成命令行安装



我们也可以尝试问ChatGPT，让它指引我们安装。

我构造的prompt如下：

> 我使用的电脑是Macbook Air M4， 正打算开发Next.js。
> 
> 老师说需要安装NodeJS、npm、pnpm，请你告诉我如何安装。
> 
> 要详细一点，因为我是小白，而且我不懂任何技术术语。我连这3个词是什么意思都不知道。
> 
> 

要点：详细描述你的要求，给到AI所有的背景信息。例如：你的电脑是什么、操作系统是什么。

ChatGPT的回答如下

https://chatgpt.com/share/684699f6-2254-8001-86ad-04aa40f13260



## **本地运行**

还记得上部分讲到环境变量吗？现在终于到了要用它的地方了！在本地建立一个 .env.local 文件，把环境变量粘贴进去。

等待本地环境(node/npm/pnpm)安装完成后，再打开Cursor。

如果你已经打开了Cursor，可能需要退出Cursor，再重新打开。

唤起Cursor的「终端」（Terminal）界面。

在Cursor的「终端」（Terminal）窗口里，输入并执行：

pnpm i    -----安装依赖

然后再执行：

pnpm dev   ------运行项目

就可以在本机 http://localhost:3000 访问到你的项目了。

看，这就是上一节课我们做的吵架包赢+博客功能！它已经在本地运行了！ 地址是http://localhost:3000 ，localhost的意思是本机。

如果遇到报错，不要慌，把报错日志复制，发给Cursor，可以让它帮你解决。



# 第十三部分：用Cursor继续打磨产品

演示要点

- 1.Cursor界面介绍

- 2.Cursor常见操作和设置

- 3.Cursor修改主题颜色

- 4.Cursor增加组件

- 5.推送代码到Github

- 6.继续使用V0(可选）

## （1）Cursor界面讲解

Cursor 界面主要分为以下几个区域：

作为编程小白，第一次打开代码编辑器可能会被各种面板和按钮吓到。别担心！下面我会用最通俗易懂的方式，带你彻底掌握 Cursor 的四大核心区域，让你像专业人士一样高效使用

### **侧边栏：你的项目控制中心**

📌 位置：编辑器最左侧的竖条区域（如果看不到，按 Ctrl+B / ⌘+B 显示）

**（1） 文件资源管理器（Explorer）**

功能：就像电脑上的文件夹，这里展示你项目的所有文件

必学操作：

- 点击📁图标展开/折叠文件夹

- 右键文件 → 可进行新建/删除/重命名

- 双击文件在编辑区打开

小白技巧：

- 项目一定要有清晰结构（如：src/ 放代码，images/ 放图片）

- 使用 New File 按钮创建文件时，要带上后缀（如 .JS 、.py ）

**（2） 搜索（Search）**

功能：快速找到项目中的特定内容

实战案例：

- 想修改"登录按钮"的代码但不知道在哪？

- 点击🔍图标 → 输入"登录" → 立即找到所有相关文件

高级技巧：

- 使用 \* 通配符（如 \*.css 只搜 CSS 文件）

- Ctrl+Shift+F（Win）/ ⌘+Shift+F（Mac）全局搜索

**（3） Git 版本控制**

功能：记录代码的每次改动（像游戏存档）

新手必会：

看到文件旁的 M 表示已修改，U 表示新文件

点击✔️图标 → 输入备注 → 提交更改

避坑指南：

提交前一定检查"Changes"里改动了什么

每天至少提交一次，避免代码丢失

### 编辑区：你的代码画布

行号：出错时会显示"第 X 行有错误"

语法高亮：不同颜色区分代码类型

代码折叠：点击 - 号可折叠函数/循环

小白必学操作：

基础编辑：

鼠标点击任意位置开始输入

Ctrl+/ （Win）/ ⌘+/ （Mac）快速注释代码

多光标编辑（神技！) : 

a.按住 Alt +鼠标点击（Win）/ ⌥ + 鼠标点击（Mac）

b.在多个位置同时输入相同内容

代码补全：

输入时自动出现提示 → 按 Tab 键确认

遇到不懂的 API，悬停鼠标看说明

### 终端：你的命令行助手

📌 位置：编辑器底部面板（按 Ctrl+` / ⌘+` 快速开关）

为什么要用终端？

- 运行程序（如 python app.py ）

- 安装依赖包（如 npm install axios ）

- 使用 Git 命令（如 git push ）

## （2）用Cursor继续开发V0上创建的项目

如何使用Cursor继续打磨呢？

- 1.确保代码已经被Github管理

- 2.同步环境变量到本地

- 3.在本地安装代码需要的环境

- 4.使用Cursor打开项目

所有步骤我们都已经讲过了，不记得的同学，记得复习前面的。

我们使用Cursor打开代码仓库，执行 pnpm i。

我们进行一些实操演练。

## （3）修改主题颜色

打开 https://zippystarter.com/tools/shadcn-ui-theme-generator 选一个颜色，随便调。调节完成后，选择Export，找到代nnpnm 码。

- 复制代码，

- 修改global.css

- 把刚才颜色复制到正确的位置

如果不知道正确的位置是哪里，可以发给Cursor聊天窗口，让它帮你换。

可以让Cursor进行重构 https://raphael.app 的主题颜色，也是这样换的。

不同的是，不是使用现成的主题，而是让Cursor帮我找一个适合“文艺复兴风格”的主题global.css，经过反复讨论，它帮我确定了颜色很快就换好了。对比一下，这是我用了紫色的主题颜色。

## （4）推送到Github并自动部署

点击完Commit还要点击Sync。

注：代码的提交和同步，是两个步骤。这两个步骤，也可以用Github Desktop完成。

打开vercel，找到我们的项目。发现它已经获取到最新代码，在自动编译更新了！

注意：如果cursor在自动生成commite message的时候加了一句 #VERCEL_SKIP，vercel就不会自动部署。

大约5分钟后，我们新修改的代码，已经被部署到线上了！地址不变，还是之前的地址！

Tips： 如果部署到vercel，发现运行出错，可以查看前文 在Vercel中排查问题 ，从日志里进行分析。

## （5）增加组件

为了让我们的网站更专业更漂亮，我们可以快速地去参考别人写好的一些漂亮主题，添加到我们的网站里面。

打开下面的组件库，选择喜欢的组件(components)。

在这个教程中，我们以第一套组件库Aceternity为例。

必收藏的开源组件库

- **https://21st.dev/community/components****  **【如果只选一个，推荐这个】

- https://ui.aceternity.com/components

- https://magicui.design/

- https://animate-ui.com/docs

- https://www.reactbits.dev/text-animations/split-text

假如，我觉得这个不错 https://ui.aceternity.com/components/hero-sections 。

我可以复制代码，让Cursor帮我添加到项目中，并且指定位置是“首页Hero区域”。Curosr会自己想办法，甚至安装缺失的依赖。大概5分钟后，就改好了。  

如果遇到报错，和以前一样，复制报错日志，让Cursor修改。

修改完成后，你可以使用 Contrl/Ctrl + C 停止之前的进程，重新执行 pnpm dev，重新运行，查看新的界面。

对比一下，图1是我参考的原始组件，图2是修改好的我的组件。 （并非完全一样，是因为我们用的主题颜色不一样，其他都一样。我们刚才改成了紫色主题，记得吗？ 😄 ）

## （6）完整的Landing Page长啥样

## **（7）要继续和v0协作**

打开v0，找到刚才的项目。

点击Github图标。如果你之前已经连接过Github，那么，它会自动同步代码。

等待状态变成绿色，意味着代码已经同步好，你可以在V0里继续做修改。

不过，对于正式项目来说，我建议你后续都在Cursor里进行。V0适合快速出产品原型，Cursor适合精细化打磨。

---



# **第十四部分：** **AI** **编程工具一通百通**



## **（1）Al编程工具分类**

Al编程工具很多，感觉是永远学不完。不要慌，今天一口气让你学完。

目前主流的Al编程工具，虽然眼花缭乱，详细区分，一共只有三类。 

- 第一类：纯网页版

    - 代表：v0.dev /bolt.new/Replit 

- 第二类：集成开发工具全家桶

    - 代表：Cursor 、Windsurf、TRAE 、CodeBuddy 、Zed

- **第三类：终端命令行CLI工具**

    - 代表：Claude  Code 、Codex  CLI、CodeBuddy  CLI 、Droid 、Warp 、Cursor  CLI

**我们的学习顺序应该**

- **新手入门路径：** 纯网页工具 → 集成开发环境 → CLI工具

- **快速上手选择：** 如果你只想快速实现想法，选择v0.dev   或 bolt.new

- **正经产品选择：** 如果你已经准备好开发正式产品，你需要用Cursor   或 Windsurf

- **专业开发选择：** 如果你已经是熟练的开发人员，请尽快使用CLI类工具

- **效率最大化：**三类工具也是可以结合起来用的

记住：工具只是手段，解决问题才是目的。选择最适合你当前需求的工具即可。

## **（2）IDE类AI编程工具速通**

IDE 是 Integrated Development Environment 的缩写，中文叫**集成开发环境。**

简单理解：IDE 就像是程序员的"全能工作台",把写代码需要的所有工具都集成在一个软件里。 

**界面一览**

我们看看常见IDE类AI编程工具的界面。

- **TRAE**

- **Cursor**

- **VS Code+Codex**

你发现了吗?它们其实是一回事!

我们可以一通百通。

我们用大白话来解释，为什么他们是一回事! 

**大白话，一通百通**

无论它们是黑色的还是白色的、聊天窗口在左边还是右边，它们至少有以下4个重要的区域!!

记住这4个区域的功能!在不同工具当中，它们可能位置不同，但是你一定能找到!! 

**掌握这四个区域，你就掌握了所有AI编程工具** 

记住这个万能公式：

写代码=文件导航(找文件)+编辑区(预览代码修改)+ Al聊天(说需求、提问)+终端(跑程序)

实战小技巧

- 新手阶段：重点用 "Al聊天区", 让AI帮你生成代码

- 进阶阶段：学会在 "编辑区" 改代码，在 "终端" 看运行结果

- 熟练阶段： 四个区域配合使用，效率翻倍

**不同工具的区别只是：**

- 位置不一样(有的AI在左边，有的在右边)

- 颜色不一样(有的是深色主题，有的是浅色)

- 快捷键略有不同(但都能自定义)

**核心功能都一样!学会一个，其他的上手只需要5分钟!**

## **（3）CLI** **类AI编程工具速通**

CLI 是 Command Line Interface的缩写，中文叫命令行界面。

**简单理解**：CLI 就像是程序员的"打字对话框", 没有花里胡哨的按钮和界面，纯靠键盘打命令来工作。 

**形象比喻：**

- IDE 就像带触摸屏的iPad，很方便，但是功能很少。

- CLI 就像你在电影里看到黑客用的那种电脑，操作者总是在打字，没有触摸屏，甚至没有界面。文科生不容易看懂他们在干什么, 只是觉得很酷。

**用界面不好吗，为啥要用黑乎乎的CLI?**

1. **完全控制权、自由度无限**

- IDE 只给你"常用按钮", CLI让你控制计算机的一切

- 就像：IDE 是"自动挡汽车", CLI是"手动挡跑车"——你想怎么开就怎么开

2. **效率高**

- 不需要鼠标点来点去，纯键盘操作

- 命令明确，不会误操作

- 轻量级，不吃内存，秒开

3. **专业必备**

- 很多高级操作(服务器部署、Docker、Git 高级功能), 只有CLI能做

- 在过去50年，所有的程序员高手都必须精通CLI

CLI 不是"老土", 而是"专业工具"。新手可以先用IDE入门，但想成为高手，CLI 是必经之路!

我们看到一些黑客类型的电影，里面的黑客，使用的肯定是CLI界面色



**常见CLI类AI编程工具**

我们看看常见的CLI类Al编程工具。

它们都是黑乎乎的一团，请暂时按捺住你内心的恐惧，马上我你讲清楚。

- **Claude Code**

- **Codex CLI**

- **Gemini CLI**

**你发现了吗?** 其实它们本质上也是一回事。 

大白话，CLI 工具的核心五区域

无论是 Claude Code 、Codex CLI 、Cursor CLI 、Gemini CLI还是其他工具



**五个区域**

- **输入区：在什么都还没干的时候，这是唯一区域**

- **AI思考区/执行区/权限区：**当我们输入需求后，才可能会出现其他区域；当我授予权限后，它会开始继续执行。

- **结果区：**执行成功，它会通知你。

- 注意：结果区显示，需要我们执行命令运行起来。 



**简要实战工作流：**Claude Code(或者其他CLI 类编程工具)的工作方式是：对话式协作

**公式：**CLI工作流=启动工具+对话需求+ AI自动执行+你审核把关+持续迭代



**完整工作流**

下面以Claude Code为例，我们展示一下完整工作流 

**第1步：启动工具**

**第2步：对话需求(不是命令!是对话!)**

**第3步：AI自动执行(你只需要看着)** 

Claude会自己完成所有操作，注意这里：Al可能会：

- 创建多个文件

- 修改现有文件

- 安装依赖包

- 运行测试

- 提交git 

**在你****授权的前提下****，可以全都是自动的!**

- 如果你信任Claude, 可以启动时用 claude--dangerously-skip-permissions 自动批准所有操作

- 但新手建议保留权限检查，直到你熟悉工作流

**第4步：你审核把关(重要)**

对于每次AI的结果，你都需要审核把关两件事：

- 是否已经完整实现了你要求的功能?

- 代码是否符合规范 (需要你学习完内功篇，才能判断)。 你需要阅读和理解AI写的每 一行代码。

**第5步：持续迭代(这才是精髓!)**

**Claude完成后，你可以继续对话：**

**这就是Agentic Coding的核心：**

- 不是"一个命令完成一件事

- 而是"持续对话，迭代优化" 

**自带命令(Built-in Slash Commands)** ：CLI 工具里，输入斜杠/, 会出现系统自带的一些命令。



## **（4）如何学习自带命令**

**常见命令**

以Claude Code为例，这些内置分类以下类别。 

注意：每个CLI 工具可能具体的命令不同，但是作用都是相同的。例如，在Claude Code里，初始化项目的命令是/init, 但是在Codex 里，初始化项目的命令是/new 

**重点命令讲解**

查看所有命令的命令 

查看所有命令的命令 /help

>/help

**作用：**显示所有可用的斜杠命令列表 (包括内置命令和你的自定义命令)

**适用场景：**

- 忘记命令名称时

- 想查看项目有哪些自定义命令

- 新手熟悉工具

**对话管理命令**

**/clear**— 清空对话历史

**作用：**完全清空当前对话历史，从零开始

**什么时候用：**

- 开始全新任务(比如从开发登录功能切换到开发支付功能)

- 对话太长太乱，Claude 开始 "糊涂" 了

- 想节省token, 不需要保留历史

注意：清空后就找不回来了! 重要内容先保存。



**/compact 一 压缩对话历史**

**作用：**把长对话历史"总结压缩",保留重要信息，删掉不重要的

**什么时候用：**

- 对话很长，但还需要继续这个任务

- 看到 "Context:15%remaining"  (上下文快满了)

- 不想完全清空，但需要腾出空间 



**/init**— 初始化项目配置 

**作用：**

- 扫描你的项目

- 自动生成 CLAUDE.md 文件(项目说明书)

- 识别项目类型、技术栈、常用命令

什么时候用：

- 第一次在项目里使用Claude Code

- 让Claude 快速了解项目结构

- 生成的CLAUDE.md示例



**/mcp** **一** **管理MCP** **服务器**

作用：查看和管理已连接的MCP 服务器状态

什么是MCP 服务器?

MCP(Model Context Protocol)= 让Claude  Code连接外部工具和服务 比如：

- **github  MCP→ **Claude 可以读取/创建GitHub issues和PR

- **puppeteer  MCP→ **Claude 可以控制浏览器截图

- **database  MCP→ **Claude 可以查询数据库

---



# **第十五部分：支付和收款**



## **基础概念**

在深入技术细节之前，让我们先了解一些基本概念：

**支付网关：**这是连接你的网站和银行/支付处理商的"桥梁"。就像一个虚拟的收银台，它安全地处理客户的支付信息，并确保资金能从客户账户转移到你的账户。



**支付流程：** 一个典型的网上支付流程包括以下步骤：

1. 用户选择商品/服务并点击"购买"

2. 用户输入支付信息(信用卡、银行账户等)

3. 支付网关验证信息并处理交易

4. 支付网关通知你的网站交易结果

5. 你的网站响应结果(如显示成功页面或失败消息)



**常见术语解释：**

**●API:  **应用程序接口 (Application Programming Interface)。简单来说，这是一种让不同软件系统相互"对话"的方式。在支付集成中，你将使用支付网关提供的 API 让你的网站能与支付网关通信。

● **Payment Intent (支付意向) : **表示一次支付尝试，包含支付金额、货币和状态等信息。

● **Webhook (网络钩子) : **一种自动通知机制，当特定事件发生时(如支付成功), 支付网关会向你的服务器发送通知。

● **PCI DSS:** 支付卡行业数据安全标准，是处理信用卡信息时必须遵守的安全标准。



**Creem：**

**http****s****://cr****ee****m.io**

Creem 是近年来兴起的支付集成平台，主要面向 SaaS 订阅业务，同时对接本地支付方式的需求。

对于希望快速开始订阅收费的开发者，Creem 提供了开箱即用的解决方案：只需在 Creem 后台配置好产品和订阅计划，然后将 Creem 的订阅组件嵌入你的 Next.JS 前端或者引导用户访问 Creem 托管的定价页面，即可开始收取订阅款项。

Creem 的一大优势在于其本地化支持，尤其对中国开发者非常友好——无需注册海外公司或银行账户，只要用个人身份证和支付宝就能开通收款。客户的付款将直接结算到你的支付宝等本地账户，解决了跨境收款难题。

另外，Creem 也具备 Paddle 类似的功能，例如税务处理和全球合规支持。



**订阅支付流程**

无论你选择哪个支付网关，接入过程都遵循类似的步骤：

1. **安装和配置**

- 安装相关的 SDK  (软件开发工具包)或库

- 设置 API 密钥和其他配置信

- 配置 Webhook 以接收支付事件通知

2. **创建支付界面**

- 设计结账页面和支付表单

- **集成**支付网关提供的表单组件(如 Stripe Elements)

- 确保界面响应式且用户友好

3. **实现支付逻辑**

- 创建后端API 端点来处理支付请求

- 与支付网关 API 通信以创建支付会话或意向

- 处理支付结果和相应的业务逻辑(如更新订单状态、发送确认邮件等)

4. **处理回调和通知**

- 实现 Webhook 接收端点处理异步通知

- 验证 Webhook 签名以确保安全

- **根据****支付状态更新你的系统**



## **如何快速接入支付?**



在学习完「内功篇」的前提下，接入支付并不难，我提供两个方法供你参考。

注：如果你还没学习完「内功篇」, 接下来你会看不懂、无从下手。如果出现这种情况，建议先回去学习 Next.js   基础。



方法一：跟着教程走。

**Creem**

● 推荐!

● 教程和配套Demo 一体化 [https://github.com/armitage-labs/creem-template](https://github.com/armitage-labs/creem-template)

● 非常凑巧，creem 的官方demo, 技术栈也是Next.js+ TailwindCSS+shadcn/ui, 已经学到了此时的你，应该一点也不陌生





## **配置Creem**

creem 是比较适合新手的支付系统，在本环节中，你将在测试模式下，用测试卡进行充值，来测试你的网站

登录或注册 Creem.io- [https://www.creem.io/](https://www.creem.io/)

[https://starterkit-chi.vercel.app/api/webhooks/creem](https://starterkit-chi.vercel.app/api/webhooks/creem)



**创建正式环境** **webhook**

**【线上环境】+【/api/webhooks/creem】**

**env** **更新后，终止开发环境运行(快捷键** **control+c),** **再次运行** **npm** **run** **dev**

详细配置一定要看参考主课程-进阶篇-3.5.6 Creem.io   测试环境支付配置。 这里只列出了部分截图



## **编写需求****，如果是用脚手架，也可以在后台配置，不需要开发**

把黄色部分改成你自己的。

需求文档，编写得越详细越好



请帮我完成creem 支付功能。

#背景信息

● 系统中已经集成supabase, 你可以连接进去，查看，理解，构思需要补充的数据表；

● 关于supabase 我们的所有配置，已经存在在.env.local里。

● creem的开发文档，请仔细阅读。如果这些文档还不够，请你自己上网搜索更详细的文档。

o [https://docs.creem.io/checkout-flow](https://docs.creem.io/checkout-flow)

o [https://docs.creem.io/learn/checkout-session/return-url](https://docs.creem.io/learn/checkout-session/return-urllitlps)

[litlps](https://docs.creem.io/learn/checkout-session/return-urllitlps).'[iuuus.UIeeI11.iu/](http://iuuus.UIeeI11.iu/)'leaiu/'vvebliuuks/'iiliuuucliuII

○ 开发的时候我们使用测试模式，文档是[https://docs.creem.io/test-mode](https://docs.creem.io/test-mode)



● 我们将在v0/vercel上部署测试。我们的网站地址是[https://v0-simulator-design.vercel.app/](https://v0-simulator-design.vercel.app/)



● 请在开发期间，使用creem 的测试环境! creem 测试环境的API地址是[https://test-api.creem.io](https://test-api.creem.io)



● 我已经在creem 后台创建好了程序需要的一切变量，并且配置好了webhook 地址为[https://v0-simulator](https://v0-simulator)- design.vercel.app/api/webhooks/creem    请直接帮我完成环境变量配置，我懒，谢谢

o creem  api  key:creem  test   1TIRRm2v9XpPsM2wvOKqvz

o webhook   secret:whsec   <REDACTED>

o product     id:prod_5Q2F41MD69333CxYnEjN54



#需求

1. 我们支持包月subscription。

2. 请你同时在首页加上Pricing Table和购买按钮。

###1.产品定价策略

-\*\*包月订阅\*\*:价格是$10/月，包含的权益是无限次提问

我将会在creem 后台创建一个用于订阅支付(subscription) 的产品，美元10美元。我会提供Product  ID给你。

###2 .游戏机制

-未登录用户：每次游戏可以最多对话3轮，则需要提示登录

-免费用户：每次游戏可以最多对话7轮，则需要提示付费

-付费用户：无限制

###3.Creem   配置

-我已经在creem 创建了账号、设置好了产品、设置好了webhook

-我已告诉你了我api key、product id、webhook secret,你可以帮我设置

###4.数据库结构

-请帮我设计。你可以根据.env.local里的环境变量，直接连接supabase。

-如果可能的话，你可以帮我建好需要的表。

###5.UI 设计偏好

-价格表放在首页底部

-对于免费用户，你需要设计明显的付费引导

如果有不明白的，你先问我，我们沟通好以后，再进行编码



我比较懒，在手动完成creem 后台的所有设置后，我还可以让AI帮我配置好环境变量。(见上面的prompt)

担心保密性问题? 不用太担心，因为这是测试环境。测试key即便泄露，也没关系。



**用claude code完成代码**

我们使用Cursor+Claude Code结合方式，帮我们快速搞定支付接入。

提示：由于支付任务较难，如果你只使用Cursor 的话，需要你有一定的编程能力，至少能理解代码；新手如果使用claude code/codex, 可以更快搞定。



把v0更改的代码，推送到Github 上

用Cursor打开项目，同步V0 的更改。

这个时候，我们需要使用claude code来帮我们接入creem 支付! 任务比较困难，单靠cursor 无法搞定。

**只要需求文档写得足够清晰和详细，claude** **code 可以一次性搞定支付。**

**在****localhost****进行简单测试，使用测试卡号可以付款**



## **Webhook**

**什么是Webhook?**

**方法一：映射本地端口到外网**

除非，你在本地使用ngrok 或者cloudflare tunnel等工具，把本机端口映射为公网地址，否则，你无法测试Webhook。

看不懂上一句是什么意思

可以问问claude code, 它可以帮我们搞定ngrok

如果你想亲自搞明白其中的原理，不妨花一些时间，不断询问claude code, 让它指导你测试、协助你学习。(推荐)

这都还嫌麻烦，也没关系，还有简单方法。接着往下读。



**方法二：使用vercel给我们的固定公网地址**

调试webhook,  需要一个公网URL 地址。如果你觉得本地映射到公网的方式比较麻烦，也可以直接使用vercel 给我们的固定公网地址。



先回到vercel, 进入你的项目，确保你已经配置了全部环境变量。

**小技巧：可以把本地的.env** **文件复制粘贴过去，自动配置；然后再根据需要做修改**

我们可以把代码推送到Github, 并且部署到Vercel, 使用Vercel给我们的公网URL,  就可以很方便的测试Webhook  了 。

推送给Vercel,等待部署。

**再次检查，creem里设置的webhook地址，是否正确**

使用vercel 给我的域名 (我的是 [https://v0-simulator-design.vercel.app](https://v0-simulator-design.vercel.app) ) 完整测试功能。

在网站上点击支付，然后分别关注Vercel里的日志和Creem Webhook里的日志。



**分别如下图**

请尽可能理解日志的意思。

如果不明白，可以把日志复制给claude code,让它解释给你听。

在我当前的示例中，是因为我的.env 里配置的地址错了。它在本地的时候是localhost, 但是配置到vercel的公网地址，应该修改，而我没有修改。。

还有一些其他错误，没关系，全部复制，放到claude code里，描述清楚你的场景。

**很快，claude code就修好了。还告诉我详细的修改方法。**

然后我们等待vercel自动部署、继续测试。

支付成功后，也到creem webhook查看日志。看看是否有错误

如果再遇到错误，就重复上面的操作进行排查和修改，周而复始。

请不要因为遇到错误而沮丧。我们作为初学者，应该有良好的学习心态，把每次报错，都当成一次学习的机会。



**交互优化**

当测试完支付后，我们围绕 “支付” 来升级交互界面、引导付费。



你可以尝试

1. 添加明显的付费引导

2. 给付费会员尊贵的标识

3. 设计产品：免费会员有哪些权限、付费会员有哪些权限、什么时候弹出付费引导



# **第十六部分：使用Starter加速开发流程**

相信你已经发现， SaaS 项目启动阶段，往往伴随大量重复而复杂的基础架构搭建。比如用户身份认证、订阅支付系统、数据库管理、权限和角色控制、后台管理等功能。

这些虽然不属于产品的核心差异化价值，但却需要花费大量的时间精力进行开发，容易拖慢整体开发进度。

怎么办呢? 解决方案是： 大胆使用 Starter Kit

## **什么是** **Starter Kit?**

Starter Kit是预配置的应用开发模板或工具包，提供了SaaS 产品开发中通用的基础架构和功能组件。

虽然市场上有许多种类的Starter Kit, 但考虑到我们的学员当前正在学习和使用 Next.JS, 因此我们重点推荐了基于 Next.JS 的套件。

## **为什么要用Starter Kit?**

见过前面的课程，相信很容易发现，大部分 SaaS/MicroSaaS 的 “基建工作” 都差不多。

就好比，你正在规划修一座桥，如果你能拿到同一条河上以前修过的桥的图纸，你是不是会快很多?

常见的 SaaS Starter Kit,已经内置了如下功能：
- 漂亮的 Landing Page
- 用户体系，包括用户注册、登录、社交账号登录等
- 支付体系，包括订阅支付、细节体系等等
- 邮件体系
- 管理员使用的用户管理系统
更强大的 Starter Kit, 往往可能还有以下功能：
- 多语言
- 简易博客系统
- 端到端测试
- 多租户
- 分销体系
- News Letter
- Waiting list
- 手机 App 骨架代码

## **几款强大的** **Starter Kit 推荐**
以下三款 Starter Kit, 是我使用最多的，在这里推荐给大家。注意：他们都是收费的! 价格多在$299美元(2000人民币)左右。  
对于新手，推荐排序： MkSaaS>ShipAny>MakerKit>Supastarter>Shipfast  

### （1）MkSaaS
官网地址是 [https://mksaas.com/](https://mksaas.com/) 。这是一个后起之秀，刚刚发布不久，也是中国的开发者做的。  
填入 coupon 优惠码 SCAl2025  , 可以获取$20优惠。这是作者给咱们课程特殊的 coupon,  请勿外传! 仅限学员使用。  

MkSaaS 优势：  
1. 代码架构优秀，而且简单。  
2. 功能相对完整。  
3. 长在了我的代码审美上! 同时使用了 Next-Intel 、Resend 、Drizzle 、Shadcn 、MagicUI 、Better-auth 、Zustand 的 starter, 全世界就这一个!  
4. 性价比最高。  

MkSaaS 劣势：  
1. 不支持 Stripe 以外的其他支付平台。不过也还好，比较好改。  
2. 比较新。  

### （2）ShipAny
ShipAny 的优势：  
1. 界面美观，审美在线。
2. 对于简单应用来说，开发特别快。  
一般而言，对于 MVP 阶段的应用，我会优先选择用ShipAny,因为它真的可以节省开发 MVP 的时间成本。一旦我的应用有点流量进来了，我会换成 Supastarter 或者其他的架构。  
### （3）MakerKit
MakeiKil 是一套功能强大的3aa3 启动模板，包含用广认证、支付订阅、后台仪表盘、邮件发送等常见功能。其突出特点是易 于扩展和良好的文档支持，非常适合想要迅速构建稳定产品基础的初创团队。  
它是功能最全的 Starter Kit。  
还有两个特点值得推荐：  
- 它的数据库和后端功能使用的是 Supabase , 对新手非常友好。
- 赠送一套 App 的 starter, 如果我们想要同时做 app, 它可以进一步帮我们省时间。

### （4）SupaStarter

SupaStarter 借助 Supabase 提供的实时数据库、即时 API、用户认证及文件存储服务，最大化降低后端开发门槛，帮助开发 者快速集成现代化的后端基础设施，非常适合那些希望降低技术门槛的初学者。  
它是代码最健壮的 Starter Kit。如果你的项目未来会做得很大，可以考虑从迁移使用优秀的架构。  
这个框架一个可能会让人难受的地方：  
- 它的代码架构很牛。这是一个双刃剑。对于大公司、对于复杂项目是好事，但对于新手并不友好。

# 第十七部分：实操演练-快速开发和上线正式产品
下面我们使用Claude  Code来完成，因为对于这种难度的任务，它可以一次性完成。 如果你还没掌握Terminal类的AI编程工具，你也可以继续用Cursor, 慢慢来，同样可以完成。  
## （1）准备阶段
#### A. 构思MVP需求
我打算做一个AI换衣服的产品。  
流量获取思路：社交媒体引流。  
付费思路：免费版有水印，并且最多只能穿一件衣服；付费版没有水印，可以让一个模特同时穿1～3件衣服。  
#### B. 构思技术方案
火山引擎的Seedream-4  可以完成，还记得吗，在前面的课程中，我们已经用Postman 调试通过了换衣服。  
也就是说：我们只需要依赖Seedream-4 这一款API, 即可完成核心功能。  
我们找到Seedream-4  的API文档，在这里 [https://www.volcengine.com/docs/82379/1541523](https://www.volcengine.com/docs/82379/1541523)。  
阅读API文档，我们发现，Seedream-4 允许用户通过base64 的方式传输图片。那会让我们更加方便。 (不懂什么意思?记得问问Dia浏览器)  
**进一步查看，我们实际需要的能力是「多图输入单图输出」示例代码在这里**  
[https://www.volcengine.com/docs/82379/1824121#%E5%A4%9A%E5%9B%BE%E8%9E](https://www.volcengine.com/docs/82379/1824121#%E5%A4%9A%E5%9B%BE%E8%9E%8D%E5%90%88%EF%BC)[          %8D%E5%90%88%EF%BC](https://www.volcengine.com/docs/82379/1824121#%E5%A4%9A%E5%9B%BE%E8%9E%8D%E5%90%88%EF%BC)⁹

## **（2）设计核心交互**

我们打开 [https://excalidraw.com/](https://excalidraw.com/)   来画个操作。

简单画了一下，我希望在网站的Hero 区域即可出现下面的界面。

### **A. 构思实现步骤**

第一步：先完成核心功能(不需要任何的数据库、用户认证) ，方便我打磨交互。

功能可用后，再去做第二步：做数据库、用户认证、支付、不同用户的权限限制。

### **B. 快速实现核心功能**

**写完整的需求文档**

发现了吗，经过上面的讨论，我们的需求文档已经写完了!

使用单独的飞书文档来管理!

这步不能马虎! 要事**无巨细、没有歧义**。你不妨把文档发给同组的同学讨论，看看是否有歧义。 

这是我的，你可以参考  [ClothCraft 需求文档](https://sistine-tech.feishu.cn/wiki/WEDUwVabciaKGokARTUcNbO0nzG)

### **C. 和AI讨论待确认项**

把刚才的需求文档给Claude  Code。*注意：图片需要单独贴。*

Claude  Code给出了完整的计划，见下面的视频。

由于我的需求写得很完整，它只有少数问题需要和我确认。简单确认即可。

## **（3）正式开始**

### A. AI生成

魔法开始了,**一共花了10分钟。**

Claude  Code还写了使用说明。我们可以按照它说的步骤来配置。

也可以把Key 直接给它(仅限于开发期间的Key), 让Claude  Code帮我们配置。

访问界面，发现功能已经完全实现了!

### **B. 看看效果**

如果确认效果没问题，提交代码到“网盘”(Github)。

### **C. 从核心功能到完整产品**

有了核心功能，我们只需要利用上Starter的基础设施，就可以变成完整产品了。

这些基础设施包括：数据库、登录(用户系统)、支付功能、辅助页面。

我们先配置这些基础设施。

## **（4）配置**

注意：这里只演示了最小需要配置的东西。其实我们的Starter还有很多别的功能，包括邮件系统、博客系统、存储系统等等， 你可以自行探索。

如果你是第一次接触这些东西，可能会花比较久的时间(1小时),请加油，不要被吓到\~  第一次慢，以后就快了。

### **A. 完成数据库配置**

需要复制.env.example 并创建 .env.local，在.env.local中编辑DATABASE_URL变量。

获取方法：创建postgresql数据库，推荐： [https://console.neon.tech/](https://console.neon.tech/1.)。

- 创建项目
- 填写数据库名称
- 获取链接方式

● 生成数据库迁移文件：pnpm  db:generate

● 执行数据库迁移：pnpm  db:migrate

执行后，在neon.tech 中查看，是不是已经建立了这些数据表。如果有，说明已经成功了。

**获取认证密钥(登录前，需要先配置数据库，因为用户信息都会存到数据库表里)** 。

1. 变量填写：

    获取方式：终端运行以下指令，将得到的32位字符串填写

    openssl  rand -base6432

2. 回调 URL 填写：
    - 变量填写：
        - The URL where your app is hosted
        - BETTER_AUTH_URL="[http://localhost:3000](http://localhost:3000)["](http://localhost:3000)
    - 填写方式：
        - 开发环境：[http://localhost:3000](http://localhost:3000)  
        - 正式环境：填写正式的环境域名

### B. **配置用户Google账户登录**

首先在Google 开发者平台 console.cloud.google.com 中，完成相关配置。

**Google   登录控制**

> Public   Google   OAuth   settings
> 
> NEXT_PUBLIC_AUTH_GOOGLE_ENABLED="false"
> 
> NEXT_PUBLIC_AUTH_GOOGLE_ONE_TAP_ENABLED="false"
> 
> 

● 变量说明

前者控制整个 Google 登录功能的启用/禁用

后者控制更快捷的“Google One Tap”登录提示是否显示

**测试刚才的配置**

- 修改完配置，重新执行pnpm  dev
- 试试在自己的网站([http://localhost:3000](http://localhost:3000))上，是否可以成功Google 登录。
- 如果可以，就往下一步走。
- 点击界面右上的登录，选择Google 登录
- 我登录成功了，右上角应该是这样的
- **同时，在我们neon** **数据库的后台，** **user表，也应该看到我刚才登录的用户的数据记录。**

### **C. 配置支付收款(有点难，可选)**

前面课程说过，搞支付有点难。

你可以先完成其他环节，最后再做支付，要有足够的耐心。

**获取方式：登录或注册** **Creem.io-**  [**https://www.creem.io/**](https://www.creem.io/)

## **（5）构造下一步需求**

还记得我们最初的需求吗?

我们继续构造。这次要强调的是：**整体文案、不同种类用户的权限**。

再次拿出飞书文档，开始写。

以下是我的，请看ClothCraft 需求文档文档里的「第二次沟通」章节。 

良好的学习习惯
1. 杜绝无脑复制，请你自己编写。
2. 作为学习的一部分，强烈建议你： 看懂AI写的每一行代码；如果看不懂，逐一问AI。
3. 在这次的示例中，我一次让AI做了三个大类任务。 新手可以拆分的更细， 一次只让AI做一个任务。

**实现：**
- 把需求文档发给Claude  Code,它开始工作了
- 你可以仔细看看Al的思考过程。这是学习的一部分。
- Claude Code提出了一些简单的问题。我也简单回答即可。
- 开始写代码了

过程**中** **，****请你去看懂AI写的每一行代码。这是学习的重要组成部分。** 

**如果看不懂，就问AI,直到全部看懂。慢就是快。**

这次，Claude Code一共写了40分钟。

如果验收发现问题，可以继续和Claude Code对话，做微调。

我基本上没有微调。完美实现！

可以看到：
- 免费的已登录用户，有提示付费的引导。
- 免费的已登录用户，有当天使用次数的计数。
- 整体风格改成了给定的浅绿色主题。
- 所有的文案修改成了围绕Al试衣服来编写。
- 所有的文案做了多语言本地化，同时有英文版本和中文版本。

## **（6）打磨细节**
后续的工作，就是一边测试， 一边打磨细节了\~ 。

细节才是最花时间的。以Raphael([https://raphael.app](https://raphael.app))  为例，功能跑通只用了一天，打磨细节用了一周。 

可能包括：
1. Landing：Page控件和样式的修改。
2. 多种登录方式。例如：邮箱注册登录。
3. 不同等级的付费用户，有不同的权限。就像ChatGPT 一样，有$20/月的，也有$200/月的。
4. 增加积分购买功能，不止是包月。
5. Logo 和icon。
6. 文案精细化打磨。
7. SEO。
8. 页面性能。
9. 博客文章。
10. 品牌故事。

---

# **第十八部分：利用开源生态，加速产品开发**

**开源项目有多厉害?**

以 [https://github.com/Nutlope](https://github.com/Nutlope) 为例，大量优质的开源项目，甚至可以一键部署。

那么炫酷的功能，一键就可以部署了。借此，再次提醒学员：编程能力，从来都不是门槛!门槛是找到用户、找到真需求!

拿 Nutlop 这个大牛来说，他一个人，就做了十几个可以一键部署的开源项目!全都很优质!!下面的产品，全是他一个人的开源项目。

NoteGPT： 
- 开源代码：[https://github.com/Nutlope/notesGPT](https://github.com/Nutlope/notesGPT)
- 在线体验：[https://usenotesgpt.com/](https://usenotesgpt.com/)

## **（1）三个找开源项目的办法**

● GitHub Trending
● GitHub 搜索和高级搜索
● [https://vercel.com/templates](https://vercel.com/templates) 

## **（2）用开源项目加速开发的流程和演示**

直接修改开源项目，举一个例子。步骤 ：
1. 找到你的差异化的用户人群、差异化的痛点，一个独特的“待解决的问题”(详见认知篇)。
2. 根据“待解决的问题”，寻找到可以帮助到你的开源项目。
3. 在开源项目基础上，修改核心功能，使之能够解决你的“待解决的问题”。
4. 修改界面和交互。
5. 发布。

比如，我们找到一个“待解决的问题”是—有一群独立开发者，上线大量的App, 他们没有设计师。因此，“为App做 Logo”, 是一个痛点。我们可以做一个“专门为独立开发者设计的、App Logo制作工具”。

我们可以到 GitHub 搜索"I logo  maker"，找到一个比较类似的。 

找到以后，发现开源的"logo maker"有很多和我们想要的不同的地方，如：

它们往往是通用的logo   maker、不是专门针对 App 的 logo。

我们参考共性代码，补齐差异功能、强化差异功能。

无论是从功能、交互、界面、文案，都要去强化差异，直击目标用户的心!

## **（3）延展：购买付费源码加速开发流程**

除了使用开源项目以外，还可以使用付费源码，采用类似的流行。

可以试试 [https://codecanyon.net/](https://codecanyon.net/)  和 [https://themeforest.net/](https://themeforest.net/)  搜索你想要的关键词。

例如，如果你想要做Video Generator，可以到codecanyon.net  搜索 video genrator试试。可以看到如下的结果

[https://codecanyon.net/search/video%20generator](https://codecanyon.net/search/video%20generator) 。

每一个评分高的源码，无论是功能还是界面都非常完整。
源码一般几十美元，但是可以省你好几天的时间。
我们完全可以找个喜欢的，直接完成了90%，再用Cursor 加上本课程的内容，快速修改剩下的10%。

切记 ：
1. 买到的90%，是基建。剩下的10%，主要是你的差异化价值点。他山之石，可以攻玉。
2. 请放弃“不想做差异化价值点，只想买个成熟的直接上线”的妄念。我们一再强调，软件生意是个创意生意。我们为世界创造的价值，来自于最后的也是最宝贵的10%。

---

# **第十九部分：开发复杂产品/Agent   **

有点复杂，大家可以随后自学。

## **（1）基础知识**

以ai问数产品为例，用户询问：“我今天赚了多少钱”,产品给出：“你今天赚了1个w, 同比去年的今天增长10%,相比过去7 天最高点上周三少了20%”

**真实服务链路**

扣子官网： [https://www.coze.cn/home](https://www.coze.cn/home)

到 coze.cn/coze.com,   研究别人的优秀模板、优秀流程，可以给你很多启发。

例如，让我打开这里

[https://www.coze.cn/store/agent?cate_type=recommend](https://www.coze.cn/store/agent?cate_type=recommend)

这里列出来的很多“工作流”,都可以套壳。比如我知道有人做“AI 漫画产品”,完全可以参考下图所示的工作流。

**这里列出来的很多“工作流”,都可以套壳。比如我知道有人做“AI** **漫画产品”,完全可以参考下图所示的工作流。**

效果是非常稳定的。

不过，上面举例的“橘猫漫画家”是一个私有的工作流，不能被我们直接使用。你可以尝试自行复刻。

如何入门复刻 coze 的工作流呢?——推荐从官网模板开始

也就是这里： [https://www.coze.cn/template](https://www.coze.cn/template)

你可以选择一个和“有发展为套壳产品潜质”的模板，然后点击复制。就可以看到完整的工作流。 你再在完整工作流里进行修改，从而变成你自己的 API

当你调整完成工作流、发布工作流后，就可以通过 API 的方式来调用了

请参考这里 [https://www.coze.cn/open/playground/workflow_run](https://www.coze.cn/open/playground/workflow_run)

## **（2）实战一：快速开发工作流套壳**

**文章转播客：**[https://www.coze.cn/template](https://www.coze.cn/template)

**找到：**注意：为了简单起见，课程只演示“工作流”类型。请只关注列表里带“工作流”标识的内容

**输入内容：**[https://mp.weixin.qq.com/s/KFz1qZffe5vPctoflb6Q-Q](https://mp.weixin.qq.com/s/KFz1qZffe5vPctoflb6Q-Q)

**输出结果：**

> \{
> 
> "audio": "[https://f-bot-studio-plugin-resource.coze.cn/obj/bot-studio-platform-plugin-tos/0722f4fb-fb1a-4bf1-](https://f-bot-studio-plugin-resource.coze.cn/obj/bot-studio-platform-plugin-tos/0722f4fb-fb1a-4bf1-878b-2af2d0b79bdf.mp3) [878b-2af2d0b79bdf.mp3](https://f-bot-studio-plugin-resource.coze.cn/obj/bot-studio-platform-plugin-tos/0722f4fb-fb1a-4bf1-878b-2af2d0b79bdf.mp3)",
> 
> "cover   url":"[https://p9-bot-workflow-sign.byteimg.com/tos-cn-i](https://p9-bot-workflow-sign.byteimg.com/tos-cn-i)-
> 
> mdko3gqilj/f9bba2e7d28a4d66b0e760ffa422fbf0.png\~tplv-mdko3gqilj-image.png?rk3s=c8fe7ad5\&x- expires=1781542585\&x-signature=OiZghTBcEhWgptnEr5HGlekbzYU%3D"
> 
> \}
> 
> 

### **A. 获得调用API需要的信息**

#### **总览**

调用所有API都一样，需要凑齐以下要素。只要凑齐以下要素，无论是人类程序员还是AI程序员，都可以一次性调试APl成功。反之，如果API调用不成功，往往是这四个要求的一个或多个有问题。

1. API  KEY (有些平台叫令牌、有些叫API Secret)

2. API调用的示例代码

3. API调用的示例输入

4. API调用的示例输出 

coze 平台的API要素获取，相对其他成熟的API平台，更难一些。这是coze 平台的问题。但是反过来想，如果你在coze 平台都搞定了API, 那其他平台的API, 就更不在话下了。

#### **获取coze** **平台的API要素** 

##### **a. 找到访问令牌**

打开coze  API，设置个人访问令牌

[https://www.coze.cn/open/oauth/pats](https://www.coze.cn/open/oauth/pats)

为了方便，我全选。   (学习的时候可以图方便，正式发布要遵循最小授权原则，不能“全选”)

复制令牌，找个安全的地方存下来。 

##### **b. 找到Workflow ID**

找到我们发布的工作流

路径：个人空间-发布管理-工作流

**把Workflow  ID复制，存下来**

**它做地址栏的最后面。比如，我的地址是**

[https://www.coze.cn/space/7336791143255949364/publish/workflow](https://www.coze.cn/space/7336791143255949364/publish/workflow/7512789809070260224)[/7512789809070260224](https://www.coze.cn/space/7336791143255949364/publish/workflow/7512789809070260224)

**Workflow ID ****是7512789809070260224**

##### **c. 获得“示例输入”**

点击你之前试运行时候的日志

路径：个人空间-发布管理-工作流-刚才发布的工作流-日志

随便点击一个之前已经成功运行的

输入”区域复制，保存下来，作为API的“示例输入”。后面会用到。 

**我复制的示例输入是**

\{

"article_url":"[https://mp.weixin.qq.com/s/mpxCeIdArsUgbaV4sEGJtQ](https://mp.weixin.qq.com/s/mpxCeIdArsUgbaV4sEGJtQ)["](https://mp.weixin.qq.com/s/mpxCeIdArsUgbaV4sEGJtQ) 

\}

##### **d. 获得“示例输出”**

打开 [https://www.coze.cn/open/playground/workflow_run](https://www.coze.cn/open/playground/workflow_run) ，填入我们的Workflow  ID、 访问令牌、输入参数。

在Playground 中点击「运行」,看看是否成功返回。可能需要等待一定时间，才会出现“返回结果”。等待的时间，每个API不一 样 。 对于我们演示的“文章转博客”来说，大概需要等待3分钟。 

如果下图「返回结果」的右上角显示绿色的200 ,说明是API成功调用了。

成功调用API，不一定意味着“已经成功运行”。

请仔细看看返回结果1里的内容。如果包含了你需要的“正确结果”，才能说明是成功运行。 请手动检查，确保输出内容包含正确的内容。

例如，里面是否包含一个mp3 音频地址?如果不包含，说明调用失败了。

再例如，里面的mp3 音频地址，你点击听一听，是否是正确的？如果不正确，也说明调用失败了。

我复制的“返回结果”(也就是“示例输出”)是

\{"code":0,"cost":"0","data":"\{\\"audio\\":\\"[https://Lf-bot-studio-plugin-resource.coze.cn/obj/bot-studio-pl](https://Lf-bot-studio-plugin-resource.coze.cn/obj/bot-studio-pl)

##### **e. 获得“示例代码”**

当你确定“返回结果”是正常的，需要你再复制“示例代码”。

**我的“示例代码”如下**



### **B. 用v0制作调用API的原型**

我们写一个简单的需求，附带上文的关键API信息，到v0中实现。

所谓的关键信息，那就是上文所说的：

- “示例代码”

- “示例输入”

- “示例输出”

- “API KEY” (在本案例里， API  KEY已经被保护在了“示例代码”中)，也就是下文标黄的部分 

可选：为了方便排查，我们可以要求V0/Cursor 在编码API过程中，添加更多的日志

```Plain Text
## 特别提醒
调 用API的时候，请你添加尽可能多的日志，方便我们排查问题
再 次 强 调 ，API 的超时时间设置为300秒
完成的Prompt, 我是这样写的，供你参考
```

示例：

```Plain Text
## 需求
我要制作一个“文章转播客”工具。
用户输入： 一篇文章的URL,    点击按钮进行
用户将会看到的输出：程序调用API, 返回音频文件、头图。
每次处理需要大概3分钟的时间，请增加足够好的loading动效和进度条，缓解用户焦虑。 并且做一个很好的交互，提示用户不要走开，大约需要3～5分钟。
请设置好合理的超时时间，网络请求你可以设置为5分钟超时。

## 技术栈
Next.js(App Router)
TailwindCSS
shadcn/ui

**## 设计需求**
1. 界面精美、简洁。
 
**## API** **示例调用代码**
curl-X POST 'https://api.coze.cn/v1/workflow/run'\ 
-H"Authorization:Bearer <REDACTED>"\
-H      "Content-Type:application/json"\
-d '{
"parameters":{
"article_url":  "[https://mp.weixin.qq.com/s/mpxCeldArsUgbaV4sEGJtQ](https://mp.weixin.qq.com/s/mpxCeldArsUgbaV4sEGJtQ)["](https://mp.weixin.qq.com/s/mpxCeldArsUgbaV4sEGJtQ)
},
**"workflow_id":"7512789809070260224",**
**"is_async":false**
}

**## API示例输入**
{"article_url": "[https://mp.weixin.qq.com/s/mpxCeldArsUgbaV4sEGJtQ](https://mp.weixin.qq.com/s/mpxCeldArsUgbaV4sEGJtQ)"}
 
**## API示例输出**
{
"code":0,
"cost":"0",
"data":"{
"audio": "[https://If-bot-studio-plugin-resource.coze.cn/obj/bot-studio-platform](https://If-bot-studio-plugin-resource.coze.cn/obj/bot-studio-platform)- plugin-tos/d6ae15a3-4f06-4da8-8569-bb5876ac7648.mp3   \",
"cover  url": "[https://p3-bot-workflow](https://p3-bot-workflow)-sign.byteimg.com/tos-cn-i-mdko3gqilj/340c38c6cdb64f8cae4739969c06f2ae.png~tplv-mdko3gqilj-image.png?
rk3s=c8fe7ad5&x-expires=1780325862&x-signature=coJdOvalFk8kClsa8v3ypKdqqJo%3D"
}",
"debug_url":" [https://www.coze.cn/work_flow?](https://www.coze.cn/work_flow?execute_id=7512850590272094244&space_id=7336791143255949364&workflow_id=7512789809070260224&execute)
[execute_id=7512850590272094244&space_id=7336791143255949364&workflow_id=7512789809070260224&execute](https://www.coze.cn/work_flow?execute_id=7512850590272094244&space_id=7336791143255949364&workflow_id=7512789809070260224&execute)
```

**基本上可以一次通过**

如果没有一次通过，也别着急，只要不是错得太离谱，请使用课程之前的方法：发布到Github、然后在本地用Cursor/Claude Code 来调试和打磨。 

注意：当你在v0提供的MVP 中点击「开始转换后」，请查看coze.cn 工作流的后台日志，看看是否有来自“API”的请求。(有可能 有5分钟左右的延迟)。 只要有来自API的请求，你离成功就很近了。

如下图所示，我能找到时间匹配、输入匹配、渠道为API的日志，说明，我的V0程序调用API成功了。



### **C. 使用Cursor/Claude Code打磨**

假设我遇到了调用API超时的情况(新手朋友经常遇到，因为coze 的API大多都很复杂，需要较长时间), 下图中，我使用claude code来接力。

备注：使用Cursor 也行。调试API并不是一个很难的工作。

由于我强调让它测试，它还自己写了脚本，帮我测试。

很快就完美了。它告诉我代码没有问题，提示我有一些安全风险，可以帮我修改。

**运行起来非常完美!**

测试：[https://mp.weixin.qq.com/s/P5RhY8kNOgJxwfGz5muuWQ](https://mp.weixin.qq.com/s/P5RhY8kNOgJxwfGz5muuWQ)

由于我们要求Cursor/Claude Code添加了日志，你也可以从控制台看到这些日志(下图为Cursor 的截图)。



### **D. 美化界面和交互**

可以结合前面课程的内容，在Cursor/Claude  Code里，持续优化界面!!

一般来说，我会对它先进行一轮PUA 。然后再自己打磨细节。

(下图是Claude  Code。Cursor也可以做，但是似乎不容易一步到位，可能需要分成多个步骤去和它聊)

效果：xxxxx

我还可以继续PUA。

**快速美化界面和交互(懒人版)** 

你可以购买一些好看的模板，直接让AI换上。

这个任务对于Cursor 来说难度比较大，Cursor 做不到。claude code可以做到。

推荐 [https://pro.aceternity.com/templates](https://pro.aceternity.com/templates)  和 [https://pro.magicui.design/](https://pro.magicui.design/) 

Tips: 如果你使用Cursor, 也想要套模板，那么更好的方式是：先把模板项目运行起来，再在模板项目上，让Cursor  帮你增加功能。 

好的，让我们开始。

对于一个我用V0 做的项目，它本来长这样：xxxx。我购买了一个模板，让claude code帮我“一键穿衣服”。

**5分钟后，直接变成这样。**拿到这个版本，我们再使用Cursor 或者claude  code,结合自己的主观感受、结合用户的反馈，去打磨产品细节。



## **（3）实战二：快速开发Agent** **套壳(难)**

**比如热点追踪助手 **[**https://www.coze.cn/template/agent/7434020892310700086?**](https://www.coze.cn/template/agent/7434020892310700086?)

点击运行

**确认结果正确后，复制输入示例**

改模板中的任务流，代码处理需要增加一个兜底逻辑



拼接 prompt 

> ## 需求 
> 
> 我要制作一个“热点ai搜集”网站工具。 
> 
> 用户输入：热点事件
> 
> 用户将会看到的输出：程序调用API, 返回的热点文字信息、图。 
> 
> 每次处理需要大概1分钟的时间，请增加足够好的loading动效和进度条，缓解用户焦虑。
> 
> 并且做一个很好的交互，提示用户不要走开，大约需要1分钟。
> 
> 请设置好合理的超时时间，网络请求你可以设置为5分钟(300秒)超时。 
> 
> 
> 
> ## 技术栈
> 
> Next.js(App    Router)
> 
> TailwindCSS
> 
> shadcn/ui
> 
> 
> 
> ## 设计需求
> 
> 1.界面精美、简洁。
> 
> 
> 
> ## API示例调用代码
> 
> curl-X POST 'https://api.coze.cn/v3/chat?'   \\
> 
> -H     "Authorization:Bearer     <REDACTED>"\\
> 
> 
> 
> -H      "Content-Type:application/json"\\
> 
> -d'\{
> 
> "bot_id":"7518334976321388556",
> 
> "workflow   id":"7518339855773564940", "user   id":"123456789",
> 
> "stream":true,
> 
> "additional_messages":\[ \{
> 
> "content":"hello",
> 
> "content  type":"text",
> 
> "role":"user",
> 
> "type":"question"
> 
> \}
> 
> \],
> 
> "parameters":\{ \}
> 
> 
> 
> **##** **API** **示例输入**
> 
> \[
> 
> \{
> 
> "content  type":"text",
> 
> "content":\{
> 
> "text":"华为",  "image_url":null,
> 
> "file   url":null
> 
> \}
> 
> 



**特别提醒**

- 调用API的时候，请你添加尽可能多的日志，方便我们排查问题

- 再次强调，API的超时时间设置为300秒

- Coze API返回的是一个异步任务状态，而不是直接的流式结果

- api调用的说明文档[https://www.coze.cn/open/docs/developer_guides/chat_v3](https://www.coze.cn/open/docs/developer_guides/chat_v3)



## **（4）实战三：自己构思Agent**  **(难)**



**案例：每日新闻摘要**

基于Coze  (扣子)平台搭建一个基于工作流的每日新闻摘要AI 智能体。智能体会根据用户提供的行业或关键词主题，自动检 索相关新闻并生成摘要和关键词，结果每天定时写入飞书多维表格。



**步骤1:创建智能体**



**步骤2:创建飞书多维表格** 

飞书开放平台 App ID

1. 进入飞书开放平台([https://open.feishu.cn](https://open.feishu.cn))并登录开发者账号。

2. 在左侧导航点击「应用」 →找到或创建你的企业自建应用。

3 . 进入应用详情页后，左侧点击 「凭证与基础信息」。

4. 在页面顶部即可看到 App  ID/App  Secret,点击右侧复制按钮即可拿到 App ID。(open.feishu.cn)

**如果你还没有应用，需要先「创建应用」** **→** **「企业自建应用」，填完名称后再进入上述页面**。

**发布应用**

- 多维表格文件夹 token(folder_token)

- 多维表格 (Bitable) 实际上存放在「云空间」的文件夹下，所以要取文件夹 token:

6. 在飞书客户端或浏览器打开「云空间」,进入你希望存放多维表格的那个文件夹。

7. 在地址栏(或「复制链接」得到的 URL)   里找到类似

[https://sistine-tech.feishu.cn/drive/folder/IyNufUsLUlwZ9LdprAncfyaCnEc](https://sistine-tech.feishu.cn/drive/folder/IyNufUsLUlwZ9LdprAncfyaCnEc)

8. /folder/ 之后、?之前的那一段就是 folder_token, 通常以 FLD 或 fld 开头。

9. 只需复制这串字符(不要包含斜杠或问号之后的参数)即可。( open.feishu.cn)



我的数据为： IyNufUsLUlwZ9LdprAncfyaCnEc

常见坑\&提示

**信息源：n8n工作流官方模板**

[**https://n8n.io/workflows/**](https://n8n.io/workflows/)

