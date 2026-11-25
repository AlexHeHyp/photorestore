# Supabase和Google账号关联

## （一）V0下Supabase的使用  
### （1）博客功能添加

1. 打开v0，找到你之前做的一个项目。回到你原来打开的v0项目左边继续到对话框里面接着提需求：

![image.png](图片和附件/image%2017.png)

```Markdown
## 需求
我们要为这个项目添加「博客」功能。
首页顶部右上角出现导航栏 -博客。
## Route 路由
/blog -这里是博客列表的地址/blog/[id]- 这里是单篇博客的地址，显示博客的一切内容
## 渲染方式
SSR，服务端渲染
## 数据来源
使用 https://jsonplaceholder.typicode.com/guide/的API数据

```

2. 点击左边Connect，选择免费版来进行安装。

![image.png](图片和附件/image%205.png)

![image.png](图片和附件/image%2012.png)

3. 安装好后，点击管理后，就可进行相关的后续配置。

![image.png](图片和附件/image%2015.png)

### （2）数据库可编辑博客

1. 在V0中提出一个“增加Supabase内容”的相关需求，如以下提示词或其他类似需求。让V0去实现该需求。

```Plain Text
我们项目中已经集成了Supabase功能。
接下来，我们需要把项目中的博客功能，替换成使用Supabase数据库的真实数据。
我的需求是:
1. 在Supabase中建立博客表
2. 在博客表中插入10条博客内容，你可以编造一些。
3. 修改代码，使我们的博客功能，从数据库中读取数据

```

![image.png](图片和附件/image%2021.png)

在V0实现需求的过程中，它会根据需求来写一些SQL来执行相关的操作（如表创建，记录插入等），会需要征求你的同意。点击RUN ALL来同意。

![image.png](图片和附件/image%2018.png)

2. 去V0的对应项目首页看下，对应的博客功能及数据应该已经建立和更新了。

3. 去V0的Connect->Supabase->Manage里面，可以查看和修改这些对应的数据。

   - Open it in Supabase

![image.png](图片和附件/image%207.png)

   - 在左边Table Editor找到post表，点击查看数据

![image.png](图片和附件/image%2022.png)

   - 修改一条数据，在你的vercel页面刷新，页面内容应该跟随发生变化

![image.png](图片和附件/image%209.png)

![image.png](图片和附件/image%2016.png)

### （3）用户注册实现

等supabase和google配置好了后，再在v0里面提用户gmail注册的需求

```Plain Text
接下来我们要实现用户的注册和登录功能。
我们提供“通过邮箱注册"和用Gmail登陆两种方式，
项目已经集成了Supabase、并且在Authenication中打开了Email注册登录功能

```

## （二）用户注册登录

可参考：https://supabase.com/docs/guides/auth/social-login/auth-google

在项目的第一天，就需要搞定注册登录。得益于v0和supabase，这个事情是非常非常非常简单的。

### （1）Supabase的配置

