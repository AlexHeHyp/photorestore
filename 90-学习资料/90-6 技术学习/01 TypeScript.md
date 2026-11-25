# 12-1 TypeScript
# 一、TypeScript 是什么（10 秒定位）
> **TypeScript = JavaScript + 类型系统（编译期）**
> 

- **运行时还是 JavaScript**
- **类型只在开发 / 编译期生效**
- 不会影响性能

# 二、变量 \& 基础类型（第一天必会）
## 1️⃣ 基本写法
```TypeScript
let a: number = 10
let b: string = "hello"
let c: boolean = true
```

## 2️⃣ 自动类型推断（你会大量用）
```TypeScript
let x = 10          // 推断为 number
let y = "hello"     // 推断为 string
```
👉 **99% 情况不需要手写类型**

## 3️⃣ 常见基础类型


# 三、函数（最重要，没有之一）
## 1️⃣ 最基础函数
```TypeScript
function add(a: number, b: number): number {
    return a + b
}
```
📌 返回值类型 **可省略**：
```TypeScript
function add(a: number, b: number) {
    return a + b
}
```

## 2️⃣ 箭头函数（Next\.js / React 高频）
```TypeScript
const add = (a: number, b: number) => {
    return a + b
}
```
一行简写：
```TypeScript
const add = (a: number, b: number) => a + b
```

## 3️⃣ 可选参数（非常常见）
```TypeScript
function greet(name?: string) {
    return name ? `Hello ${name}` : "Hello"
}
```
📌 Python 类似：
```TypeScript
def greet(name=None):
```

# 四、对象（你会天天写）
## 1️⃣ 直接写对象（类型自动推断）
```TypeScript
const user = {
    id: 1,
    name: "Tom",
}
```

## 2️⃣ 显式对象类型（API / 数据结构）
```TypeScript
const user: {
  id: number
  name: string
} = {
  id: 1,
  name: "Tom",
}
```

## 3️⃣ interface（**强烈推荐**）
```TypeScript
interface User {
  id: number
  name: string
}

const user: User = {
  id: 1,
  name: "Tom",
}
```

📌 `interface` 是 TS 工程核心

# 五、数组（比 Python 简单）
```TypeScript
const nums: number[] = [1, 2, 3]
const users: User[] = []
或：
const nums: Array<number> = [1, 2, 3]
```

# 六、联合类型（TS 精华之一）
```TypeScript
let id: number | string

id = 1
id = "abc"
```
📌 Python 没有原生等价

## 实战例子（API 常见）
```TypeScript
function printId(id: number | string) {
  console.log(id)
}
```

# 七、类型判断（配合联合类型）
```TypeScript
function printId(id: number | string) {
  if (typeof id === "string") {
    console.log(id.toUpperCase())
  } else {
    console.log(id)
  }
}
```

# 八、null / undefined（新手必踩坑）
```TypeScript
let name: string | null = null
```
使用前必须判断：

```TypeScript
if (name) {
  console.log(name.toUpperCase())
}
```
📌 **TS 强制你处理空值，这点非常像后端语言**

# 九、any（能不用就不用）
```TypeScript
let data: any
data = 1
data = "hello"
```
🚫 等价于：
> **关闭 TypeScript**
> 
> 
👉 只在：
- 第三方库
- 快速验证

# 十、unknown（比 any 安全）
```TypeScript
let data: unknown

if (typeof data === "string") {
  console.log(data.toUpperCase())
}
```

# 十一、类型断言（你会看到，但少写）
```TypeScript
const value = data as string
```
📌 类似 C++ cast，但安全性更高

# 十二、class（Next.js 里不多，但要能看懂）
```TypeScript
class User {
  name: string
  
  constructor(name: string) {
    this.name = name
  }
}
```

# 十三、export / import（模块）

```TypeScript
// utils.ts
export function add(a: number, b: number) {
  return a + b
}
```

```TypeScript
import { add } from "./utils"
```