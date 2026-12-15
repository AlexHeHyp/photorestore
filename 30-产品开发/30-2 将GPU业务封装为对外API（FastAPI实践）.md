# 30-2 将GPU业务封装为对外API（FastAPI实践）

> 文档日期：2026-12-09。
> 定位：回答两个问题——① FastAPI 是什么情况（现状与角色定位）；② 具体怎么把 GPU 图像增强业务封装成可对外的 API。作为 [30-1 GPU资源池部署方案](<30-1 自研与开源模型的GPU资源池部署方案.md>) 的软件层细化，给出架构、接口设计、代码骨架与常见坑。
> 依据：FastAPI 现状为 2026-12-09 GitHub Releases 一手核实；接口设计对齐 [01-1](<../01-背景介绍/01-1 深圳明犀科技有限公司情况.md>)（现有 API 规格与参数）、[00 主文档](<../00-画面增强放大业务.md>)（B 端需求：异步任务、用量记录、版本可回滚；成本纪律）、[30-1](<30-1 自研与开源模型的GPU资源池部署方案.md>)（队列与混合资源池）；代码骨架为标准工程模式（⚠️ 示意代码，落地时按实测环境调整）。
> 证据边界：**代码骨架未在本项目环境运行验证**，版本号以执行时锁定为准；性能与容量结论一律遵循 30-1 §5 的实测纪律。

## 〇、结论先行

1. **FastAPI 现状（2026-12-09 一手核实）**：最新版 **0.162.2**（2026-11-07 发布），2026 年 10-11 月连续发布 0.158.0→0.162.2 五个版本，维护者 tiangolo 活跃，2026 年新增官方 FastAPI Cloud 与官方 AI 代理 skill——**项目健康、生态成熟，是 Python AI 服务封装的事实标准之一**。注意它至今仍是 **0.x 版本号**（minor 版本可能带破坏性变更，如 0.160.0 的表单布尔默认值变更），**项目必须锁版本**（`fastapi==0.162.*` 级别）。
2. **角色定位（最容易被误解的一点）**：FastAPI 只是 **HTTP API 层**（请求校验/路由/文档/鉴权），**不是推理引擎**——模型推理是 PyTorch 的事。它适合做"GPU 业务的门面"，不适合在接口函数里直接跑长推理。
3. **封装的正确姿势（一句话）**：**推理核心写成平台无关的纯 Python 类（加载→预处理→推理→后处理），外面按场景套三种壳**——① 单机一体服务（FastAPI 进程内嵌推理，MVP 用）；② 资源池网关（FastAPI 只管鉴权/计费/入队，GPU worker 从队列领任务，30-1 的正式形态）；③ Serverless 壳（Modal function / RunPod handler）。**一处核心，三处复用**。
4. **接口形态双轨**：轻任务同步返回（`POST /v1/enhance`），重任务异步提交（`POST /v1/tasks` + `GET /v1/tasks/{id}` + webhook）——SupPixel 现有产品（FAQ 已写"任务提交后可关浏览器"）、00 §8.1 P1 能力项、B 端客户需求三者都指向异步为主。
5. **三个必须内建的业务语义**（与既有文档对齐）：失败不扣费（03-5 对外承诺）、幂等（重复提交不重复扣费，30-1 §4.1）、模型版本可回滚（00 §5.2 B 端需求）。

---

## 一、FastAPI 是什么情况

### 1.1 基本事实（2026-12-09 核实）

| 项 | 情况 | 来源 |
|---|---|---|
| 最新版本 | 0.162.2（2026-11-07） | GitHub Releases 一手 |
| 发布节奏 | 2026-10-21~11-07 连发 0.158.1→0.162.2 共 7 个版本 | GitHub Releases 一手 |
| 维护者 | Sebastián Ramírez（tiangolo），全职维护，有商业赞助生态 | 官网/发布页 |
| 2026 新动向 | 官方 FastAPI Cloud（GA）、面向 AI 编码代理的官方 skill | 0.162.1/0.162.2 发布说明 |
| 技术底座 | Starlette（ASGI）+ Pydantic v2（校验）+ uvicorn（服务器） | 官方文档 |

### 1.2 它是什么、不是什么

