# 10-1 Vibe Coding--AI换衣服

## （一）第一次沟通
### （1）需求
我打算做一个AI换衣服的产品。  
流量获取思路： 社交媒体引流  
付费思路：免费版有水印，并且最多只能穿一件衣服；付费版没有水印，可以让一个模特同时穿1～3件衣服。  
||次数限制|水印|单次试穿衣服数量限制|
|---|---|---|---|
|匿名用户|啥都不让用，必须登录|-|啥都不让用|
|已登的免费用户|3次/天|有|1|
|付费用户|20次/天|无|3|

### （2）技术方案
我们只需要依赖Seedream-4这一款API，即可完成核心功能。  
Seedream-4的API文档，在这里 https://www.volcengine.com/docs/82379/1541523  

### （3）API
对于用户传的图片，我们使用Base64的方式。  
- Base64编码：请遵循此格式data:image/<图片格式>;base64,<Base64编码>。注意 <图片格式> 需小写，如 data:image/png;base64,<base64_image>。  
你可以参考的API文档： https://www.volcengine.com/docs/82379/1541523  
和： https://www.volcengine.com/docs/82379/1824121#%E5%A4%9A%E5%9B%BE%E8%9E%8D%E5%90%88%EF%BC%88%E5%A4%9A%E5%9B%BE%E8%BE%93%E5%85%A5%E5%8D%95%E5%9B%BE%E8%BE%93%E5%87%BA%EF%BC%89  

### （4）API KEY：
请把Key放到.env.local里。  

### （5）调用代码：  
```
curl https://ark.cn-beijing.volces.com/api/v3/images/generations
-H "Content-Type: application/json"
-H "Authorization: Bearer $ARK_API_KEY"
-d '{
"model": "doubao-seedream-4-0-250828",
"prompt": "将图1的服装换为图2的服装",
"image": ["https://ark-project.tos-cn-beijing.volces.com/doc_image/seedream4_imagesToimage_1.png", "https://ark-project.tos-cn-beijing.volces.com/doc_image/seedream4_imagesToimage_2.png"],
"sequential_image_generation": "disabled",
"size": "2K"
}'
```

### （6）示例输出
```
{
"model": "doubao-seedream-4-0-250828",
"created": 1757323224,
"data": [
  {
    "url": "https://...",
    "size": "1760x2368"
  }
],

"usage": {
  "generated_images": 1,
  "output_tokens": 16280,
  "total_tokens": 16280
}
}
```

### （7）核心交互
我希望在网站的Hero区域即可出现下面的界面  
![image.png](图片和附件/image.png)  

### （8）你的工作
- 首先将.env.example 文件复制，更名为 .env.local 。在开发期间， .env.local  是我们的配置文件地址。
- 完成核心交互、核心功能。不要做任何的数据库、用户认证。保证核心功能是通的
- 列出开发计划。先不要急着写代码。
- 如果有什么需要我参与决策的，请告诉我
- ultrathink

---

## （二）第二次沟通
### （1）背景
- 通过刚才的工作，我们已经在首页Hero区域完成了基础功能，经过测试，功能完全正常。
- 我们也已经在.env里配置好了数据库、登录、creem支付。

### （2）需求
1. 文案工作。 请整体遍历我们项目中文案，根据我们的核心功能，修改所有文案。我们的产品名称是ClothCraft，域名是 clothycraft.ai 。注意：项目是支持多语言的。
2. 更换主题颜色。详见下面的「主题颜色」。
3. 实现不同种类用户的功能区分。
    1. 匿名用户：无法使用，如果尝试点击按钮，则提示登录。
    2. 普通的免费登录用户：每天最多使用3次；每次使用，最多只能选择1件衣服；生成的图片有水印，水印写上我们的产品名 ClothCraft
    3. 付费用户：每天最多使用20次；每次使用，可以选择1～3件衣服；生成的图片没有水印。

### （3）主题颜色
图片是主题预览
![image.png](图片和附件/image%201.png)

下面代码是主题颜色