1. 回到Supabase，找到 **Authentication** 下的** Sign In****/****Providers**

![image.png](图片和附件/image%2010.png)

2. 在**Supabse Auth**下打开**Allow new users to sign up**, 关闭** Confirm email **来方便测试(上线真实项目一定需要打开)

![image.png](图片和附件/image%206.png)

（这些开关是啥意思，你可以自行问AI，在MAC下的朋友一定要用Dia浏览器，直接点下就可以了）

![image.png](图片和附件/image%2011.png)

3. Supabase提供多种auth供应商（Email、Phone、Apple、Azure、Facebook、Github、Google、LinkedIn、Twitter），我们只先搞邮箱、Gmail登录。具体操作在** Auth Providers **下。

![image.png](图片和附件/image.png)

邮箱自己尝试，这里讲Gmail

4. 由于海外账号通常使用 Google 账号进行登录，所以我们先需要完成 Google 账号的配置才可以进行下面的步骤。

复制** Callback URL**，用于google账号的配置的客户端OAuth URL重定向使用。

![image.png](图片和附件/image%2014.png)

如：https://fkvnuqdauagkxpomedql.supabase.co/auth/v1/callback

5. 在完成goodle账号的配置（具体见本文后面的“Google 账号配置”部分）和 Google下OAuth的配置（具体见本文后面的“Google下OAuth的配置”部分）后，再回到Supabase的**Auth Providers**未配置完的地方，按下面的步骤来完成对Supabase下的Google进行配置。

6. 将google所获取的OAuth client相关的信息（ID, secret）进行粘贴

[配图已删除：原图含敏感信息]

7. 打开**Enable Sing in with Google**开关，进行**Save**。

[配图已删除：原图含敏感信息]

8. 回到Supabase的**Authentication**页面，进行**URL Configuration工作**

![image.png](图片和附件/image%2020.png)

9. 点击**add url**，填写你针对本项目在google填的全部重定位URL。

![image.png](图片和附件/image%204.png)

10. 设置 网点的正式URL

可以用上一步的redirect url中的正式版本的重定位URL来进行替换保存。

如：https://v0-country-information-app.vercel.app

![image.png](图片和附件/image%203.png)

11. 跟进清单，检查是否完全填写好。包括：

Site URL: 正式URL，需与vo发布的地址一致
Redirect URLs:  localhost、正式、开发环境 + /auth/callback，需要和google开发者平台完全一致

12. 如果以上没问题的话，你应该可以用gmail来正常注册登陆了。

### （2）Google 账号配置

1. 打开 console.cloud.google.com，新建项目

```Shell
**登录控制台** 访问 [console.cloud.google.com](https://console.cloud.google.com/) 并登录您的 Google 账号。
**打开项目选择器** 在页面顶部的工具栏中，点击当前项目名称（如果您还没有项目，通常会显示“选择项目”或默认的项目 ID）。
**点击“新建项目”** 在弹出的对话框窗口的右上角，点击 **“新建项目” (New Project)** 按钮。
**填写项目信息**
**项目名称 (Project Name)：** 为您的项目起一个易于识别的名字。
**项目 ID (Project ID)：** 系统会自动生成一个唯一的 ID。点击“编辑”可以自定义，但项目创建后**无法更改**。
**组织 (Organization)：** 如果您使用的是企业账号，请选择所属组织；个人账号通常选择“无组织”。
**位置 (Location)：** 选择上级文件夹或组织（如果有）。
**完成创建** 点击底部的 **“创建” (Create)**。系统需要几秒钟时间来处理，完成后您会在右上角的通知图标处看到成功提示。
```

![image.png](图片和附件/image%2027.png)

2. 通过导航或者快捷，点击API和服务--凭据

![image.png](图片和附件/image%2025.png)

3. 点击 **Create credentials** (创建凭据)，选择**OAuth Client ID **(OAuth客户端ID)

![image.png](图片和附件/image%2024.png)

![image.png](图片和附件/image%2026.png)

4. 在对应的选项中按情况来填写信息，不要漏了就好

5. 先填写以下两项，放这儿等（先不要点击 **Create **按钮）等Supbase的google项填写好了，再继续填其它几项。

    Application type 选** Web application**

![image.png](图片和附件/image%2023.png)

### （3）Google下OAuth的配置

1. 在Google开发者后台，通过Add URL来填写**你需要配置项目**的回调地址

![image.png](图片和附件/image%202.png)

顺手把 开发环境(v0-your_publish_project_name.vercel.app)、本地测试(http://localhost:3000)、 正式环境（你自己买的域名）等，在后面都加上/auth/callback，添加到重定向中。

![image.png](图片和附件/image%208.png)

2. 完成所有URL的重定向添加后，点击 **Create** 按钮来进行创建对应的OAuth client。成功的结果如下：

[配图已删除：原图含敏感信息]

3. 先复制并保存对应的客户端id和密钥（推荐），以备Supabase的需要。也可以先不要关闭OAuth client Create页面，后续需要客户端ID和密钥。
