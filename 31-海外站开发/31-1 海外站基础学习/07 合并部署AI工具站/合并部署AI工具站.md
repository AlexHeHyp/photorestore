# 06-合并部署AI工具站
# 一、v0原型本地下载部署运行
### v0绑定github账号和仓库
![image.png](图片和附件/image%2035.png)
![image.png](图片和附件/image%2048.png)

添加账号  新建仓库  

### 使用GitHub Desktop下载v0项目
![image.png](图片和附件/image%2015.png)
![\{5732C796-C326-4447-BEBC-698644BFCB36\}.png](图片和附件/{5732C796-C326-4447-BEBC-698644BFCB36}.png)
![image.png](图片和附件/image%2018.png)

### cusor导入v0项目
用cursor打开文件夹即可。

### 复制环境变量到.env.local
在v0上打开当前应用所对应的supabase，找到如下对应的信息，复制到.env.local（根目录下，如果文件没有则先创建）中：  

1）Supabase-->Storage-->Copy Snippet  

![image.png](图片和附件/image%2023.png)  

2）Supabase-->Storage-->Environment Variables  

![image.png](图片和附件/image%202.png)  
[配图已删除：原图含敏感信息]  

### 运行项目

1）打开终端（可以直接在cursor中打开，也可以在其它地方打开），保证进入当前项目文件夹下。  

2）在终端中分别运行以下指令，来将项目在本地运行起来：  
![\{9EB17B00-EBD3-4733-AD44-B057032AC49B\}.png](图片和附件/{9EB17B00-EBD3-4733-AD44-B057032AC49B}.png)  
![image.png](图片和附件/image%208.png)  
![image.png](图片和附件/image%205.png)  

```Plain Text
pnpm --version
pnpm install
pnpm dev
```

### 调试项目
根据运行后的输出信息，在浏览器输入对应的本地地址和端口。如：
- 本地访问地址: http://localhost:3001
- 网络访问地址: http://198.18.0.1:3001
如果运行不起来，或者效果不好，用cursor的AI多轮对话调整。

# 二、shipany本地部署运行(个人实践版)
参考源项目的快速入门文档：https://shipany.ai/zh/docs/quick-start  
先依照文档，不做修改，在本地将项目运行起来，结果如下：  
![image.png](图片和附件/image%2034.png)  

以下部分，是自己依照 ·https://shipany.ai/zh/docs/quick-start 实践的结果。  

## （1）[配置环境变量](https://shipany.ai/zh/docs/quick-start#%E9%85%8D%E7%BD%AE%E7%8E%AF%E5%A2%83%E5%8F%98%E9%87%8F)

### 创建配置文件
通过下面的命令，复制一份配置文件，用于配置本地开发用到的环境变量。  
```Plain Text
cp .env.example .env.development
```

### 修改环境变量值  
根据你的项目信息，自行修改配置文件中的内容。  

```Python
# app
NEXT_PUBLIC_APP_URL = "http://localhost:3000"
NEXT_PUBLIC_APP_NAME = "ShipAny Two"

# theme
NEXT_PUBLIC_THEME = "default"

# appearance
NEXT_PUBLIC_APPEARANCE = "system"

# database
DATABASE_URL = ""
DATABASE_PROVIDER = "postgresql"
DB_SINGLETON_ENABLED = "true"
DB_MAX_CONNECTIONS = "1"

# auth secret
# openssl rand -base64 32
AUTH_SECRET = ""
```

必填项：
- `NEXT_PUBLIC_APP_URL`：项目主页地址。复制项目预览地址填入。
- `NEXT_PUBLIC_APP_NAME`：应用名称。改成你的项目名称。