- **是**：Python 的现代 Web 框架——异步原生、类型驱动（Pydantic 模型即请求/响应 schema）、**自动生成交互式 API 文档**（OpenAPI/Swagger UI，`/docs` 路径开箱即用——这对 B 端客户接入是现成的"可复现 API 说明"，正好满足 00 §5.2 的交付要求）。
- **不是**：推理引擎、任务队列、GPU 调度器。模型加载与推理靠 PyTorch；排队靠 Redis；调度靠 30-1 的架构。
- **为什么选它**：AI 服务封装的主流选择（生态内示例最多、招人容易、AI 代码助手对它训练充分）；类型校验把"参数错误"挡在进 GPU 之前（省算力）；自动文档省掉单独写开发者文档的工作量。
- **代价与纪律**：0.x 版本 minor 可能有破坏性变更——**锁版本 + 升级看 changelog**；默认单进程事件循环**不能直接跑长推理**（见 §4.1 坑 1）。

---

## 二、总体设计：三层分离

```text
┌─────────────────────────────────────────────────────────────┐
│ 对外 API 层（FastAPI）                                        │
│ 鉴权(API Key) · 限流 · 参数校验 · 计费预扣 · 任务编排 · 文档  │
│   不含模型代码，不要求 GPU                                    │
├─────────────────────────────────────────────────────────────┤
│ 推理核心（纯 Python 类，平台无关）                             │
│ class EnhanceCore: load() → enhance(image, params) → bytes   │
│ PyTorch + fp16 + 常驻显存 + 显存预算                          │
├─────────────────────────────────────────────────────────────┤
│ 承载壳（三选一，同一核心）                                     │
│ A 单机一体：FastAPI lifespan 内嵌核心，每卡一进程（MVP）       │
│ B 资源池：网关(FastAPI) + Redis 队列 + GPU worker(纯进程)     │
│ C Serverless：Modal function / RunPod handler 包装核心       │
└─────────────────────────────────────────────────────────────┘
```

**为什么这样分**：① 核心不依赖 Web 框架，可以在 Modal/RunPod/自有机器上原样跑（30-1 的双栈容灾要求）；② 网关无 GPU，可以部署在任意轻量主机（靠近用户、低成本）；③ 换框架/加平台时只动壳不动核心。

---

## 三、对外 API 的接口设计（对齐 01-1 现有规格）

### 3.1 端点总表

| 端点 | 方法 | 用途 | 备注 |
|---|---|---|---|
| `/v1/enhance` | POST | **同步**增强（轻任务） | 目标 P95 秒级；超网关超时上限的任务应改走异步 |
| `/v1/tasks` | POST | **异步**任务提交（重任务/大图） | 返回 `task_id`；幂等键去重 |
| `/v1/tasks/{task_id}` | GET | 查询任务状态/结果 | `queued/running/succeeded/failed`；结果给预签名 GET URL（短有效期） |
| `/v1/uploads` | POST | 申请**预签名直传 URL** | 大图走 R2 直传，base64 只留给小图内部调试 |
| `/v1/webhooks` | PUT | 配置回调地址 | B 端可选；带签名头防伪造 |
| `/docs` | GET | OpenAPI 交互文档 | FastAPI 自动生成，即 B 端接入文档 |

### 3.2 请求参数（直接映射 01-1 的产品参数）

```json
POST /v1/tasks
{
  "model": "balance | ultra",          // 01-1 双模型；Ultra 擅长文字数字/低分重建
  "image": { "url": "https://..." },   // 或 {"upload_id": "..."}（预签名直传后的引用）
  "params": {
    "scale": 2,                        // 放大倍数；或指定输出长边
    "output_long_edge": null,
    "texture_richness": 5,             // 纹理锐度（01-1）
    "creativity": 3,                   // 创造性（01-1）
    "global_regeneration": 0,          // 全局重绘（01-1）
    "prompt": ""                       // 英文提示，≤300 字符（01-1）
  },
  "output": { "format": "jpg | png", "quality": 95 },
  "idempotency_key": "cust-20261209-0001",   // 幂等键（必填）
  "webhook_url": null,
  "metadata": { "client_ref": "..." }   // B 端回传自定义字段
}
```

**校验规则（Pydantic 层直接实现，进 GPU 前拦截）**：图片 ≤20MB、输入 ≤8192×6144、格式 JPG/PNG/BMP/WEBP、输出 JPG/PNG、prompt 英文 ≤300 字符（01-1 规格；上线前按 00 §2.2 的提醒**以当前接口实测为准**再固化）。

### 3.3 响应与错误语义（业务规则）

