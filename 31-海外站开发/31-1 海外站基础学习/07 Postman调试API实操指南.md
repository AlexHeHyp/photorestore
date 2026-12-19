# Postman 调试 API 实操指南

> 本文档摘自 [01 全流程_开发工具使用和VibeCoding.md](01%20全流程_开发工具使用和VibeCoding.md) 第五部分「API新手入门」中关于 Postman 调试 API 的内容，单独成篇方便开发时随时查阅。

---

## 一、为什么要用 Postman 调试 API？

如果我们「在实际写代码之前」，就先把 API 调通，会对 AI 写代码增加很大的确定性。

通过 Postman 的测试，我们可以「在实际写代码之前」，就集齐「API 调用四要素」。把四要素全部给到 AI 编程工具（v0 / Cursor / Claude Code），大概率可以一次做对。

## 二、API 调用四要素（核心方法论）

调用所有 API 都一样，需要凑齐以下要素。
只要凑齐以下要素，无论是人类程序员还是 AI 程序员，都可以一次性调试 API 成功。
反之，如果 API 调用不成功，往往是这四个要求的一个或多个有问题。

1. **API KEY**（有些平台叫令牌、有些叫 API Secret）
2. **API 调用的示例代码**
3. **API 调用的示例输入**
4. **API 调用的示例输出**

我们可以使用 Postman，提前测试「四要素」是否有问题。

## 三、Postman 快速上手

Postman 有多种形态，包括网页版、电脑客户端、Cursor 插件等等。**建议新手用网页版 Postman**：<https://www.postman.com/>

因为在网页版上，我们可以借助 Dia 等优秀的浏览器，帮助我们更好的学习。

### 通用操作流程

1. 打开 <https://www.postman.com/>，登录
2. 点击 **Send Request**
3. 点击 **Import**，把你从 API 文档复制的 CURL 代码粘贴给它
4. 可以点击 **Import Without Saving**（点击 Import Into Collection 也可以）
5. 点击 **Headers**，把里面的 `$OPENROUTER_API_KEY` 改成你真实的 KEY
   - （注：这是「四要素」里的「API KEY」）
6. 点击 **Body**，在里面修改你实际的「请求」（Request Body）
   - （注：这是「四要素」里的「示例输入」）
7. 点击 **Send**，就可以看到 API 的返回结果了。包括「状态码」和「返回内容」（Response Body）
   - （注：这是「四要素」里的「示例输出」）

### 注意

- 也可以不修改，直接用文档给的默认值。
- 格式是 JSON 格式。如果不明白什么是 JSON，可以问问 ChatGPT。

---

## 四、实操一：使用 Postman 调试大语言模型 API

本次主要用 [evolink](https://docs.evolink.ai/cn/api-manual/language-series/gemini-2.5-flash/openai-sdk/openai-sdk-quickstart) 的预制菜，大家可以去这里看文档：
<https://docs.evolink.ai/cn/api-manual/language-series/gemini-2.5-flash/openai-sdk/openai-sdk-quickstart>

先去自己注册创建 API Key（或者临时用之前文档里提供的）。

进去点击 API，复制 CURL 示例代码。
（注：这是四要素里的「示例代码」）

然后按照上文「Postman 快速上手」的流程：粘贴 Import → 改 Headers 里的 KEY → 改 Body → Send。

---

## 五、实操二：使用 Postman 调试图片生成模型 API

以火山引擎 <https://www.volcengine.com/> 的 Seedream 模型为例。
Seedream 模型是世界一流的图片类 AI 模型，无论是文字转图片还是图片编辑，都很能打，不亚于 Google Nano Banana。

### 步骤

1. 注册、登录火山引擎，到首页，点击选择 **豆包·Seedream 模型**。点击后，它会带我们来到这个地址 <https://www.volcengine.com/experience/ark?launch=seedream>
2. 右上角**接入**
3. **创建 API**，如果好了直接复制
4. 复制到 Postman 运行
5. 找两张图片，一张是电商模特照，一张是衣服
6. 写提示词

提示词：

```text
让图片1里的人穿上图片2的衣服
```

示例图片：

- 模特照：<https://pic1.zhimg.com/v2-1b2e5b5432e2ea5b76abbeff63cc5ac0_1440w.jpg>
- 衣服：<https://www.syq666.com/file/upload/202009/09/17344612749.jpg>

### 生图请求（提交任务）

信息填好后，丢去 Postman，打开 Import 粘贴：

```bash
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

### 查询任务结果（异步接口）

evolink 是**异步返回**的。生图请求会返回一个 taskid，拿这个 taskid 去调结果查询接口。

看文档：<https://docs.evolink.ai/cn/api-manual/task-management/get-task-detail>

```bash
curl --request GET \
  --url https://api.evolink.ai/v1/tasks/task-unified-1763611880-q3ugnj5v \
  --header 'Authorization: Bearer <token>'
```

查询结果里会包含生图结果的临时访问地址（火山引擎 TOS 临时签名链接，有时效性）。

> 是不是这是你做的第一个 AI API 产品开发？以前都是在用别人的，现在通过 API 也可以自己做了。

---

## 六、调试完成后：构造「API 四要素」保存备用

【重要】调试完成后，构造我们需要的完整 API 说明备用，后面的开发会用到（例如写给 v0 / Cursor / Claude Code 的需求文档中的「API」章节）。**请不要直接复制别人的！你自己完成。**

可以参考以下格式：

- **API 代码**（curl 代码）—— 上文已经讲了
- **API Key** —— 上文已经讲了
- **API 示例输入**（Postman 请求的 body）
- **API 示例输出**（Postman 返回结果里的 body）

构造后找一个地方存起来，推荐飞书文档或者其他笔记软件。

### 参考模板（以 OpenRouter 调用 gemini-2.5-flash 为例）

````markdown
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
                "content": "This image shows a **wooden boardwalk cutting through a vibrant green field under a wide, blue sky with scattered clouds**.\n\nHere's a breakdown of the key elements:\n\n*   **Sky:** ...\n*   **Field/Meadow:** ...\n*   **Boardwalk:** ...\n*   **Trees/Shrubs:** ...\n\nThe image has a bright, natural, and inviting atmosphere, suggesting a peaceful walk through a natural landscape.",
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
````

（示例输出中的 content 已截断，实际使用时请保存 Postman 返回的完整 body。）
