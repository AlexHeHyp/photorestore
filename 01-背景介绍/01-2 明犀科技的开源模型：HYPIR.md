# 明犀科技开源模型：HYPIR
## (一) HYPIR 通用图像复原大模型
**官方开源地址（GitHub）**：
- [https://github.com/XPixelGroup/HYPIR](https://github.com/XPixelGroup/HYPIR)
- https://github.com/orgs/XPixelGroup/repositories

**配套公开链接（可核验）：**
- 论文（arXiv）：[https://arxiv.org/pdf/2507.20590](https://arxiv.org/pdf/2507.20590)
- 团队主页：https://xpixel.group/
- 项目主页：https://hypir.xpixel.group/
- 中科院官方报道：[http://www.cas.cn/cm/202508/t20250811\_5079404.shtml](http://www.cas.cn/cm/202508/t20250811_5079404.shtml)

**协议类型：MIT License**
- 允许**免费商用****、二次开发、修改分发**
- 只需保留原始版权声明和协议文本
- 无额外开源强制绑定，不用开源衍生作品，非常宽松友好

## （二）模型权重获取和部署
### （1）模型权重获取
- 1.**GitHub 仓库 README 官方指引**权重需从 **Hugging Face** 官方镜像下载：[https://huggingface.co/XPixelGroup/HYPIR](https://huggingface.co/XPixelGroup/HYPIR)
- 2.提供权重版本
  + HYPIR-L（大版本，效果最强，显存要求高）
  + HYPIR-S（轻量版，适合本地 PC / 推理部署）
- 3.下载方式
  + 直接网页下载权重文件
  + 用 `huggingface_hub` 命令行拉取整仓
- 4.无加密、无申请门槛、完全**公开免费下载**

### （2）模型部署环境硬性要求
**基础软件依赖：**
- Python：3.8 / 3.9 / 3.10 均可
- PyTorch：**1.13+ 或 2.0+**
- 必备库：`torchvision、opencv-python、numpy、pillow、tqdm、scipy`

**硬件显存要求（实测官方阈值）：**
- **轻量版 HYPIR-S**：
  + 推理最低：4GB 显存（1024×1024，fp16）
  + 推荐：6GB+（流畅 1024；4K 建议 10GB+）
- **标准版 HYPIR-L**：
  + 推理最低：8GB 显存（1024×1024，fp16）
  + 推荐：12GB+（稳定 1024；4K 建议 16GB+）
- HYPIR 是**轻量 + 分块推理（Tile）设计，研发团队做了显存优化**（如动态分块、特征复用、低秩分解），打破了常规模型的 “平方关系”——**它的显存增长远低于理论值**。
- **HYPIR 用了「分块推理」（Tile），显存不随分辨率线性暴涨**它会把大图（如 4K）**切成 512×512 小 Patch（开源版），1024×1024 小 Patch（商业版）**，逐块处理、融合，所以：
  + 不管是 1K、2K 还是 4K，**单块显存峰值都≈6GB（开源版）。**
  + 4K 只是**处理时间变长**，显存不翻倍。
- 开源版本就是网页上的极速版，与商业版本的权重相差很大。

### （3）开源版模型的再训练
- 1.生成一个parquet文件，同时保存图片路径和提示。例如：
```Python
import os
import polars as pl
# Recursively collect image files. For example, you can crop the LSDIR
#  dataset into 512x512 patches and place all patches in one folder.
image_dir = "/opt/data/common/data260t/LSDIR_512"
image_exts = (".jpg", ".jpeg", ".png")
image_paths = []
for root, dirs, files in os.walk(image_dir):
    for file in files:
        if file.lower().endswith(image_exts):
            image_paths.append(os.path.join(root, file))
# Create dataframe object with prompts. Here we use empty prompt for simplicity.
df = pl.from_dict({
    "image_path": image_paths,
    "prompt": [""] * len(image_paths)
})
# Save as parquet file, which will be used in the next step.
df.write_parquet("path/to/save/LSDIR_512_nulltxt.parquet")
```

- 2.在[配置/sd2\_train.yaml](https://github.com/XPixelGroup/HYPIR/blob/main/configs/sd2_train.yaml)中填写标记为TODO的值。例如：

```YAML
output_dir: /path/to/save/experiment
data_config:
  train:
    ...
    dataset:
      target: HYPIR.dataset.realesrgan.RealESRGANDataset
      params:
        file_meta:
          file_list: path/to/LSDIR_512_nulltxt.parquet
          image_path_prefix: ""
          image_path_key: image_path
          prompt_key: prompt
        ...
```

3. 开始训练
```Bash
accelerate launch train.py --config configs/sd2_train.yaml
```