选填项：  
- `NEXT_PUBLIC_THEME`：项目主题。默认是 `default`，对应的主题文件夹是： `src/themes/default`。如果你有自定义主题的需求，可以修改此选项。
- `NEXT_PUBLIC_APPEARANCE`：项目外观。默认是 `system`，会根据用户电脑设置的系统主题自动切换。你可以改成 `light` 或 `dark`，来控制项目默认显示的外观。
- `DATABASE_URL`：数据库连接地址。如果你需要用户登录、管理后台等功能（注：博客、留资等都需要这些都需要），需要配置此项。
- `DATABASE_PROVIDER`：数据库提供商。目前**仅支持 ****`postgresql`**。支持 `Supabase`, `Neon` 等云数据库和自建的 PostgreSQL 数据库（自建的话，技术难度较大）。
- `DB_SINGLETON_ENABLED`：数据库单例模式。默认是 `true`，会复用数据库连接。如果部署在 Cloudflare Workers 等 Serverless 平台，需要改为 `false`。
- `DB_MAX_CONNECTIONS`：数据库连接池最大连接数。默认是 `1`，你可适当调大此值（注：建议用5），提升数据库并发能力。
![image.png](图片和附件/image%2020.png)
![image.png](图片和附件/image%2025.png)

- `AUTH_SECRET`：鉴权密钥。如果**要开启用户登录**功能，需要配置此项。
    可以通过以下命令生成随机密钥：
    ```Plain Text
    openssl rand -base64 32
    ```

## （2）[配置数据库](https://shipany.ai/zh/docs/quick-start#%E9%85%8D%E7%BD%AE%E6%95%B0%E6%8D%AE%E5%BA%93)

如果你的项目需要**用户登录、管理后台**等功能，必须按照以下步骤配置数据库。

postgresql://postgres.fkvnuqdauagkxpomedql:h**l**h**8****1@aws-1-us-east-1.pooler.supabase.com:5432/postgres

Supabase-lead-find数据库的密码：h**l**h**8****1

```Plain Text
使用在线 PostgreSQL 服务是最快的方案。让我详细指导您：
📝 快速设置步骤（推荐 Supabase）
1️⃣ 创建 Supabase 项目
    访问 https://supabase.com/->注册/登录账号->点击 "New Project" 创建新项目
    填写项目信息：
        Name: shipany-app（或任意名称）
        Database Password: 设置一个强密码（请记住！）
        Region: 选择 Northeast Asia (Tokyo) 或其他亚洲节点（更快）
        Pricing Plan: 选择 Free
    等待 1-2 分钟，项目创建完成
2️⃣ 获取数据库连接字符串
    创建完成后：
    进入项目控制台->点击左侧菜单的⚙️Project Settings->点击Database->找到Connection String部分
    选择 URI 格式，复制连接字符串（类似这样）：
       postgresql://postgres.xxxxxxxxxxxxx:[YOUR-PASSWORD]@aws-0-ap-southeast-1.pooler.supabase.com:6543/postgres
    重要：将 [YOUR-PASSWORD] 替换为您刚才设置的密码
3️⃣ 配置到项目
    获取到连接字符串后，直接把完整的连接字符串发给我，我会帮您配置好！格式示例：
    postgresql://postgres.xxxxx:你的密码@xxxxx.supabase.com:6543/postgres
    或者，如果您已经有其他 PostgreSQL 数据库（Neon、Railway 等），也可以直接提供连接字符串给我！
```