```SQL
:root {
  --background: oklch(1 0 0);
  --foreground: oklch(0.145 0 0);
  --card: oklch(1 0 0);
  --card-foreground: oklch(0.145 0 0);
  --popover: oklch(1 0 0);
  --popover-foreground: oklch(0.145 0 0);
  --primary: oklch(0.648 0.2 131.684);
  --primary-foreground: oklch(0.986 0.031 120.757);
  --secondary: oklch(0.97 0 0);
  --secondary-foreground: oklch(0.205 0 0);
  --muted: oklch(0.97 0 0);
  --muted-foreground: oklch(0.556 0 0);
  --accent: oklch(0.97 0 0);
  --accent-foreground: oklch(0.205 0 0);
  --destructive: oklch(0.577 0.245 27.325);
  --destructive-foreground: oklch(1 0 0);
  --border: oklch(0.922 0 0);
  --input: oklch(0.922 0 0);
  --ring: oklch(0.841 0.238 128.85);
  --chart-1: oklch(0.871 0.15 154.449);
  --chart-2: oklch(0.723 0.219 149.579);
  --chart-3: oklch(0.627 0.194 149.214);
  --chart-4: oklch(0.527 0.154 150.069);
  --chart-5: oklch(0.448 0.119 151.328);
  --sidebar: oklch(0.985 0 0);
  --sidebar-foreground: oklch(0.145 0 0);
  --sidebar-primary: oklch(0.648 0.2 131.684);
  --sidebar-primary-foreground: oklch(0.986 0.031 120.757);
  --sidebar-accent: oklch(0.97 0 0);
  --sidebar-accent-foreground: oklch(0.205 0 0);
  --sidebar-border: oklch(0.922 0 0);
  --sidebar-ring: oklch(0.841 0.238 128.85);
  --header: oklch(1 0 0);
  --header-foreground: oklch(0.145 0 0);
  --footer: oklch(1 0 0);
  --footer-foreground: oklch(0.145 0 0);
  --code: oklch(1 0 0);
  --code-foreground: oklch(0.708 0 0);
  --code-highlight: oklch(0.27 0 0);
  --code-number: oklch(0.72 0 0);
  --code-selection: oklch(0.922 0 0);
  --code-border: oklch(0.922 0 0);
  --radius: 0.5rem;
}

.dark {
  --background: oklch(0.145 0 0);
  --foreground: oklch(0.985 0 0);
  --card: oklch(0.205 0 0);
  --card-foreground: oklch(0.985 0 0);
  --popover: oklch(0.269 0 0);
  --popover-foreground: oklch(0.985 0 0);
  --primary: oklch(0.648 0.2 131.684);
  --primary-foreground: oklch(0.986 0.031 120.757);
  --secondary: oklch(0.269 0 0);
  --secondary-foreground: oklch(0.985 0 0);
  --muted: oklch(0.269 0 0);
  --muted-foreground: oklch(0.708 0 0);
  --accent: oklch(0.371 0 0);
  --accent-foreground: oklch(0.985 0 0);
  --destructive: oklch(0.704 0.191 22.216);
  --destructive-foreground: oklch(0.985 0 0);
  --border: oklch(1 0 0 / 10%);
  --input: oklch(1 0 0 / 15%);
  --ring: oklch(0.405 0.101 131.063);
  --chart-1: oklch(87% 0 0);
  --chart-2: oklch(70.8% 0 0);
  --chart-3: oklch(55.6% 0 0);
  --chart-4: oklch(43.9% 0 0);
  --chart-5: oklch(37.1% 0 0);
  --sidebar: oklch(0.205 0 0);
  --sidebar-foreground: oklch(0.985 0 0);
  --sidebar-primary: oklch(0.768 0.233 130.85);
  --sidebar-primary-foreground: oklch(0.986 0.031 120.757);
  --sidebar-accent: oklch(0.269 0 0);
  --sidebar-accent-foreground: oklch(0.985 0 0);
  --sidebar-border: oklch(1 0 0 / 10%);
  --sidebar-ring: oklch(0.405 0.101 131.063);
  --header: oklch(0.145 0 0);
  --header-foreground: oklch(0.985 0 0);
  --footer: oklch(0.145 0 0);
  --footer-foreground: oklch(0.985 0 0);
  --code: oklch(0.2 0 0);
  --code-foreground: oklch(0.708 0 0);
  --code-highlight: oklch(0.27 0 0);
  --code-number: oklch(0.72 0 0);
  --code-selection: oklch(0.922 0 0);
  --code-border: oklch(1 0 0 / 10%);
  --radius: 0.5rem;
}
```

### （4）你的工作
1. 请仔细理解需求，完成开发计划。别急着写代码。
2. 如果遇到需要我拍板的，请告诉我，和我讨论。
3. ultrathink