| 语义 | 实现 |
|---|---|
| **失败不扣费** | 提交时**预扣** credits → 任务 `succeeded` 才确认；`failed` 自动返还（03-5 P0-4 对外承诺的服务端实现） |
| **幂等** | 相同 `idempotency_key`（+租户）24h 内返回同一 `task_id`，不重复入队不重复扣费 |
| **版本可回滚** | 响应头带 `x-model-version: balance@v1.2`；请求可显式指定 `model_version`（00 §5.2 B 端需求） |
| **配额与限流** | API Key 维度：并发任务数上限 + RPM 限流（Redis 令牌桶）；免费/付费不同档（30-1 队列优先级） |
| **错误码** | 400 参数错（进 GPU 前拦截）→ 不扣费；402 配额不足；401 鉴权；413 图过大；429 限流；5xx/任务 failed → 已扣返还 |

---

## 四、代码骨架（⚠️ 示意代码：标准模式，未在本项目环境运行）

### 4.1 推理核心（平台无关，三种壳共用）

```python
# core/inference.py
import torch

class EnhanceCore:
    """推理核心：不含任何 Web/平台依赖。加载一次，常驻显存。"""
    def __init__(self, weights_dir: str, device: str = "cuda", fp16: bool = True):
        self.device = device
        self.pipe = self._load(weights_dir)            # 按实际模型仓库加载
        if fp16:
            self.pipe = self.pipe.half()               # fp16 第一步（30-1 §4.2）
        self.pipe = self.pipe.to(device).eval()
        self.version = "balance@v1.2"                  # 从权重清单读取，用于响应头/回滚

    def _load(self, weights_dir):                      # 启动时从 R2/本地缓存拉取+校验（30-1 §4.3）
        ...

    @torch.inference_mode()
    def enhance(self, image_bytes: bytes, params: dict) -> bytes:
        img = self._preprocess(image_bytes, params)    # 解码/校验尺寸/分块（tile）准备
        out = self._run_tiles(img, params)             # 分块推理（30-1：单块显存峰值稳定）
        return self._postprocess(out, params)          # 拼接/编码/水印(免费层)
```

### 4.2 壳 A：单机一体服务（MVP，每卡一个进程）

```python
# app_a.py  ——  网关+推理一体；部署：CUDA_VISIBLE_DEVICES=0 uvicorn app_a:app
import asyncio, hashlib, uuid
from contextlib import asynccontextmanager
from typing import Annotated
import anyio
from fastapi import FastAPI, Header, HTTPException, Depends
from pydantic import BaseModel, Field
from core.inference import EnhanceCore

MODEL: EnhanceCore | None = None
SEM: asyncio.Semaphore                 # 每进程并发闸（每卡 1-2 worker 由部署决定）

@asynccontextmanager
async def lifespan(app: FastAPI):
    global MODEL, SEM
    MODEL = EnhanceCore(weights_dir="/data/weights")   # 启动即加载并常驻显存（关键：冷启动 10-60s 只发生在启动）
    SEM = asyncio.Semaphore(1)                          # 本进程同时只跑 1 个推理
    yield
    del MODEL

app = FastAPI(lifespan=lifespan, title="SupPixel Enhance API", version="1.0")

class EnhanceRequest(BaseModel):                       # Pydantic 校验=进 GPU 前拦截
    image_b64: bytes                                   # MVP 用 base64；生产改预签名直传
    model: str = Field(pattern="^(balance|ultra)$")
    scale: int = Field(ge=1, le=8)
    prompt: str = Field(default="", max_length=300)
    idempotency_key: str

# —— 鉴权依赖（示意：生产从 Redis/DB 查 Key 哈希 + 配额）——
async def require_api_key(x_api_key: Annotated[str, Header()]):
    tenant = await lookup_tenant(hashlib.sha256(x_api_key.encode()).hexdigest())
    if tenant is None:
        raise HTTPException(401, "invalid api key")
    await check_rate_limit(tenant)                     # Redis 令牌桶
    return tenant

@app.post("/v1/enhance", dependencies=[Depends(require_api_key)])
async def enhance_sync(req: EnhanceRequest):
    if await seen_idempotency(req.idempotency_key):    # 幂等：24h 内重复提交直接回原结果引用
        return await replay(req.idempotency_key)
    got = SEM.locked()
    if got:
        raise HTTPException(429, "busy, retry or use /v1/tasks")
    async with SEM, asyncio.timeout(120):              # 同步接口给硬超时，防拖死网关
        out = await anyio.to_thread.run_sync(          # 关键：推理放线程池，不阻塞事件循环
            lambda: MODEL.enhance(req.image_b64, req.model_dump()))
    return {"image_b64": out, "x_model_version": MODEL.version}
```