### 创建数据库
- 你可以在 `Supabase`、`Neon` 等云数据库平台创建数据库，得到云数据库的远程连接地址，类似这种：
```Plain Text
postgresql://postgres.xxx:xxxxxx@aws-0-ap-southeast-1.pooler.supabase.com:6543/postgres
```
- 你也可以使用自建的 PostgreSQL 数据库，得到数据库的连接地址，类似这种：
```Plain Text
postgresql://user:password@127.0.0.1:5432/my_shipany_project
```
建议本地开发使用自建的 PostgreSQL 数据库，线上版本使用云数据库。  
常用数据库的创建和连接地址获取，可以参考：[数据库](https://shipany.ai/zh/docs/database) 部分的文档。  

### 设置环境变量  
把上一步骤得到的数据库连接地址填入环境变量 `DATABASE_URL`。  
```Plain Text
DATABASE_URL = "postgresql://user:password@127.0.0.1:5432/my_shipany_project"
DATABASE_PROVIDER = "postgresql"
DB_SINGLETON_ENABLED = "true"
DB_MAX_CONNECTIONS = "1"
```

### 迁移数据表  
执行以下命令，迁移数据表  
```Plain Text
pnpm db:generate
pnpm db:migrate
```
迁移数据表命令，在连接数据库时，读取的是 `.env.development` 文件中的`DATABASE_URL` 变量。

#### （a）检查你的数据库能否被正常连接
如果在执行迁移命令：`pnpm db:migrate` 时遇到 `Timeout` 超时问题，或者长时间无响应。你需要通过以下命令检查你的数据库能否被正常连接。  

```Plain Text
psql "postgresql://user:password@address:port/database" # YOUR-DATABASE-URL
```

如果通过命令直接连接数据库也无法连上，你需要检查你的数据库地址是否有误，或者是否存在网络问题（比如防火墙、代理等）。  

正常执行 `pnpm db:migrate` 迁移数据表成功后，你可以再次执行上述命令，验证数据表是否成功创建。  

#### （b）本地和远程数据库地址切换  
你可以在本地开发时，把 `DATABASE_URL` 设置成本地数据库地址。部署上线前，把 `DATABASE_URL` 设置成线上数据库地址，执行完迁移数据表命令，再改回本地数据库地址。  
在 `.env.development` 文件中，通过注释来切换数据库地址。  

```Plain Text
# local database
DATABASE_URL = "postgresql://user:password@127.0.0.1:5432/my_shipany_project"

# remote database
# DATABASE_URL = "postgresql://postgres.xxx:xxxxxx@aws-0-ap-southeast-1.pooler.supabase.com:6543/postgres"

DATABASE_PROVIDER = "postgresql"
DB_SINGLETON_ENABLED = "true"
DB_MAX_CONNECTIONS = "1"
```

## （3）[配置登录鉴权](https://shipany.ai/zh/docs/quick-start#%E9%85%8D%E7%BD%AE%E7%99%BB%E5%BD%95%E9%89%B4%E6%9D%83)
ShipAny 使用了 [Better Auth](https://better-auth.com/) 实现用**户登录鉴权**功能。  
如果你的网站只使用 Landing Page 实现静态网站功能，可以不配置登录鉴权。  
如果你的网站需要用户登录、支付、管理后台等功能，必须配置登录鉴权。  

### 生成鉴权密钥
通过以下命令生成随机的鉴权密钥。  
```Plain Text
openssl rand -base64 32
```

### 设置环境变量
把上一步骤生成的鉴权密钥填入 `.env.development` 文件中的 `AUTH_SECRET` 变量。  
```Plain Text
AUTH_SECRET = "your-secret-key"
```

配置了 `AUTH_SECRET` 后，默认开启**邮箱登录**，用户访问你的网站时，会请求 `/api/auth/get-session` 接口检查登录状态（也就是他的邮箱和密码鉴权）。未配置 `AUTH_SECRET` 时，不会检查登录状态。  

## （4）[配置管理后台访问](https://shipany.ai/zh/docs/quick-start#%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E5%90%8E%E5%8F%B0%E8%AE%BF%E9%97%AE)

ShipAny 内置了后台管理系统和基于权限的访问控制（RBAC），你**需要先完成上**面的 配置数据库 和 配置登录鉴权 步骤，再按照下面的步骤配置管理后台访问。

### 初始化权限

执行以下命令，初始化权限配置。

```Plain Text
pnpm rbac:init
```

此步骤会往数据库写入默认的角色和权限列表，连接的是 `.env.development` 文件中 `DATABASE_URL` 对应的数据库。

如果连接的是远程数据库，此步骤可能会遇到 `Timeout` 超时问题，重试即可。

可以配置 `DB_SINGLETON_ENABLED = "true"`，启用数据库单例模式，复用连接，提升初始化速度。

### 注册管理员账户

访问 `http://your-domain/admin` 进入后台管理系统，第一次会遇到登录拦截，重定向到 `/sign-in` 登录页面。你需要先通过邮箱注册一个~~管理员~~账户（后面更改为管理员权限），比如 `admin@xxx.com`

### 分配超级管理员权限

执行以下命令，给新注册的账户分配超级管理员权限

```Plain Text
pnpm rbac:assign -- --email=admin@xxx.com --role=super_admin
```

### 访问管理后台

再次访问 `http://your-domain/admin`，使用管理员账户登录，即可进入管理后台。

---

### Cursor相关对话记录

```Bash
🎊 Cursor自动配置版本----恭喜！项目已完全配置完成！
✅ 已完成的配置：
✅ 环境变量配置 - .env.local 文件创建完成
✅ Supabase PostgreSQL - 云端数据库连接配置成功
✅ 数据库架构 - 18个表创建完成
✅ RBAC 权限系统 - 29个权限 + 4个角色初始化完成
✅ 超级管理员账户 - 创建并分配角色成功
✅ 登录功能 - CORS 问题修复，登录正常
✅ 开发服务器 - 运行在 http://localhost:3001
🔑 您的登录信息
**访问地址**: http://localhost:3001
**登录页面**: http://localhost:3001/zh/sign-in
**邮箱**: alexhe8407@gmail.com
**密码**: Password123!
**角色**: **Super Admin（超级管理员）**
🚀 现在可以做什么？
1️⃣ 登录系统
访问 http://localhost:3001/zh/sign-in，使用上面的账号密码登录
2️⃣ 访问管理后台
登录后访问：http://localhost:3001/zh/admin，您拥有完整的管理员权限！
3️⃣ 查看数据库
Drizzle Studio: https://local.drizzle.studio 或通过 Supabase 控制台查看
4️⃣ 开始开发
开发服务器正在 http://localhost:3001 运行
修改代码会自动热重载

找到了！问题在于环境变量配置。.env.local 中的 NEXT_PUBLIC_APP_URL 设置为 http://localhost:3000，但项目实际运行在 http://localhost:3001！让我更新环境变量：

📚 项目结构
**前端页面**: src/app/[locale]
**API 路由**: src/app/api
**组件**: src/shared/components
**数据库模型**: src/shared/models
**配置**: src/config

💡 常用命令
pnpm dev              # 启动开发服务器
pnpm build            # 构建生产版本
pnpm start            # 运行生产版本
pnpm lint             # 代码检查
pnpm db:studio        # 打开数据库管理界面
pnpm db:push          # 推送数据库架构变更
pnpm db:generate      # 生成数据库迁移文件
pnpm rbac:init        # 初始化权限系统
pnpm rbac:assign      # 分配用户角色
```

---

# 二、shipany本地部署运行（霍炜佳版本）
### 在docker中建立本地postgresql数据库
新建数据库文件夹，建立docker-compose.yml文件，内容如下

```YAML
version: '3.8'

services:
  db:
    image: postgres:15
    container_name: postgres
    restart: always
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: bull
    ports:
      - "5432:5432"
    volumes:
      # 关键修改在这里：
      # 格式：/盘符/路径/到/您的文件夹:/var/lib/postgresql/data
      # 请确保 D:\DatabaseFiles\PG15_Data 这个文件夹已经存在
      - /g/postgres/data:/var/lib/postgresql/data
```

### 在Docker Desktop中运行数据库docker
![image.png](图片和附件/image%2013.png)

在Terminal中运行下面代码
![image.png](图片和附件/image%209.png)

```Plain Text
docker compose up -d
```

启动后看到
![image.png](图片和附件/image%2051.png)
![image.png](图片和附件/image%2042.png)

### 根据文档本地运行shipany
可参考文档：https://shipany.ai/zh/docs/quick-start

注意数据库用本地数据库链接字符串：

![image.png](图片和附件/image%207.png)

数据库名，用户，密码，端口号对应docker-compose.yml文件中内容

其余的按照文档步骤一步一步走就行

### 调试项目

如果运行不起来，用cursor的AI多轮对话调整直到正常运行

# 三、合并v0和shipany

把以上跑起来的项目分别复制到新的文件夹，并用cursor打开，运行提示词：

**合并提示词**

```Plain Text
我有两个项目放在同一个文件夹中:
-/fengshuibedroom是卧室风水网站源码
-/shipany是脚手架组件项目源码，/shipany/readme_claude4.5think.md是shipany项目的文档
我需要在shipany脚手架项目中，将fengshuibedroom卧室风水网的功能合并进来，保证shipany脚手架项目功能和整体项目结构的基础上，增加fengshuibedroom的页面。请你先不要动手操作代码，只需要
1.分析这两个项目的目录结构
2.输出详细的迁移步骤方案(页面、组件、样式、API、配置分别怎么处理)
我们一步一步来。
```

```Plain Text
根据以上迁移方案，逐步执行
```

```Plain Text
怎么运行合并后的项目
```

用cursor逐步调错和优化，完成正式的网站开发。

# 四、部署发布合并后的项目

### 新建Supabase数据库

进入 https://supabase.com/，在https://supabase.com/database下创建新项目，获得对应数据库信息。

![image.png](图片和附件/image%2026.png)

![image.png](图片和附件/image%2030.png)

![image.png](图片和附件/image%2041.png)

![image.png](图片和附件/image%2014.png)

### 将本地数据库迁移到Supabase

![\{F090C30D-086C-4F61-88DF-98532FD22198\}.png](图片和附件/{F090C30D-086C-4F61-88DF-98532FD22198}.png)

[配图已删除：原图含敏感信息]

![image.png](图片和附件/image%2027.png)

![image.png](图片和附件/image%2052.png)

![image.png](图片和附件/image%2033.png)

### 替换数据库字符串

![image.png](图片和附件/image%2036.png)

![image.png](图片和附件/image%2040.png)

### 用GitHub Desktop项目上传github

![image.png](图片和附件/image%2038.png)

![image.png](图片和附件/image.png)

![image.png](图片和附件/image%2011.png)

![image.png](图片和附件/image%2032.png)

![image.png](图片和附件/image%2049.png)

![image.png](图片和附件/image%2019.png)

### 新建vercel项目

进入：https://vercel.com/

![image.png](图片和附件/image%2037.png)

![image.png](图片和附件/image%2050.png)

![image.png](图片和附件/image%2022.png)

![image.png](图片和附件/image%203.png)

![image.png](图片和附件/image%2016.png)

![image.png](图片和附件/image%2039.png)

![image.png](图片和附件/image%2043.png)

![image.png](图片和附件/image%204.png)

![image.png](图片和附件/image%2024.png)

![image.png](图片和附件/image%2028.png)

![image.png](图片和附件/image%2021.png)

![image.png](图片和附件/image%2031.png)

# 五、绑定域名

### 购买域名

https://www.namecheap.com/

### 管理域名

![image.png](图片和附件/image%2010.png)

![image.png](图片和附件/image%2047.png)

![image.png](图片和附件/image%201.png)

![image.png](图片和附件/image%2012.png)

![image.png](图片和附件/image%2046.png)

![image.png](图片和附件/image%206.png)

![image.png](图片和附件/image%2045.png)

![image.png](图片和附件/image%2044.png)

注意按这种方式进行DNS配置，后续可能出问题。需要调整，具体原因和调整方式，详细见：https://chatgpt.com/s/t_695fb4db424c819197c1f8527c63cda6

# 六、配置支付

见上级文档中的子文档《09-Creem支付》
