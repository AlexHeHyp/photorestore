# 04-ShipAny脚手架及解读

主要有2个可参考使用的脚手架：
（1）[MKSAAS](https://mksaas.com/)  
（2）[SHIPANY](https://shipany.ai/?ivt=ytai)  

# ShipAny Template Two - 深度项目分析报告

> 分析时间: 2025-11-20
> 
> 分析工具: Claude 4.5 Sonnet (Deep Analysis)
> 
> 项目版本: 1.2.0
> 
> 

---

## 📋 目录

1. [项目概述](\#1-项目概述)
2. [技术架构](\#2-技术架构)
3. [核心模块分析](\#3-核心模块分析)
4. [数据库架构](\#4-数据库架构)
5. [API路由映射](\#5-api路由映射)
6. [函数地图](\#6-函数地图)
7. [业务流程分析](\#7-业务流程分析)
8. [扩展系统](\#8-扩展系统)
9. [安全与权限](\#9-安全与权限)
10. [性能优化](\#10-性能优化)
11. [部署架构](\#11-部署架构)
12. [最佳实践](\#12-最佳实践)

---

## 1. 项目概述
### 1.1 项目定位
**ShipAny Template Two** 是一个**企业级 AI SaaS 应用全栈模板**，专为快速构建商业化 AI 产品而设计。这是一个**付费商业模板**，提供从认证、支付、AI集成到内容管理的完整解决方案。

### 1.2 核心特性
- ✅ **生产就绪**: 包含完整的用户认证、支付处理、权限管理
- ✅ **AI原生**: 支持多种AI能力（图片、音乐、视频、文本、语音生成）
- ✅ **多支付支持**: Stripe、PayPal、Creem三种支付方式
- ✅ **订阅系统**: 完整的订阅和积分管理
- ✅ **国际化**: 内置英文和中文支持
- ✅ **企业级权限**: RBAC权限管理系统
- ✅ **管理后台**: 功能完整的管理控制面板

### 1.3 适用场景
1. **AI图片生成平台** (类似 Midjourney/Stable Diffusion)
2. **AI音乐创作工具** (类似 Suno/Udio)
3. **AI聊天机器人** (类似 ChatGPT)
4. **AI内容创作平台** (写作、营销文案)
5. **综合AI工具平台** (多功能集成)

---

## 2. 技术架构
### 2.1 技术栈总览
```Plain Text
前端层 (Frontend)
├── Next.js 16.0 (App Router)
├── React 19.2
├── TypeScript 5.x
├── Tailwind CSS 4
└── Shadcn UI组件库

数据层 (Data)
├── Drizzle ORM 0.44
├── PostgreSQL / SQLite / MySQL
└── Better Auth 1.3

AI集成 (AI)
├── Vercel AI SDK 5.0
├── Replicate
└── 自定义AI提供商

支付集成 (Payment)
├── Stripe 18.5
├── PayPal SDK
└── Creem 0.3

基础设施 (Infrastructure)
├── Vercel / Cloudflare
├── Docker
└── Node.js Runtime
```

### 2.2 项目结构
```Plain Text
shipany-template-two-dev/
│
├── src/                          # 源代码目录
│   ├── app/                      # Next.js App Router
│   │   ├── [locale]/             # 国际化路由
│   │   │   ├── (admin)/          # 管理后台
│   │   │   ├── (auth)/           # 认证页面
│   │   │   ├── (chat)/           # 聊天功能
│   │   │   ├── (docs)/           # 文档页面
│   │   │   └── (landing)/        # 落地页
│   │   └── api/                  # API路由
│   │       ├── ai/               # AI生成接口
│   │       ├── auth/             # 认证接口
│   │       ├── chat/             # 聊天接口
│   │       ├── payment/          # 支付接口
│   │       └── user/             # 用户接口
│   │
│   ├── core/                     # 核心功能
│   │   ├── auth/                 # 认证核心
│   │   ├── db/                   # 数据库连接
│   │   ├── i18n/                 # 国际化
│   │   └── rbac/                 # 权限系统
│   │
│   ├── shared/                   # 共享模块
│   │   ├── blocks/               # UI区块组件
│   │   ├── components/           # UI组件
│   │   ├── contexts/             # React Contexts
│   │   ├── hooks/                # 自定义Hooks
│   │   ├── lib/                  # 工具函数
│   │   ├── models/               # 数据模型
│   │   ├── services/             # 业务服务
│   │   └── types/                # TypeScript类型
│   │
│   ├── extensions/               # 扩展系统
│   │   ├── ai/                   # AI提供商
│   │   ├── payment/              # 支付提供商
│   │   ├── storage/              # 存储服务
│   │   ├── email/                # 邮件服务
│   │   ├── analytics/            # 分析工具
│   │   ├── ads/                  # 广告系统
│   │   ├── affiliate/            # 联盟营销
│   │   └── customer-service/     # 客服工具
│   │
│   ├── themes/                   # 主题系统
│   │   └── default/              # 默认主题
│   │
│   └── config/                   # 配置文件
│       ├── db/                   # 数据库Schema
│       ├── locale/               # 国际化文本
│       ├── style/                # 全局样式
│       └── theme/                # 主题配置
│
├── content/                      # 内容文件
│   ├── docs/                     # 文档内容
│   ├── pages/                    # 静态页面
│   └── posts/                    # 博客文章
│
├── public/                       # 静态资源
├── scripts/                      # 工具脚本
└── package.json                  # 依赖配置
```

### 2.3 核心依赖分析
#### （1）前端框架 (Frontend)
- **Next.js 16.0**: 使用最新的App Router、Server Components
- **React 19.2**: 利用最新的并发特性
- **TypeScript 5.x**: 强类型支持
- **Tailwind CSS 4**: 原子化CSS
- **React Compiler**: 性能优化

#### （2）UI组件 (UI Components)
- **Shadcn UI**: 基于Radix UI的组件库
- **Framer Motion**: 动画库
- **Lucide React**: 图标库
- **Recharts**: 图表库

#### （3）数据管理 (Data)
- **Drizzle ORM**: 类型安全的ORM
- **Better Auth**: 现代化认证库
- **Zod**: Schema验证

#### （4）AI能力 (AI)
- **Vercel AI SDK**: AI功能集成
- **Replicate**: AI模型调用
- **Streamdown**: 流式响应处理

#### （5）支付系统 (Payment)
- **Stripe**: 国际主流支付
- **PayPal**: 备选支付方式
- **Creem**: 专业支付解决方案

---

## 3. 核心模块分析

### 3.1 认证系统 (Authentication)

#### 3.1.1 架构设计

```TypeScript
// src/core/auth/config.ts
核心配置:
- Better Auth 作为认证引擎
- Drizzle Adapter 数据库适配
- 静态配置 + 动态配置分离
- 零数据库调用的构建时配置
```

#### 3.1.2 认证功能

**（1）支持的认证方式:**
- ✅ 邮箱密码登录
- ✅ Google OAuth
- ✅ GitHub OAuth
- ✅ Google One Tap 快速登录
- ✅ 邮箱验证

**（2）会话管理:**
- Session-based 认证
- Token刷新机制
- IP和UserAgent追踪
- 自动过期处理

#### 3.1.3 关键函数

```TypeScript
// 获取认证配置 (动态)
async function getAuthOptions(): Promise<AuthOptions>

// 获取社交登录提供商
async function getSocialProviders(configs: Configs): Promise<Providers>

// 获取数据库提供商类型
function getDatabaseProvider(provider: string): 'sqlite' | 'pg' | 'mysql'
```

### 3.2 支付系统 (Payment System)

#### 3.2.1 支付架构

```Plain Text
PaymentManager (支付管理器)
├── StripeProvider (Stripe提供商)
├── PayPalProvider (PayPal提供商)
└── CreemProvider (Creem提供商)

功能模块:
├── 创建支付 (createPayment)
├── 获取支付会话 (getPaymentSession)
├── 处理Webhook (getPaymentEvent)
├── 获取发票 (getPaymentInvoice)
├── 管理订阅 (cancelSubscription)
└── 获取账单页面 (getPaymentBilling)
```

#### 3.2.2 支付流程

```Plain Text
1. 用户选择套餐
   ↓
2. POST /api/payment/checkout
   - 验证用户登录
   - 验证套餐信息
   - 创建订单记录 (status: PENDING)
   - 调用支付提供商
   - 更新订单 (status: CREATED)
   ↓
3. 用户跳转到支付页面
   ↓
4. 支付完成后回调
   - GET /api/payment/callback?order_no=xxx
   - 查询支付状态
   - 更新订单 (status: PAID)
   ↓
5. Webhook通知
   - POST /api/payment/notify/[provider]
   - 验证签名
   - 处理支付事件
   - 发放积分/激活订阅
```

#### 3.2.3 核心函数

**（1）支付服务**

```TypeScript
// 获取支付服务实例
async function getPaymentService(): Promise<PaymentManager>

// 处理支付成功
async function handlePaymentSuccess({
  order: Order,
  session: PaymentSession
}): Promise<void>

// 处理订阅续费
async function handleSubscriptionRenewal({
  subscription: Subscription,
  session: PaymentSession
}): Promise<void>

// 处理订阅取消
async function handleSubscriptionCanceled({
  subscription: Subscription,
  session: PaymentSession
}): Promise<void>
```

#### 3.2.4 支付类型

**（1）一次性支付 (One-time):**
- 单次购买积分
- 即时到账
- 支持优惠码

**（2）订阅支付 (Subscription):**
- 按周期收费 (日/周/月/年)
- 自动续费
- 支持试用期
- 可取消管理

### 3.3 AI集成系统

#### 3.3.1 AI架构

```Plain Text
AIManager (AI管理器)
├── KieProvider (Kie提供商)
└── ReplicateProvider (Replicate提供商)

支持的AI类型:
├── MUSIC (音乐生成)
├── IMAGE (图片生成)
├── VIDEO (视频生成)
├── TEXT (文本生成)
└── SPEECH (语音生成)
```

#### 3.3.2 AI生成流程

```Plain Text
1. 用户发起生成请求
   ↓
2. POST /api/ai/generate
   - 验证用户登录
   - 检查积分余额
   - 创建AI任务 (status: PENDING)
   - 调用AI提供商
   ↓
3. 异步生成
   - AI提供商处理
   - 回调通知
   ↓
4. 查询任务状态
   - GET /api/ai/query
   - 更新任务状态
   - 扣除积分 (完成时)
   ↓
5. 返回结果
   - 生成的内容URL
   - 元数据信息
```

#### 3.3.3 核心函数

```TypeScript
// 获取AI服务
async function getAIService(): Promise<AIManager>

// AI提供商接口
interface AIProvider {
  generate({ params }: { params: AIGenerateParams }): Promise<AITaskResult>
  query?({ taskId }: { taskId: string }): Promise<AITaskResult>
}

// AI生成参数
interface AIGenerateParams {
  mediaType: AIMediaType
  prompt: string
  model?: string
  options?: any
  callbackUrl?: string
  stream?: boolean
  async?: boolean
}
```

#### 3.3.4 积分扣除策略

```TypeScript
// src/app/api/ai/generate/route.ts

积分消耗规则:
- 文本转图片 (text-to-image): 2积分
- 图片转图片 (image-to-image): 4积分
- 音乐生成 (text-to-music): 10积分
- 其他类型: 配置化
```

### 3.4 积分系统 (Credit System)

#### 3.4.1 积分架构

```Plain Text
积分管理系统:
├── 积分授予 (Grant)
│   ├── 支付获得
│   ├── 订阅获得
│   ├── 赠送积分
│   └── 奖励积分
│
├── 积分消耗 (Consume)
│   ├── FIFO队列消耗
│   ├── 按过期时间排序
│   └── 原子性事务
│
└── 积分查询
    ├── 剩余积分
    ├── 交易历史
    └── 过期管理
```

#### 3.4.2 FIFO积分消耗算法

```TypeScript
// src/shared/models/credit.ts

核心特性:
1. 先进先出 (FIFO) - 优先消耗即将过期的积分
2. 批处理查询 - 每次处理1000条记录
3. 行锁保护 - SELECT ... FOR UPDATE
4. 原子性事务 - 保证数据一致性
5. 详细日志 - 记录消耗详情

算法流程:
1. 检查积分余额
2. 按过期时间排序获取可用积分
3. 批量消耗 (优先消耗临期积分)
4. 更新剩余积分
5. 创建消耗记录
```

#### 3.4.3 积分过期管理

```TypeScript
// 计算积分过期时间
function calculateCreditExpirationTime({
  creditsValidDays: number,    // 积分有效天数
  currentPeriodEnd?: Date       // 订阅周期结束时间
}): Date | null {
  // 订阅积分: 随订阅周期过期
  // 一次性积分: 按有效天数过期
  // 永久积分: 返回null
}
```

#### 3.4.4 核心函数

```TypeScript
// 创建积分
async function createCredit(newCredit: NewCredit): Promise<Credit>

// 消耗积分 (FIFO)
async function consumeCredits({
  userId: string,
  credits: number,
  scene?: string,
  description?: string,
  metadata?: string
}): Promise<NewCredit>

// 获取剩余积分
async function getRemainingCredits(userId: string): Promise<number>

// 获取积分列表
async function getCredits({
  userId?: string,
  status?: CreditStatus,
  transactionType?: CreditTransactionType,
  page?: number,
  limit?: number
}): Promise<Credit[]>
```

### 3.5 权限系统 (RBAC)
#### 3.5.1 RBAC架构
```Plain Text
RBAC系统结构:
├── Role (角色)
│   ├── super_admin (超级管理员)
│   ├── admin (管理员)
│   ├── editor (编辑)
│   └── viewer (查看者)
│
├── Permission (权限)
│   ├── 资源 (Resource): users, posts, settings
│   ├── 操作 (Action): read, write, delete
│   └── 代码 (Code): admin.users.read
│
├── RolePermission (角色-权限关联)
│   └── 多对多关系
│
└── UserRole (用户-角色关联)
    ├── 多对多关系
    └── 支持过期时间
```

#### 3.5.2 权限检查机制

```TypeScript
// 权限检查支持通配符
// 例如: admin.* 拥有所有 admin.xxx 权限

async function hasPermission(
  userId: string,
  permissionCode: string
): Promise<boolean> {
  // 1. 获取用户所有权限
  // 2. 精确匹配
  // 3. 通配符匹配 (admin.*, admin.users.*)
  // 4. 超级权限匹配 (*)
}
```

#### 3.5.3 权限常量

```TypeScript
// src/core/rbac/permission.ts

export const PERMISSIONS = {
  // 管理后台访问
  ADMIN_ACCESS: 'admin.access',
  
  // 用户管理
  USERS_READ: 'admin.users.read',
  USERS_WRITE: 'admin.users.write',
  USERS_DELETE: 'admin.users.delete',
  
  // 文章管理
  POSTS_READ: 'admin.posts.read',
  POSTS_WRITE: 'admin.posts.write',
  POSTS_DELETE: 'admin.posts.delete',
  
  // 支付管理
  PAYMENTS_READ: 'admin.payments.read',
  
  // 订阅管理
  SUBSCRIPTIONS_READ: 'admin.subscriptions.read',
  
  // 积分管理
  CREDITS_READ: 'admin.credits.read',
  CREDITS_WRITE: 'admin.credits.write',
  
  // 设置管理
  SETTINGS_READ: 'admin.settings.read',
  SETTINGS_WRITE: 'admin.settings.write',
  
  // AI任务管理
  AITASKS_READ: 'admin.ai-tasks.read',
  AITASKS_WRITE: 'admin.ai-tasks.write',
  AITASKS_DELETE: 'admin.ai-tasks.delete',
}
```

#### 3.5.4 权限守卫函数

```TypeScript
// 要求特定权限
async function requirePermission({
  code: string,
  redirectUrl?: string,
  locale?: string
}): Promise<void>

// 要求任一权限
async function requireAnyPermission({
  codes: string[],
  redirectUrl?: string,
  locale?: string
}): Promise<void>

// 要求所有权限
async function requireAllPermissions({
  codes: string[],
  redirectUrl?: string,
  locale?: string
}): Promise<void>

// 要求特定角色
async function requireRole({
  roleName: string,
  redirectUrl?: string,
  locale?: string
}): Promise<void>

// 检查管理员权限
async function requireAdminAccess({
  redirectUrl?: string,
  locale?: string
}): Promise<void>

// 高阶函数包装器
function withPermission<T>(handler: T, { code, locale }): T
function withRole<T>(handler: T, { roleName, locale }): T
```

### 3.6 聊天系统 (Chat System)
#### 3.6.1 聊天架构

```Plain Text
聊天系统:
├── Chat (会话)
│   ├── 会话ID
│   ├── 模型选择
│   ├── 提供商
│   ├── 会话标题
│   └── 元数据
│
└── ChatMessage (消息)
    ├── 消息ID
    ├── 角色 (user/assistant)
    ├── 内容部分 (parts)
    ├── 元数据
    └── 状态
```

#### 3.6.2 API端点

```Plain Text
POST /api/chat/new          # 创建新会话
POST /api/chat              # 发送消息 (流式)
GET  /api/chat/list         # 获取会话列表
GET  /api/chat/info         # 获取会话详情
GET  /api/chat/messages     # 获取消息历史
```

### 3.7 内容管理 (CMS)

#### 3.7.1 内容架构

```Plain Text
内容系统:
├── Post (文章)
│   ├── 标题、描述、内容
│   ├── 分类和标签
│   ├── 作者信息
│   ├── 状态管理
│   └── SEO优化
│
└── Taxonomy (分类法)
    ├── 类型 (category/tag)
    ├── 层级关系
    ├── Slug
    └── 元数据
```

#### 3.7.2 MDX支持
- 使用 Fumadocs 进行文档管理
- 支持 MDX 组件
- 代码高亮
- 目录生成
- 搜索功能

---

## 4. 数据库架构

### 4.1 ER关系图

```Plain Text
用户认证相关:
user (用户)
  ├─1:N─> session (会话)
  ├─1:N─> account (第三方账号)
  ├─1:N─> user_role (用户角色)
  ├─1:N─> order (订单)
  ├─1:N─> subscription (订阅)
  ├─1:N─> credit (积分)
  ├─1:N─> ai_task (AI任务)
  ├─1:N─> chat (聊天)
  └─1:N─> chat_message (聊天消息)

权限系统:
role (角色)
  ├─1:N─> role_permission (角色权限)
  └─1:N─> user_role (用户角色)

permission (权限)
  └─1:N─> role_permission (角色权限)

内容管理:
taxonomy (分类)
  └─1:N─> post (文章引用)

订单关联:
order (订单)
  ├─1:1─> subscription (订阅)
  └─1:N─> credit (积分)

订阅关联:
subscription (订阅)
  └─1:N─> credit (积分)
```

### 4.2 核心数据表

#### 4.2.1 用户表 (user)

```SQL
CREATE TABLE user (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT UNIQUE NOT NULL,
  email_verified BOOLEAN DEFAULT FALSE,
  image TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

索引:
- idx_user_name (name)
- idx_user_created_at (created_at)
```

#### 4.2.2 订单表 (order)

```SQL
CREATE TABLE order (
  id TEXT PRIMARY KEY,
  order_no TEXT UNIQUE NOT NULL,
  user_id TEXT NOT NULL REFERENCES user(id),
  status TEXT NOT NULL,                    -- created, paid, failed
  amount INTEGER NOT NULL,                 -- 金额(分)
  currency TEXT NOT NULL,
  payment_type TEXT,                       -- one_time, subscription
  payment_interval TEXT,                   -- day, week, month, year
  payment_provider TEXT NOT NULL,
  payment_session_id TEXT,
  checkout_info TEXT NOT NULL,
  checkout_result TEXT,
  payment_result TEXT,
  discount_code TEXT,
  discount_amount INTEGER,
  payment_amount INTEGER,
  payment_currency TEXT,
  paid_at TIMESTAMP,
  created_at TIMESTAMP DEFAULT NOW(),
  -- ... 更多字段
);

索引:
- idx_order_user_status_payment_type (user_id, status, payment_type)
- idx_order_transaction_provider (transaction_id, payment_provider)
- idx_order_created_at (created_at)
```

#### 4.2.3 订阅表 (subscription)

```SQL
CREATE TABLE subscription (
  id TEXT PRIMARY KEY,
  subscription_no TEXT UNIQUE NOT NULL,
  user_id TEXT NOT NULL REFERENCES user(id),
  status TEXT NOT NULL,                    -- active, canceled, expired
  payment_provider TEXT NOT NULL,
  subscription_id TEXT NOT NULL,           -- 提供商订阅ID
  product_id TEXT,
  amount INTEGER,
  currency TEXT,
  interval TEXT,                           -- day, week, month, year
  interval_count INTEGER,
  current_period_start TIMESTAMP,
  current_period_end TIMESTAMP,
  canceled_at TIMESTAMP,
  created_at TIMESTAMP DEFAULT NOW(),
  -- ... 更多字段
);

索引:
- idx_subscription_user_status_interval (user_id, status, interval)
- idx_subscription_provider_id (subscription_id, payment_provider)
- idx_subscription_created_at (created_at)
```

#### 4.2.4 积分表 (credit)

```SQL
CREATE TABLE credit (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES user(id),
  order_no TEXT,
  subscription_no TEXT,
  transaction_no TEXT UNIQUE NOT NULL,
  transaction_type TEXT NOT NULL,          -- grant, consume
  transaction_scene TEXT,                  -- payment, subscription, gift
  credits INTEGER NOT NULL,                -- 正数或负数
  remaining_credits INTEGER DEFAULT 0,     -- 剩余积分
  description TEXT,
  expires_at TIMESTAMP,                    -- 过期时间
  status TEXT NOT NULL,                    -- active, expired, deleted
  created_at TIMESTAMP DEFAULT NOW(),
  consumed_detail TEXT,                    -- 消耗详情
  metadata TEXT
);

关键索引 (FIFO消耗):
- idx_credit_consume_fifo (user_id, status, transaction_type, 
                           remaining_credits, expires_at)
- idx_credit_order_no (order_no)
- idx_credit_subscription_no (subscription_no)
```

#### 4.2.5 AI任务表 (ai\_task)

```SQL
CREATE TABLE ai_task (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES user(id),
  media_type TEXT NOT NULL,                -- music, image, video, text
  provider TEXT NOT NULL,
  model TEXT NOT NULL,
  prompt TEXT NOT NULL,
  options TEXT,
  status TEXT NOT NULL,                    -- pending, processing, success
  task_id TEXT,                            -- 提供商任务ID
  task_info TEXT,
  task_result TEXT,
  cost_credits INTEGER DEFAULT 0,
  scene TEXT DEFAULT '',
  credit_id TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);

索引:
- idx_ai_task_user_media_type (user_id, media_type)
- idx_ai_task_media_type_status (media_type, status)
```

#### 4.2.6 RBAC权限表

```SQL
-- 角色表
CREATE TABLE role (
  id TEXT PRIMARY KEY,
  name TEXT UNIQUE NOT NULL,
  title TEXT NOT NULL,
  description TEXT,
  status TEXT NOT NULL,
  sort INTEGER DEFAULT 0,
  created_at TIMESTAMP DEFAULT NOW()
);

-- 权限表
CREATE TABLE permission (
  id TEXT PRIMARY KEY,
  code TEXT UNIQUE NOT NULL,
  resource TEXT NOT NULL,
  action TEXT NOT NULL,
  title TEXT NOT NULL,
  description TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);

-- 角色权限关联表
CREATE TABLE role_permission (
  id TEXT PRIMARY KEY,
  role_id TEXT NOT NULL REFERENCES role(id),
  permission_id TEXT NOT NULL REFERENCES permission(id),
  created_at TIMESTAMP DEFAULT NOW()
);

-- 用户角色关联表
CREATE TABLE user_role (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES user(id),
  role_id TEXT NOT NULL REFERENCES role(id),
  expires_at TIMESTAMP,
  created_at TIMESTAMP DEFAULT NOW()
);

索引:
- idx_user_role_user_expires (user_id, expires_at)
- idx_role_permission_role_permission (role_id, permission_id)
```

### 4.3 索引优化策略

```TypeScript
// 复合索引设计原则:
// 1. 最左前缀原则 - 查询字段顺序与索引字段顺序一致
// 2. 选择性高的字段放前面
// 3. 范围查询字段放最后

示例:
// 查询: WHERE user_id = ? AND status = ? ORDER BY created_at
// 索引: (user_id, status, created_at)

// 优点:
// - 单列查询: WHERE user_id = ? (可用索引)
// - 双列查询: WHERE user_id = ? AND status = ? (可用索引)
// - 三列查询: WHERE user_id = ? AND status = ? ORDER BY created_at (完全命中)
```

---

## 5. API路由映射

### 5.1 认证API (Authentication)

```Plain Text
POST   /api/auth/sign-up              # 注册
POST   /api/auth/sign-in              # 登录
POST   /api/auth/sign-out             # 登出
POST   /api/auth/verify-email         # 验证邮箱
GET    /api/auth/session              # 获取会话
POST   /api/auth/refresh              # 刷新Token
POST   /api/auth/forgot-password      # 忘记密码
POST   /api/auth/reset-password       # 重置密码
GET    /api/auth/providers            # 获取OAuth提供商
POST   /api/auth/oauth/[provider]     # OAuth登录
```

### 5.2 用户API (User)

```Plain Text
GET    /api/user/get-user-info        # 获取用户信息
GET    /api/user/get-user-credits     # 获取用户积分
PUT    /api/user/update-profile       # 更新个人资料
POST   /api/user/change-password      # 修改密码
DELETE /api/user/delete-account       # 删除账号
```

### 5.3 支付API (Payment)

```Plain Text
POST   /api/payment/checkout          # 创建支付
GET    /api/payment/callback          # 支付回调
POST   /api/payment/notify/[provider] # Webhook通知
GET    /api/payment/invoice/:id       # 获取发票
POST   /api/payment/cancel            # 取消订阅
GET    /api/payment/billing           # 获取账单页面
```

### 5.4 AI API (AI Generation)

```Plain Text
POST   /api/ai/generate               # 发起AI生成
GET    /api/ai/query                  # 查询任务状态
POST   /api/ai/notify/[provider]      # AI回调通知
```

### 5.5 聊天API (Chat)

```Plain Text
POST   /api/chat                      # 发送消息 (流式)
POST   /api/chat/new                  # 创建会话
GET    /api/chat/list                 # 获取会话列表
GET    /api/chat/info                 # 获取会话详情
GET    /api/chat/messages             # 获取消息历史
DELETE /api/chat/:id                  # 删除会话
```

### 5.6 配置API (Config)

```Plain Text
GET    /api/config/get-configs        # 获取系统配置
```

### 5.7 存储API (Storage)

```Plain Text
POST   /api/storage/upload-image      # 上传图片
POST   /api/storage/upload-file       # 上传文件
DELETE /api/storage/delete/:id        # 删除文件
```

### 5.8 邮件API (Email)

```Plain Text
POST   /api/email/send-email          # 发送邮件
POST   /api/email/send-verification   # 发送验证邮件
```

### 5.9 文档API (Docs)

```Plain Text
GET    /api/docs/search               # 搜索文档
```

---

## 6. 函数地图

### 6.1 认证模块函数

#### （1）核心配置 (src/core/auth/config.ts)

```TypeScript
// 静态配置 (构建时)
export const authOptions: AuthOptions

// 动态配置 (运行时)
export async function getAuthOptions(): Promise<AuthOptions>

// 获取社交登录提供商
export async function getSocialProviders(configs: Configs): Promise<Providers>

// 获取数据库提供商
export function getDatabaseProvider(provider: string): 'sqlite' | 'pg' | 'mysql'
```

#### （2）认证客户端 (src/core/auth/client.ts)

```TypeScript
// 创建Better Auth客户端
export const authClient: AuthClient
```

### 6.2 支付模块函数

#### （1）支付服务 (src/shared/services/payment.ts)

```TypeScript
// 获取支付服务
export async function getPaymentService(): Promise<PaymentManager>

// 根据配置创建支付服务
export function getPaymentServiceWithConfigs(configs: Configs): PaymentManager

// 处理支付成功
export async function handlePaymentSuccess({
  order: Order,
  session: PaymentSession
}): Promise<void>

// 处理结账成功
export async function handleCheckoutSuccess({
  order: Order,
  session: PaymentSession
}): Promise<void>

// 处理订阅续费
export async function handleSubscriptionRenewal({
  subscription: Subscription,
  session: PaymentSession
}): Promise<void>

// 处理订阅更新
export async function handleSubscriptionUpdated({
  subscription: Subscription,
  session: PaymentSession
}): Promise<void>

// 处理订阅取消
export async function handleSubscriptionCanceled({
  subscription: Subscription,
  session: PaymentSession
}): Promise<void>
```

#### （2）支付提供商 (src/extensions/payment/)

```TypeScript
// Stripe提供商
export class StripeProvider implements PaymentProvider {
  async createPayment({ order }): Promise<CheckoutSession>
  async getPaymentSession({ sessionId }): Promise<PaymentSession>
  async getPaymentEvent({ req }): Promise<PaymentEvent>
  async getPaymentInvoice({ invoiceId }): Promise<PaymentInvoice>
  async getPaymentBilling({ customerId, returnUrl }): Promise<PaymentBilling>
  async cancelSubscription({ subscriptionId }): Promise<PaymentSession>
}

// PayPal提供商
export class PayPalProvider implements PaymentProvider { ... }

// Creem提供商
export class CreemProvider implements PaymentProvider { ... }
```

#### （3）支付管理器 (src/extensions/payment/index.ts)

```TypeScript
export class PaymentManager {
  addProvider(provider: PaymentProvider, isDefault?: boolean): void
  getProvider(name: string): PaymentProvider | undefined
  getProviderNames(): string[]
  getDefaultProvider(): PaymentProvider | undefined
  
  async createPayment({ order, provider? }): Promise<CheckoutSession>
  async getPaymentSession({ sessionId, provider? }): Promise<PaymentSession>
  async getPaymentEvent({ req, provider? }): Promise<PaymentEvent>
}
```

### 6.3 AI模块函数

#### （1）AI服务 (src/shared/services/ai.ts)

```TypeScript
// 获取AI服务
export async function getAIService(): Promise<AIManager>

// 根据配置创建AI服务
export function getAIManagerWithConfigs(configs: Configs): AIManager
```

#### （2）AI提供商 (src/extensions/ai/)

```TypeScript
// Kie提供商
export class KieProvider implements AIProvider {
  async generate({ params }): Promise<AITaskResult>
  async query({ taskId }): Promise<AITaskResult>
}

// Replicate提供商
export class ReplicateProvider implements AIProvider {
  async generate({ params }): Promise<AITaskResult>
  async query({ taskId }): Promise<AITaskResult>
}
```

#### （3）AI管理器 (src/extensions/ai/index.ts)

```TypeScript
export class AIManager {
  addProvider(provider: AIProvider, isDefault?: boolean): void
  getProvider(name: string): AIProvider | undefined
  getProviderNames(): string[]
  getMediaTypes(): string[]
  getDefaultProvider(): AIProvider | undefined
}
```

### 6.4 积分模块函数

#### 积分模型 (src/shared/models/credit.ts)

```TypeScript
// 计算积分过期时间
export function calculateCreditExpirationTime({
  creditsValidDays,
  currentPeriodEnd?
}): Date | null

// 创建过期条件
export function createExpirationCondition(): SQL

// 创建积分
export async function createCredit(newCredit: NewCredit): Promise<Credit>

// 获取积分列表
export async function getCredits({
  userId?, status?, transactionType?,
  getUser?, page?, limit?
}): Promise<Credit[]>

// 获取积分数量
export async function getCreditsCount({
  userId?, status?, transactionType?
}): Promise<number>

// 消耗积分 (FIFO算法)
export async function consumeCredits({
  userId, credits, scene?, description?, metadata?
}): Promise<NewCredit>

// 获取剩余积分
export async function getRemainingCredits(userId: string): Promise<number>
```

### 6.5 权限模块函数

#### （1）RBAC服务 (src/shared/services/rbac.ts)

```TypeScript
// 角色管理
export async function getRoles(): Promise<Role[]>
export async function getRoleById(roleId: string): Promise<Role>
export async function getRoleByName(name: string): Promise<Role>
export async function createRole(newRole: NewRole): Promise<Role>
export async function updateRole(roleId: string, updates: UpdateRole): Promise<Role>
export async function deleteRole(roleId: string): Promise<void>

// 权限管理
export async function getPermissions(): Promise<Permission[]>
export async function getPermissionByCode(code: string): Promise<Permission>
export async function createPermission(newPermission: NewPermission): Promise<Permission>
export async function getRolePermissions(roleId: string): Promise<Permission[]>

// 角色权限关联
export async function assignPermissionToRole(roleId: string, permissionId: string): Promise<RolePermission>
export async function removePermissionFromRole(roleId: string, permissionId: string): Promise<void>
export async function assignPermissionsToRole(roleId: string, permissionIds: string[]): Promise<void>

// 用户角色
export async function getUserRoles(userId: string): Promise<Role[]>
export async function assignRoleToUser(userId: string, roleId: string, expiresAt?: Date): Promise<UserRole>
export async function removeRoleFromUser(userId: string, roleId: string): Promise<void>
export async function assignRolesToUser(userId: string, roleIds: string[]): Promise<void>

// 权限检查
export async function hasPermission(userId: string, permissionCode: string): Promise<boolean>
export async function hasAnyPermission(userId: string, permissionCodes: string[]): Promise<boolean>
export async function hasAllPermissions(userId: string, permissionCodes: string[]): Promise<boolean>
export async function hasRole(userId: string, roleName: string): Promise<boolean>
export async function hasAnyRole(userId: string, roleNames: string[]): Promise<boolean>
```

#### （2）权限守卫 (src/core/rbac/permission.ts)

```TypeScript
// 权限检查
export async function canAccessAdmin(userId: string): Promise<boolean>

// 权限要求 (抛出异常或重定向)
export async function requirePermission({ code, redirectUrl?, locale? }): Promise<void>
export async function requireAnyPermission({ codes, redirectUrl?, locale? }): Promise<void>
export async function requireAllPermissions({ codes, redirectUrl?, locale? }): Promise<void>
export async function requireRole({ roleName, redirectUrl?, locale? }): Promise<void>
export async function requireAnyRole({ roleNames, redirectUrl?, locale? }): Promise<void>
export async function requireAdminAccess({ redirectUrl?, locale? }): Promise<void>

// 工具函数
export async function getCurrentUserWithPermission({ code, locale? }): Promise<User | null>
export async function checkPageAccess({ codes, locale? }): Promise<boolean>

// 高阶函数
export function withPermission<T>(handler: T, { code, locale? }): T
export function withRole<T>(handler: T, { roleName, locale? }): T
```

### 6.6 订单模块函数

#### 订单模型 (src/shared/models/order.ts)

```TypeScript
// 创建订单
export async function createOrder(newOrder: NewOrder): Promise<Order>

// 查询订单
export async function getOrders({
  userId?, status?, paymentType?,
  page?, limit?, getUser?
}): Promise<Order[]>

export async function getOrdersCount({ userId?, status?, paymentType? }): Promise<number>
export async function findOrderByOrderNo(orderNo: string): Promise<Order>
export async function findOrderByPaymentSessionId(sessionId: string): Promise<Order>

// 更新订单
export async function updateOrderByOrderNo(orderNo: string, updateOrder: UpdateOrder): Promise<Order>

// 事务更新 (订单+订阅+积分)
export async function updateOrderInTransaction({
  orderNo, updateOrder, newSubscription?, newCredit?
}): Promise<void>

export async function updateSubscriptionInTransaction({
  subscriptionNo, updateSubscription, newOrder?, newCredit?
}): Promise<void>
```

### 6.7 订阅模块函数

#### 订阅模型 (src/shared/models/subscription.ts)

```TypeScript
// 创建订阅
export async function createSubscription(newSubscription: NewSubscription): Promise<Subscription>

// 查询订阅
export async function getSubscriptions({
  userId?, status?, interval?,
  page?, limit?, getUser?
}): Promise<Subscription[]>

export async function getSubscriptionsCount({ userId?, status?, interval? }): Promise<number>
export async function findSubscriptionBySubscriptionNo(subscriptionNo: string): Promise<Subscription>
export async function findSubscriptionBySubscriptionId(subscriptionId: string, provider: string): Promise<Subscription>

// 更新订阅
export async function updateSubscriptionBySubscriptionNo(subscriptionNo: string, updateSubscription: UpdateSubscription): Promise<Subscription>
```

### 6.8 AI任务函数

#### AI任务模型 (src/shared/models/ai\_task.ts)

```TypeScript
// 创建AI任务
export async function createAITask(newAITask: NewAITask): Promise<AITask>

// 查询AI任务
export async function getAITasks({
  userId?, mediaType?, provider?, status?,
  page?, limit?, getUser?
}): Promise<AITask[]>

export async function getAITasksCount({ userId?, mediaType?, provider?, status? }): Promise<number>
export async function findAITaskById(id: string): Promise<AITask>

// 更新AI任务
export async function updateAITask(id: string, updateAITask: UpdateAITask): Promise<AITask>
```

### 6.9 用户模块函数

#### 用户模型 (src/shared/models/user.ts)

```TypeScript
// 获取当前登录用户
export async function getSignUser(): Promise<User | null>

// 获取用户信息
export async function getUserInfo(): Promise<User | null>
export async function getUserById(userId: string): Promise<User | null>
export async function getUserByEmail(email: string): Promise<User | null>

// 获取多个用户
export async function getUserByUserIds(userIds: string[]): Promise<User[]>
export async function appendUserToResult<T extends { userId: string }>(results: T[]): Promise<(T & { user?: User })[]>

// 查询用户列表
export async function getUsers({
  search?, page?, limit?
}): Promise<User[]>

export async function getUsersCount({ search? }): Promise<number>

// 更新用户
export async function updateUser(userId: string, updateUser: UpdateUser): Promise<User>
```

### 6.10 配置模块函数

#### 配置模型 (src/shared/models/config.ts)

```TypeScript
// 获取所有配置
export async function getAllConfigs(): Promise<Configs>

// 获取单个配置
export async function getConfig(name: string): Promise<string | null>

// 设置配置
export async function setConfig(name: string, value: string): Promise<void>

// 批量设置配置
export async function setConfigs(configs: Record<string, string>): Promise<void>
```

### 6.11 工具函数

#### 哈希工具 (src/shared/lib/hash.ts)

```TypeScript
// 生成UUID
export function getUuid(): string

// 生成雪花ID
export function getSnowId(): string

// 生成哈希
export function getHash(str: string): string
```

#### 响应工具 (src/shared/lib/resp.ts)

```TypeScript
// 成功响应
export function respData<T>(data: T, message?: string): Response

// 错误响应
export function respErr(message: string, code?: number): Response
```

#### 时间工具 (src/shared/lib/time.ts)

```TypeScript
// 格式化时间
export function formatTime(date: Date, format?: string): string

// 计算时间差
export function timeDiff(start: Date, end: Date): number

// 时间范围
export function getTimeRange(type: 'day' | 'week' | 'month' | 'year'): { start: Date, end: Date }
```

#### 缓存工具 (src/shared/lib/cache.ts)

```TypeScript
// 内存缓存
export class MemoryCache {
  get<T>(key: string): T | null
  set<T>(key: string, value: T, ttl?: number): void
  delete(key: string): void
  clear(): void
}
```

---

## 7. 业务流程分析

### 7.1 用户注册与登录流程

```Plain Text
┌─────────────┐
│  用户访问   │
└──────┬──────┘
       │
       ▼
┌─────────────────────┐
│  选择注册/登录方式  │
├────────┬────────────┤
│        │            │
▼        ▼            ▼
邮箱密码  Google      GitHub
       │
       ▼
┌────────────────┐
│  填写用户信息  │
└───────┬────────┘
        │
        ▼
┌───────────────────┐
│  提交注册请求     │
│  POST /api/auth   │
└─────────┬─────────┘
          │
          ▼
┌──────────────────────┐
│  Better Auth处理     │
│  1. 验证数据         │
│  2. 创建用户记录     │
│  3. 发送验证邮件     │
│  4. 创建会话         │
└──────────┬───────────┘
           │
           ▼
┌───────────────────┐
│  返回用户信息     │
│  设置Cookie       │
└─────────┬─────────┘
          │
          ▼
┌────────────────┐
│  跳转到首页    │
└────────────────┘
```

### 7.2 支付流程 (一次性支付)

```Plain Text
┌──────────────┐
│ 用户选择套餐 │
└──────┬───────┘
       │
       ▼
┌─────────────────────────────┐
│  POST /api/payment/checkout │
│  1. 验证用户登录            │
│  2. 验证套餐信息            │
│  3. 计算价格 (服务端)       │
│  4. 创建订单记录            │
│     status: PENDING         │
└────────────┬────────────────┘
             │
             ▼
┌───────────────────────────┐
│  调用支付提供商           │
│  创建支付会话             │
│  provider.createPayment() │
└────────────┬──────────────┘
             │
             ▼
┌───────────────────────┐
│  更新订单             │
│  status: CREATED      │
│  保存checkoutUrl      │
└──────────┬────────────┘
           │
           ▼
┌────────────────────────┐
│  返回checkoutUrl       │
│  前端跳转到支付页面    │
└──────────┬─────────────┘
           │
           ▼
┌─────────────────────┐
│  用户完成支付       │
│  (在支付提供商页面) │
└──────────┬──────────┘
           │
           ▼
┌────────────────────────────┐
│  支付成功后回调            │
│  GET /api/payment/callback │
│  ?order_no=xxx             │
└─────────────┬──────────────┘
              │
              ▼
┌───────────────────────────────┐
│  查询支付状态                 │
│  provider.getPaymentSession() │
└────────────┬──────────────────┘
             │
             ▼
      支付成功?
         │  │
    是   │  │  否
         ▼  ▼
┌──────────────────────┐  ┌────────────────┐
│  更新订单            │  │  更新订单      │
│  status: PAID        │  │  status: FAILED│
│  paidAt: now         │  │                │
└──────────┬───────────┘  └────────────────┘
           │
           ▼
┌─────────────────────────┐
│  发放积分               │
│  1. 计算过期时间        │
│  2. 创建积分记录        │
│     transaction: GRANT  │
│     credits: +100       │
└──────────┬──────────────┘
           │
           ▼
┌────────────────────────┐
│  Webhook异步通知       │
│  POST /api/payment/    │
│       notify/[provider]│
└──────────┬─────────────┘
           │
           ▼
┌─────────────────────┐
│  验证签名           │
│  处理支付事件       │
│  (幂等性保证)       │
└──────────┬──────────┘
           │
           ▼
┌────────────────────┐
│  跳转到成功页面    │
│  显示积分余额      │
└────────────────────┘
```

### 7.3 订阅支付流程

```Plain Text
订阅支付流程:
┌─────────────────┐
│ 用户选择订阅套餐│
└────────┬────────┘
         │
         ▼
┌────────────────────────┐
│  创建订阅支付          │
│  paymentType: 订阅     │
│  interval: 月/年       │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│  首次支付完成          │
│  1. 创建subscription   │
│  2. 发放首次积分       │
│  3. 记录周期时间       │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│  自动续费 (定期)       │
│  1. 支付提供商扣款     │
│  2. 触发Webhook        │
│  3. 处理续费事件       │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│  续费处理              │
│  1. 创建续费订单       │
│  2. 更新订阅周期       │
│  3. 发放周期积分       │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│  取消订阅 (可选)       │
│  1. 标记为待取消       │
│  2. 周期结束后停止     │
└────────────────────────┘
```

### 7.4 AI生成流程

```Plain Text
┌──────────────────┐
│  用户输入Prompt  │
└────────┬─────────┘
         │
         ▼
┌─────────────────────────┐
│  POST /api/ai/generate  │
│  1. 验证用户登录        │
│  2. 验证参数            │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│  检查积分余额           │
│  getRemainingCredits()  │
└────────┬────────────────┘
         │
         ▼
    积分足够?
       │  │
    是 │  │ 否 → 返回错误
       ▼
┌──────────────────────────┐
│  创建AI任务              │
│  status: PENDING         │
│  costCredits: 计算       │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│  调用AI提供商            │
│  provider.generate()     │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│  保存任务ID              │
│  返回任务信息            │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│  前端轮询或SSE           │
│  GET /api/ai/query       │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│  AI提供商处理            │
│  (异步生成)              │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│  任务完成回调            │
│  POST /api/ai/notify/    │
│       [provider]         │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│  更新任务状态            │
│  status: SUCCESS         │
│  保存结果URL             │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│  扣除积分 (FIFO)         │
│  consumeCredits()        │
│  1. 查找可用积分         │
│  2. 按过期时间排序       │
│  3. 批量扣除             │
│  4. 记录消耗详情         │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│  返回生成结果            │
│  显示给用户              │
└──────────────────────────┘
```

### 7.5 积分消耗流程 (FIFO算法)

```Plain Text
消耗10个积分示例:

用户积分记录:
┌────────────────────────────────────┐
│ Transaction 1: +20积分 (还剩15)    │
│ 过期时间: 2025-12-01               │
├────────────────────────────────────┤
│ Transaction 2: +30积分 (还剩30)    │
│ 过期时间: 2025-12-15               │
├────────────────────────────────────┤
│ Transaction 3: +50积分 (还剩50)    │
│ 过期时间: NULL (永不过期)          │
└────────────────────────────────────┘

消耗流程:
┌──────────────────────────────┐
│ 1. 开启数据库事务            │
└────────┬─────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│ 2. 检查总余额                   │
│    SUM(remaining_credits) = 95  │
│    >= 10 (需要消耗的数量)       │
└────────┬────────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│ 3. 按过期时间排序查询 (FIFO)    │
│    ORDER BY expires_at ASC       │
│    (NULL值排最后)                │
│    FOR UPDATE (行锁)             │
└────────┬─────────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│ 4. 第一批消耗 (Transaction 1)   │
│    剩余15积分, 需要10积分        │
│    消耗10积分                    │
│    更新: remaining = 15 - 10 = 5 │
│    需消耗: 10 - 10 = 0 (完成)    │
└────────┬─────────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│ 5. 创建消耗记录                  │
│    transaction_type: CONSUME     │
│    credits: -10                  │
│    consumed_detail: JSON详情     │
└────────┬─────────────────────────┘
         │
         ▼
┌──────────────────────────────┐
│ 6. 提交事务                  │
└──────────────────────────────┘

结果:
┌────────────────────────────────────┐
│ Transaction 1: +20积分 (还剩5)     │
│ Transaction 2: +30积分 (还剩30)    │
│ Transaction 3: +50积分 (还剩50)    │
│ Transaction 4: -10积分 (消耗记录)  │
└────────────────────────────────────┘
```

### 7.6 权限检查流程

```Plain Text
┌─────────────────────┐
│  用户访问受保护页面 │
└──────────┬──────────┘
           │
           ▼
┌──────────────────────┐
│  获取当前用户        │
│  getSignUser()       │
└──────────┬───────────┘
           │
           ▼
      用户已登录?
           │  │
       是  │  │  否 → 跳转登录页
           ▼
┌────────────────────────┐
│  获取用户角色          │
│  getUserRoles(userId)  │
│  过滤: 未过期的角色    │
└──────────┬─────────────┘
           │
           ▼
┌─────────────────────────────┐
│  获取角色权限               │
│  getUserPermissions(userId) │
│  通过role_permission关联    │
└──────────┬──────────────────┘
           │
           ▼
┌─────────────────────────────┐
│  检查权限                   │
│  hasPermission(userId, code)│
│  1. 精确匹配                │
│  2. 通配符匹配 (admin.*)    │
│  3. 超级权限 (*)            │
└──────────┬──────────────────┘
           │
           ▼
        有权限?
           │  │
       是  │  │  否
           ▼  ▼
    允许访问   拒绝访问
               ↓
       跳转到无权限页面
```

---

## 8. 扩展系统
### 8.1 扩展架构

项目采用**插件化扩展架构**，所有第三方服务集成都在 `src/extensions/` 目录下:

```Plain Text
src/extensions/
├── ai/           # AI服务提供商
├── payment/      # 支付服务提供商
├── storage/      # 存储服务
├── email/        # 邮件服务
├── analytics/    # 数据分析
├── ads/          # 广告系统
├── affiliate/    # 联盟营销
└── customer-service/  # 客服工具
```

### 8.2 AI扩展
#### 支持的提供商:

- **Replicate**: 多种AI模型托管

- **Kie**: 自定义AI提供商

- 易于扩展新提供商

#### 添加新AI提供商:

```TypeScript
// src/extensions/ai/custom-provider.ts

export class CustomProvider implements AIProvider {
  readonly name = 'custom';
  configs: AIConfigs;
  
  constructor(configs: AIConfigs) {
    this.configs = configs;
  }
  
  async generate({ params }: { params: AIGenerateParams }): Promise<AITaskResult> {
    // 实现生成逻辑
    return {
      taskStatus: AITaskStatus.PENDING,
      taskId: 'xxx',
      taskInfo: {},
      taskResult: {}
    };
  }
  
  async query({ taskId }: { taskId: string }): Promise<AITaskResult> {
    // 实现查询逻辑
  }
}

// 注册提供商
aiManager.addProvider(new CustomProvider({ apiKey: 'xxx' }));
```

### 8.3 支付扩展
#### 支持的提供商:

- **Stripe**: 国际主流支付

- **PayPal**: 备选支付方式

- **Creem**: 专业支付解决方案

#### 添加新支付提供商:

```TypeScript
// src/extensions/payment/custom-provider.ts

export class CustomPaymentProvider implements PaymentProvider {
  readonly name = 'custom';
  configs: PaymentConfigs;
  
  async createPayment({ order }: { order: PaymentOrder }): Promise<CheckoutSession> {
    // 创建支付会话
  }
  
  async getPaymentSession({ sessionId }: { sessionId: string }): Promise<PaymentSession> {
    // 获取支付状态
  }
  
  async getPaymentEvent({ req }: { req: Request }): Promise<PaymentEvent> {
    // 处理Webhook
  }
}
```

### 8.4 存储扩展
#### 支持的提供商:

- **Cloudflare R2**: S3兼容存储

- **Amazon S3**: AWS对象存储

```TypeScript
// src/extensions/storage/r2.ts
export class R2Storage {
  async upload(file: File): Promise<string>
  async delete(key: string): Promise<void>
}

// src/extensions/storage/s3.ts
export class S3Storage {
  async upload(file: File): Promise<string>
  async delete(key: string): Promise<void>
}
```

### 8.5 邮件扩展
#### 支持的提供商:

- **Resend**: 现代化邮件服务

```TypeScript
// src/extensions/email/resend.ts
export async function sendEmail({
  to: string,
  subject: string,
  html: string
}): Promise<void>
```

### 8.6 分析工具扩展
#### 支持的分析工具:
- **Google Analytics**: 网站分析
- **Vercel Analytics**: 性能分析
- **Plausible**: 隐私友好分析
- **Clarity**: 用户行为分析
- **OpenPanel**: 开源分析

```TypeScript
// src/extensions/analytics/
- google-analytics.tsx  // GA4集成
- vercel-analytics.tsx  // Vercel分析
- plausible.tsx         // Plausible分析
- clarity.tsx           // Clarity热力图
- open-panel.tsx        // OpenPanel分析
```

### 8.7 广告扩展
#### 支持的广告系统:
- **Google AdSense**: 展示广告

```TypeScript
// src/extensions/ads/adsense.tsx
export function AdSense({ slot }: { slot: string }) {
  // 渲染AdSense广告
}
```

### 8.8 联盟营销扩展
#### 支持的联盟系统:
- **Affonso**: 联盟营销平台
- **PromoteKit**: 推广工具

```TypeScript
// src/extensions/affiliate/
- affonso.tsx      // Affonso集成
- promotekit.tsx   // PromoteKit集成
```

### 8.9 客服扩展
#### 支持的客服工具:
- **Crisp**: 在线客服
- **Tawk.to**: 免费聊天工具

```TypeScript
// src/extensions/customer-service/
- crisp.tsx  // Crisp客服
- tawk.tsx   // Tawk.to客服
```
---

## 9. 安全与权限
### 9.1 安全机制
#### 9.1.1 认证安全
```TypeScript
✅ Better Auth 现代化认证库
✅ Session-based 会话管理
✅ CSRF保护
✅ XSS防护
✅ SQL注入防护 (ORM)
✅ 邮箱验证
✅ 密码哈希 (bcrypt)
```

#### 9.1.2 支付安全
```TypeScript
✅ Webhook签名验证
✅ 订单幂等性保证
✅ 服务端价格验证 (不信任客户端)
✅ 交易原子性 (数据库事务)
✅ PCI DSS合规 (通过Stripe)
```

#### 9.1.3 API安全
```TypeScript
✅ 用户认证中间件
✅ 权限检查 (RBAC)
✅ 请求速率限制
✅ 输入验证 (Zod)
✅ 错误信息脱敏
```

### 9.2 权限层级
```Plain Text
权限层级:
1. 超级管理员 (super_admin)
   - 权限: * (所有权限)
   - 完全控制系统

2. 管理员 (admin)
   - 权限: admin.* (所有管理权限)
   - 管理用户、内容、订单

3. 编辑 (editor)
   - 权限: admin.posts.*, admin.categories.*
   - 管理内容和分类

4. 查看者 (viewer)
   - 权限: admin.*.read
   - 只读访问
```

### 9.3 数据验证
#### 使用Zod进行Schema验证:
```TypeScript
import { z } from 'zod';

// 支付结账验证
const checkoutSchema = z.object({
  product_id: z.string().min(1),
  currency: z.string().optional(),
  payment_provider: z.string().optional(),
  metadata: z.record(z.any()).optional()
});

// AI生成验证
const generateSchema = z.object({
  provider: z.string().min(1),
  mediaType: z.enum(['music', 'image', 'video', 'text', 'speech']),
  model: z.string().min(1),
  prompt: z.string().min(1),
  options: z.any().optional()
});
```

---

## 10. 性能优化
### 10.1 前端优化
#### 10.1.1 Next.js优化

```TypeScript
✅ App Router (Server Components)
✅ React Compiler 自动优化
✅ 图片优化 (next/image)
✅ 字体优化 (next/font)
✅ 代码分割 (动态导入)
✅ Turbopack 快速编译
```

#### 10.1.2 缓存策略
```TypeScript
// React缓存
import { cache } from 'react';

export const getUserPermissions = cache(async (userId: string) => {
  // 自动缓存结果
});

// 配置缓存
export const dynamic = 'force-static'; // 静态生成
export const revalidate = 3600; // 1小时重新验证
```

### 10.2 数据库优化
#### 10.2.1 索引策略
```SQL
-- 复合索引优化查询
CREATE INDEX idx_credit_consume_fifo 
ON credit (user_id, status, transaction_type, remaining_credits, expires_at);

-- 支持查询:
-- WHERE user_id = ? (最左前缀)
-- WHERE user_id = ? AND status = ?
-- WHERE user_id = ? AND status = ? AND transaction_type = ?
-- WHERE user_id = ? AND ... ORDER BY expires_at
```

#### 10.2.2 查询优化
```TypeScript
// 批量查询
const users = await getUserByUserIds(['id1', 'id2', 'id3']);

// 使用事务
await db().transaction(async (tx) => {
  // 原子性操作
});

// 分页查询
const orders = await getOrders({ page: 1, limit: 20 });
```

### 10.3 API优化
#### 10.3.1 流式响应
```TypeScript
// AI聊天流式输出
export async function POST(req: Request) {
  const stream = await openai.chat.completions.create({
    model: 'gpt-4',
    messages,
    stream: true
  });
  
  return new Response(stream);
}
```

#### 10.3.2 并发控制
```TypeScript
// 积分消耗批处理
const batchSize = 1000; // 每批1000条
const maxBatchNo = 10;  // 最多10批
```

---

## 11. 部署架构
### 11.1 Vercel部署
```YAML
推荐配置:
- 运行时: Node.js 20.x
- 构建命令: pnpm build
- 输出目录: .next
- 环境变量: 
  - DATABASE_URL
  - AUTH_SECRET
  - STRIPE_SECRET_KEY
  - ...

优势:
✅ 零配置
✅ 自动HTTPS
✅ 全球CDN
✅ Edge Functions
✅ 实时日志
```

### 11.2 Cloudflare部署
```Bash
# 构建和部署
pnpm cf:build
pnpm cf:deploy

# 预览
pnpm cf:preview

配置文件: wrangler.toml
```

### 11.3 Docker部署
```Dockerfile
# Dockerfile
FROM node:20-alpine
WORKDIR /app
COPY package*.json ./
RUN pnpm install --frozen-lockfile
COPY . .
RUN pnpm build
EXPOSE 3000
CMD ["pnpm", "start"]
```

```Bash
# 构建和运行
docker build -t shipany-template-two .
docker run -p 3000:3000 \
  -e DATABASE_URL="postgresql://..." \
  -e AUTH_SECRET="xxx" \
  shipany-template-two
```

### 11.4 环境变量配置
```Bash
# .env.production

# 应用配置
NEXT_PUBLIC_APP_URL=https://yourdomain.com
NEXT_PUBLIC_APP_NAME=Your App
NEXT_PUBLIC_THEME=default
NEXT_PUBLIC_DEFAULT_LOCALE=en

# 数据库
DATABASE_URL=postgresql://user:pass@host:5432/db
DATABASE_PROVIDER=postgresql

# 认证
AUTH_URL=https://yourdomain.com
AUTH_SECRET=your-secret-key

# Stripe
STRIPE_SECRET_KEY=sk_live_xxx
STRIPE_PUBLISHABLE_KEY=pk_live_xxx
STRIPE_SIGNING_SECRET=whsec_xxx

# PayPal
PAYPAL_CLIENT_ID=xxx
PAYPAL_CLIENT_SECRET=xxx
PAYPAL_ENVIRONMENT=production

# AI提供商
REPLICATE_API_TOKEN=xxx
KIE_API_KEY=xxx

# 邮件
RESEND_API_KEY=xxx

# 存储
R2_ACCOUNT_ID=xxx
R2_ACCESS_KEY_ID=xxx
R2_SECRET_ACCESS_KEY=xxx
R2_BUCKET_NAME=xxx

# 分析
NEXT_PUBLIC_GA_MEASUREMENT_ID=G-XXXXXXXXXX
```

---

## 12. 最佳实践
### 12.1 代码组织
#### 12.1.1 模块化设计

```Plain Text
✅ 按功能模块组织代码
✅ 共享代码放在shared/
✅ 扩展代码放在extensions/
✅ 核心功能放在core/
✅ 业务逻辑放在services/
✅ 数据模型放在models/
```

#### 12.1.2 类型安全
```TypeScript
✅ 使用TypeScript严格模式
✅ 定义清晰的接口和类型
✅ 使用Zod进行运行时验证
✅ 避免使用any类型
```

### 12.2 数据库最佳实践
#### 12.2.1 事务使用

```TypeScript
// ✅ 好的实践
await db().transaction(async (tx) => {
  await tx.update(order).set({ status: 'paid' });
  await tx.insert(credit).values({ ... });
});

// ❌ 不好的实践
await updateOrder();
await createCredit(); // 如果失败,订单已更新
```

#### 12.2.2 索引设计

```TypeScript
// ✅ 好的索引
// 支持多种查询模式
index('idx_order_user_status').on(table.userId, table.status)

// ❌ 不好的索引
// 索引字段顺序错误
index('idx_order_status_user').on(table.status, table.userId)
```

### 12.3 安全最佳实践
#### 12.3.1 永远不信任客户端
```TypeScript
// ✅ 好的实践 - 服务端验证价格
const pricingItem = pricing.items.find(item => item.product_id === product_id);
const checkoutAmount = pricingItem.amount;

// ❌ 不好的实践 - 信任客户端传来的价格
const { amount } = await req.json(); // 危险!
```

#### 12.3.2 使用权限检查
```TypeScript
// ✅ 好的实践
export default async function AdminPage() {
  await requireAdminAccess({ redirectUrl: '/no-permission' });
  return <AdminContent />;
}

// ❌ 不好的实践
export default function AdminPage() {
  return <AdminContent />; // 任何人都能访问
}
```

### 12.4 性能最佳实践
#### 12.4.1 使用Server Components
```TypeScript
// ✅ 好的实践 - Server Component
async function UserList() {
  const users = await getUsers();
  return <div>{users.map(...)}</div>;
}

// ❌ 不好的实践 - Client Component 不必要的客户端请求
'use client';
function UserList() {
  const [users, setUsers] = useState([]);
  useEffect(() => {
    fetch('/api/users').then(...);
  }, []);
}
```

#### 12.4.2 批量操作
```TypeScript
// ✅ 好的实践 - 批量插入
await db().insert(credit).values([
  { credits: 100 },
  { credits: 200 },
  { credits: 300 }
]);

// ❌ 不好的实践 - 多次插入
for (const item of items) {
  await db().insert(credit).values(item);
}
```

### 12.5 错误处理
```TypeScript
// ✅ 好的实践
try {
  await createPayment(order);
} catch (error) {
  console.error('Payment failed:', error);
  // 更新订单状态
  await updateOrder(orderNo, { status: 'failed' });
  return respErr('Payment failed: ' + error.message);
}

// ❌ 不好的实践
await createPayment(order); // 没有错误处理
```

---

## 附录: 快速开始指南
### A.1 初始化项目
```Bash
# 1. 克隆项目
git clone https://github.com/shipanyai/shipany-template-two.git
cd shipany-template-two

# 2. 安装依赖
pnpm install

# 3. 配置环境变量
cp .env.example .env.development

# 4. 初始化数据库
pnpm db:push

# 5. 初始化权限系统
pnpm rbac:init

# 6. 启动开发服务器
pnpm dev
```

### A.2 配置清单
```Bash
必需配置:
☑ DATABASE_URL - 数据库连接
☑ AUTH_SECRET - 认证密钥
☑ NEXT_PUBLIC_APP_URL - 应用URL

可选配置:
☐ STRIPE_SECRET_KEY - Stripe支付
☐ PAYPAL_CLIENT_ID - PayPal支付
☐ REPLICATE_API_TOKEN - AI功能
☐ RESEND_API_KEY - 邮件功能
☐ R2_ACCOUNT_ID - 文件存储
```

### A.3 常用命令
```Bash
# 开发
pnpm dev              # 启动开发服务器
pnpm build            # 构建生产版本
pnpm start            # 启动生产服务器

# 数据库
pnpm db:generate      # 生成迁移文件
pnpm db:push          # 推送schema到数据库
pnpm db:studio        # 打开Drizzle Studio

# 权限
pnpm rbac:init        # 初始化RBAC
pnpm rbac:assign      # 分配角色

# 代码质量
pnpm lint             # 代码检查
pnpm format           # 格式化代码

# 部署
pnpm cf:deploy        # 部署到Cloudflare
```

---

## 总结
**ShipAny Template Two** 是一个功能完整、架构清晰、生产就绪的 AI SaaS 应用模板。通过本分析报告，我们深入了解了:
1. **完整的技术栈** - Next.js 16 \+ React 19 \+ TypeScript \+ Drizzle ORM
2. **核心业务模块** - 认证、支付、AI、积分、权限系统
3. **扩展化架构** - 支付、AI、存储等扩展易于替换
4. **企业级功能** - RBAC权限、订阅管理、积分系统
5. **生产就绪** - 安全、性能、部署全方位考虑

这个模板非常适合快速构建 AI SaaS 产品，大幅缩短开发时间，让开发者专注于业务创新和产品差异化。