> 说明：同步接口仅适合秒级轻任务；上例用 `anyio.to_thread.run_sync` 把 GPU 调用丢出事件循环是**必须的**（坑见 §6.1）。大图/扩散模型走壳 B 的异步链路。

### 4.3 壳 B：资源池网关 + GPU worker（30-1 正式形态）

```python
# gateway.py  ——  无 GPU，可部署在任意轻量主机
@app.post("/v1/tasks")
async def create_task(req: TaskRequest, tenant=Depends(require_api_key)):
    await charge_credits(tenant, estimate(req))        # 预扣（失败返还见 worker 回调）
    job = await enqueue(
        queue=f"q_{req.model}_{'free' if tenant.free else 'paid'}",  # 模型×付费双维度分队列
        payload={"input_key": req.image.upload_id, "params": req.params,
                 "tenant": tenant.id, "idempotency_key": req.idempotency_key},
        job_id=f"job:{req.idempotency_key}")           # 队列层幂等
    return {"task_id": job.id, "status": "queued"}

@app.get("/v1/tasks/{task_id}")
async def get_task(task_id: str, tenant=Depends(require_api_key)):
    t = await load_task(task_id)                       # Redis/DB 状态机（30-1 §4.1 字段）
    if t.status == "succeeded":
        t.result["download_url"] = await presign_get(t.output_key, ttl=3600)  # 短期预签名
    return t
```

```python
# worker.py  ——  每卡 1-2 个进程；CUDA_VISIBLE_DEVICES 绑定；systemd 守护
def handle(job):                                       # RQ/自建薄队列的消费者
    img = r2_get(job["input_key"])                     # 图片字节不经队列、不经网关
    core = CORES.get(threading.get_ident())            # 进程启动时已加载常驻
    try:
        out = core.enhance(img, job["params"])
        key = r2_put(out)                              # 结果写 R2
        finish_task(job, "succeeded", output_key=key)  # 确认扣费
        fire_webhook(job)                              # 带签名头
    except Exception:
        finish_task(job, "failed", error=...)          # 返还积分（失败不扣费）
        raise RetryableOrDead(job)                     # 按 attempts 决定重试/死信
```

### 4.4 壳 C：Serverless（同一核心换壳）

- **Modal**：`@modal.app` 函数内 import `EnhanceCore`，用 `modal.CloudBucketMount`/Volume 挂权重 + Memory Snapshot 温池（30-1 §3.1）；网关可继续指向 Modal 的 web endpoint。
- **RunPod Serverless**：实现其 `handler(event)` 协议（**不是 FastAPI**）——handler 内同样调用 `EnhanceCore`；权重烘进镜像或用其 Volume 缓存（30-1 §3.1 FlashBoot）。
- 两边共用 `core/` 目录与同一 Docker 基镜像——这是 30-1 "worker 镜像平台无关（双栈容灾）"的落地方式。

### 4.5 部署与配置

```dockerfile
# Dockerfile（示意：基础镜像按实测 CUDA/驱动环境锁定）
FROM pytorch/pytorch:2.6.0-cuda12.4-cudnn9-runtime    # ⚠️ 版本按实际环境定，勿照抄
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt    # 含 fastapi==0.162.* uvicorn[standard]
COPY core/ core/
COPY gateway.py worker.py app_a.py ./
# 壳A（一体）：CMD uvicorn app_a:app --host 0.0.0.0 --port 8000 --timeout-keep-alive 65
# 壳B（worker）：CMD python worker.py
```

- **TLS/域名**：uvicorn 前置 Caddy/nginx（自动证书）；对外只暴露 443。
- **进程管理**：systemd 单元（`Restart=always`、`TimeoutStopSec=300` 让 worker 做完当前任务再退——30-1 §4.1）。
- **配置**：权重路径、Redis/R2 地址、Key 盐值全走环境变量；密钥不进镜像不进 git。

---

## 五、安全、观测与测试要点

1. **鉴权**：API Key 只存哈希 + 前缀（`sk-live-abcd…` 展示前 8 位便于客户识别）；泄露可单独吊销；webhook 回调带 HMAC 签名头。
2. **传输**：大图走 R2 预签名直传（限 Content-Type/大小/有效期），base64 通道仅调试用；网关请求体上限与 01-1 的 20MB 对齐。
3. **日志纪律（10-1）**：结构化日志只记 `task_id/租户/模型/参数/耗时/结果大小/错误`，**不落图片字节与 base64**；访问日志与任务日志分文件。
4. **观测**：Prometheus 指标（队列深度、P50/P95 任务时长、失败率、每卡显存）——直接支撑 30-1 §5 的容量与成本复盘。
5. **测试**：pytest + FastAPI `TestClient`（参数校验/幂等/失败返还语义先测）；推理核心单独做金样本回归（固定输入→输出哈希/相似度阈值，模型升级防漂移）；上线前跑 30-1 §5.5 的压测脚本。

