# 12-2 Next.js框架
# 一、Next.js 是什么（框架级定义）
> **Next.js 是一个基于 React 的全栈 Web 框架**
> 
> 

关键词拆解：
- **基于 React**：UI 组件、状态模型、JSX 都来自 React
- **全栈**：前端页面 + 后端 API 在同一个项目
- **框架**：不仅是库，还规定了目录结构、构建方式、运行模式
一句话版本：
> **Next.js = React + 路由 + SSR + API + 构建 + 部署规范**
> 
> 

# 二、Next.js 要解决的核心问题
如果只用 React（如 Vite + React），你会遇到：
Next.js 的目标是：
> **让你“只写业务代码”，其它都交给框架**
> 
> 

# 三、Next.js 的整体架构（非常重要）
从运行视角看：
```Markdown
你的代码
↓
React 组件（UI）
↓
Next.js（路由 / 渲染 / 数据 / API）
↓
Node.js / Edge Runtime
↓
浏览器
```

Next.js 站在 **React 与运行环境之间**，做“调度者”。

# 四、Next.js 的四大核心模块
你可以用这 **4 个模块**提醒自己：
1. **路由系统（Routing）**
2. **渲染系统（Rendering）**
3. **数据系统（Data Fetching）**
4. **服务端能力（API / Middleware）**

下面逐个讲。

# 五、路由系统（文件即路由）
## 1️⃣ App Router（现代主流）
```Markdown
app/
 ├─ page.tsx        → /
 ├─ blog/
 │   └─ page.tsx    → /blog
 ├─ blog/[id]/
 │   └─ page.tsx    → /blog/123
 └─ api/
     └─ user/
         └─ route.ts → /api/user
```
特点：
- **无需注册路由**
- 目录结构 = URL 结构
- 页面与 API 同一套规则

## 2️⃣ Layout（页面骨架）
```JavaScript
// app/layout.tsx
export default function RootLayout({ children }) {
  return (
    <html>
      <body>
        <Header />
          {children}
      </body>
    </html>
  )
}
```

📌 Layout 是 Next.js 的“长期存在组件”

# 六、渲染系统（Next.js 的灵魂）
Next.js 支持 **多种渲染模式**，这是它比普通前端强的根本原因。

## 1️⃣ Server Side Rendering（SSR）
```TypeScript
fetch(url, { cache: "no-store" })
```
- 每次请求都在服务器渲染
- 实时数据
- SEO 好

## 2️⃣ Static Site Generation（SSG）
```TypeScript
fetch(url, { cache: "force-cache" })
```
- 构建时生成 HTML
- 访问极快
- 适合 Landing Page

## 3️⃣ Incremental Static Regeneration（ISR）
```TypeScript
fetch(url, { next: { revalidate: 60 } })
```
- 静态 + 自动更新
- 非常适合内容站 / AI 结果缓存

## 4️⃣ Client Side Rendering（CSR）
```TypeScript
'use client'
useEffect(() => {...})
```
- 纯浏览器渲染
- 用于交互区域

📌 **Next.js 可以在一个页面中混合使用这些模式**

# 七、Server Component vs Client Component
这是 App Router 的核心设计。

## Server Component（默认）
```JavaScript
export default function Page() {
  const data = getDataFromDB()
  return <div>{data}</div>
}
```
特点：
- 在服务器运行
- 不进 JS bundle
- 可直接访问数据库
- 极省性能

## Client Component
```JavaScript
'use client'

export default function Button() {
  return <button onClick={...}>Click</button>
}
```

特点：
- 在浏览器运行
- 用于交互

👉 **原则：能不 Client，就不 Client**

# 八、数据获取系统（Next.js 的工程价值）
Next.js 重写了 `fetch`，让它具备：
- 自动缓存
- 自动去重
- SSR / SSG 感知
- 服务器专用能力

```TypeScript
await fetch(url, {
  cache: "no-store",
  next: { revalidate: 30 },
})
```

📌 这是 Next.js 与普通 React 最大的工程差异。

# 九、API Routes（全栈能力）
## 1️⃣ 定义方式
```TypeScript
app/api/restore/route.ts
```

```TypeScript
export async function POST(req: Request) {
  return Response.json({ ok: true })
}
```

## 2️⃣ 特点
- 无 Express
- Web 标准
- 可流式（Streaming）
- 与前端零 CORS 成本

# 十、Middleware（请求级控制）

```JavaScript
// middleware.ts
export function middleware(req) {
  if (!req.cookies.get("token")) {
    return NextResponse.redirect("/login")
  }
}
```

适合：
- 登录态
- 灰度
- 地区限制

# 十一、构建与部署模型

## 构建阶段
- TypeScript → JavaScript
- JSX → JS
- Tree-shaking
- Code splitting

## 部署阶段
- Node Server
- Serverless
- Edge Functions

Next.js **天然支持 Serverless**

# 十二、Next.js 的“工程哲学”

你可以用这句话理解它：

> **让“Web 产品开发”像写一个后端服务一样有结构、有边界**
> 
> 

这也是它为什么特别适合：
- AI SaaS
- 海外产品
- 单人 / 小团队
- 快速验证

# 十三、Next.js 的优点与边界
## 优点
- SEO 极强
- 上线快
- 全栈
- 社区成熟

## 边界
- 不适合复杂后台系统
- 不适合高事务业务
- 不适合纯算法服务

# 最后一段「框架级总结」

> **React 解决“怎么画界面”**
> **Next.js 解决“怎么把产品跑起来并上线”**
> 
> 