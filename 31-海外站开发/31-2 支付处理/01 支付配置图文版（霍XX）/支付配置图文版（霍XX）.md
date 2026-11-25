# 支付配置图文版（霍炜佳）

参考资料：https://www.creem.io/dashboard/home

## 在Creem中配置你的商品
首先，创建一个商店，然后进入developers下创建商品（注：Test mode和非Test mode创建的商品是不一样的， 对应的wehook只能生成一个）。  
![image.png](图片和附件/image%2029.png)
![image.png](图片和附件/image%205.png)
![image.png](图片和附件/image%2041.png)
![image.png](图片和附件/image.png)

## Creem中获取API key和WebHook
### （1）在Creem的developers下，获取API key
![image.png](图片和附件/image%2043.png)
![image.png](图片和附件/image%2031.png)

### （2）在Creem的developers下，配置对应的Webhook
主要是配置wehhook的url和获取webhook的signing secret  
![image.png](图片和附件/image%2034.png)
![image.png](图片和附件/image%2046.png)
![image.png](图片和附件/image%2022.png)
![image.png](图片和附件/image%2044.png)
![image.png](图片和附件/image%2035.png)

## 将Creem信息配置到网站代码和后台
(1) 将creem配置好的商品对应的Product ID保存下来，将creem对应的API和webhook信息也保存下来，后续要在你网站的前端代码（对应pricing.json中）和后台管理（shipany中）中进行修改和配置 。  
![image.png](图片和附件/image%2037.png)  
（2）根据自己需要，配置价格页面文件（主要是product_id）：  
- \src\config\locale\messages\en\pricing.json
- \src\config\locale\messages\zh\pricing.json

（3）在网站的后台支付中，选中creem进行相关项配置（API key、Signing Secret、Production IDs）  
![image.png](图片和附件/image%2018.png)  
![image.png](图片和附件/image%2020.png)  
**注意：product_id一定要对应上。**  

## 开通Creem的实时支付  
### （1）创建账户  
进入：https://www.creem.io/dashboard/balances/accounts  
[配图已删除：原图含敏感信息]
![image.png](图片和附件/image%201.png)

### （2）对业务和产品进行情况说明
[配图已删除：原图含敏感信息]
![image.png](图片和附件/image%2027.png)
![image.png](图片和附件/image%2047.png)
![image.png](图片和附件/image%2023.png)
![image.png](图片和附件/image%207.png)
![image.png](图片和附件/image%203.png)
[配图已删除：原图含敏感信息]
![image.png](图片和附件/image%2038.png)
![image.png](图片和附件/image%2019.png)
![image.png](图片和附件/image%2045.png)
![image.png](图片和附件/image%202.png)
![image.png](图片和附件/image%2032.png)
![image.png](图片和附件/image%2010.png)

### （3）个人身份验证
可跳过Sumsub Id。
[配图已删除：原图含敏感信息]
![image.png](图片和附件/image%2030.png)
![image.png](图片和附件/image%2042.png)
![image.png](图片和附件/image%2036.png)
[配图已删除：原图含敏感信息]
![image.png](图片和附件/image%2015.png)
![image.png](图片和附件/image%2014.png)
![image.png](图片和附件/image%204.png)
![image.png](图片和附件/image%209.png)
![image.png](图片和附件/image%2012.png)
![f192506926ee042cbc5308309d0138f2.png](图片和附件/f192506926ee042cbc5308309d0138f2.png)

### （4）添加收款账号（支付宝）
需要填写为全英文（姓名用拼音）
![image.png](图片和附件/image%2013.png)
![image.png](图片和附件/image%2033.png)
[配图已删除：原图含敏感信息]
[配图已删除：原图含敏感信息]
[配图已删除：原图含敏感信息]
[配图已删除：原图含敏感信息]
[配图已删除：原图含敏感信息]

### （5）审核与修改
[配图已删除：原图含敏感信息]
审核要求修改
![image.png](图片和附件/image%2011.png)

修改：Privacy Policy and Terms of Service

```Plain Text
本网站是：Professional bedroom feng shui analysis tool. Using AI vision models to analyze your bedroom layout and provide optimization suggestions.的网站，将 @fengshuibedroom.ai/content/pages/privacy-policy.zh.mdx  @fengshuibedroom.ai/content/pages/privacy-policy.mdx 中关于“这是一个专为帮助您快速高效地构建 AI SaaS 初创企业而设计的 **NextJS 脚手架**”替换
```

```Plain Text
本网站是：Professional bedroom feng shui analysis tool. Using AI vision models to analyze your bedroom layout and provide optimization suggestions.的网站，将@fengshuibedroom.ai/content/pages/terms-of-service.zh.mdx @fengshuibedroom.ai/content/pages/terms-of-service.mdx 中关于“这是一个专为快速高效地构建 AI SaaS 初创公司而设计的 NextJS 样板”替换
```

测试信用卡号

```Plain Text
4242 4242 4242 4242
```