---

## 六、常见坑清单（每条都对应上文某个设计决定）

| # | 坑 | 后果 | 对策（本文位置） |
|---|---|---|---|
| 1 | 在 async 接口里直接跑 `MODEL.enhance(...)` | 事件循环被阻塞，健康检查超时、所有并发请求卡死 | `anyio.to_thread.run_sync`（§4.2）/ 干脆走队列（§4.3） |
| 2 | 每次请求才加载模型 | 每请求冷启动 10-60s，体验与账单双输 | lifespan 加载常驻（§4.1/4.2） |
| 3 | 无并发闸（Semaphore/队列） | 多请求同时进 GPU → OOM 互相拖垮 | 每进程 Semaphore=1（§4.2）；每卡 1-2 worker（30-1 §4.2） |
| 4 | 大图走 base64 过网关 | 网关内存/带宽被吃光，超时 | R2 预签名直传（§3.1/§4.3） |
| 5 | 同步接口不设超时 | 慢任务占满连接池 | `asyncio.timeout` + 引导走异步（§4.2） |
| 6 | FastAPI 不锁版本 | 0.x minor 破坏性变更（如 0.160.0 布尔表单行为变更）静默上线 | `fastapi==0.162.*` + 升级看 changelog（§1.1） |
| 7 | 在 worker 里 `fork` 后初始化 CUDA | CUDA fork 错误/显存泄漏 | worker 直启不 fork；多进程在部署层起（§4.3） |
| 8 | 幂等缺失 | 客户重试 → 重复扣费/重复出图 | `idempotency_key` 全链路（§3.3/§4.3） |
| 9 | 失败不返还积分 | 违反对外"失败不扣费"承诺（03-5） | 预扣-确认-返还状态机（§3.3） |
| 10 | 模型版本不可追踪 | B 端复现问题无法定位（00 §5.2） | 版本头 + 请求可指定版本（§3.3） |

---

## 七、实施排期（与 30-1 阶段对齐）

| 步骤 | 内容 | 前置 |
|---|---|---|
| 1（MVP，壳 A） | `EnhanceCore` + 单机 FastAPI + 鉴权/幂等/失败返还；Fosee 站一个模型先接（替换 Nano Banana 试点，30-1 阶段一验收样板） | 授权确认（30-1 阶段 0） |
| 2（异步化，壳 B） | 拆网关+worker+Redis 队列；`/v1/tasks` 全家；接 SupPixel 主站 | MVP 稳定 |
| 3（B 端 API） | webhook、用量报表端点、模型版本指定、OpenAPI 文档定制；按 00 §5.2 交付给平台客户 | 壳 B 运行 |
| 4（弹性，壳 C） | Modal/RunPod 双壳部署，双栈容灾 | 30-1 阶段二 |

## 八、开放问题

1. 现有 supir.suppixel.ai 后端的 API 形态与本文 `/v1` 的关系（兼容迁移还是并行新版本——老客户不断链，00 §2.1"先核对现有 API"）。
2. 预扣积分的估算口径（同步按请求参数静态估；异步按实际输出像素结算、多退少补——需产品确认）。
3. webhook 签名密钥的分发方式与 B 端文档格式。
4. `EnhanceCore` 的分块（tile）参数暴露粒度：对 C 端隐藏、对 B 端开放高级参数？

## 来源

- FastAPI 现状：GitHub Releases（fastapi/fastapi，2026-12-09 一手：0.162.2/2026-11-07；0.158.1→0.162.2 时间线；FastAPI Cloud 与 agent skill 见 0.162.x 说明）；官方文档 fastapi.tiangolo.com（中文镜像 docs.fastapi.cn）
- 接口规格：01-1（模型/参数/限制/格式）；00 §5.2（B 端最小方案）、§8.1（P1 能力项）；03-5 P0-4（失败不扣费承诺）
- 架构衔接：30-1（队列/幂等/温池/显存预算/R2 直传/双栈）；10-1（日志不落图）
- 代码模式：FastAPI 官方文档（lifespan、依赖注入、安全）、anyio/uvicorn 标准用法——⚠️ 骨架未经本项目环境验证
