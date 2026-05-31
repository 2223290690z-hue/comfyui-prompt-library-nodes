# 安装与使用指南

这份文档说明怎么安装节点、加载示例资料库，以及搭一个最基础的 ComfyUI 文生图工作流。

## 1. 安装

把仓库克隆到 ComfyUI 的 `custom_nodes` 文件夹：

```powershell
cd ComfyUI\custom_nodes
git clone https://github.com/2223290690z-hue/comfyui-prompt-library-nodes.git
```

然后重启 ComfyUI。

如果安装成功，右键搜索节点时应该能看到：

- `Unified T2I Prompt Source v2`
- `LoRA Switchboard`
- `Negative Prompt Source`
- `Prompt Aspect Latent Router`

每个按钮、输入框、输出口的详细解释见 [节点逐项说明](node-reference.md)。

## 2. 先用示例资料库

仓库自带一个可以公开分享的示例资料库：

```text
examples/sample-library.json
```

第一次使用不需要额外设置。只要 `exports/` 里没有你自己的导出文件，节点会自动加载这个示例资料库。

## 3. 使用自己的资料库

如果你有自己的提示词资料库，在仓库根目录创建：

```text
exports/
```

然后把导出的 JSON 放进去，文件名类似：

```text
exports/prompts-backup-2026-05-31-1200.json
```

节点会自动读取最新的 `prompts-backup-*.json`。

`exports/` 默认不会被 Git 提交，这样可以减少把私人提示词资料库公开出去的风险。

## 4. 最基础的文生图接法

搭一个普通 ComfyUI 文生图流程：

1. 添加模型加载器。
2. 添加 `Unified T2I Prompt Source v2`。
3. 把它的 `positive` 输出接到正向 `CLIPTextEncode`。
4. 添加 `Negative Prompt Source`。
5. 把它的输出接到负向 `CLIPTextEncode`。
6. 后面继续接采样器、解码和保存图片节点。

主提示词节点可以选择：

- 风格/质量前缀
- 最多三个角色
- 每个角色的服装
- 外观
- 姿势
- 场景
- 镜头
- 道具
- 额外服装
- 打光
- 手写补充提示词

## 5. 比例标签

`Prompt Aspect Latent Router` 可以从提示词里读取比例标签，并生成对应尺寸的 latent。

支持的标签：

| 标签 | 尺寸 |
| --- | --- |
| `[story]` | 768 x 1344 |
| `[portrait]` | 832 x 1216 |
| `[square]` | 1024 x 1024 |
| `[banner]` | 1536 x 640 |
| `[landscape]` | 1216 x 832 |

示例：

```text
[portrait] explorer standing in an old observatory
```

节点会生成竖图 latent，并在输出提示词时移除 `[portrait]`。

## 6. LoRA Switchboard

`LoRA Switchboard` 可以在一个节点里管理最多 12 个 LoRA。

常用输入：

- `model`
- `clip`
- `positive_prompt`

常用输出：

- 修改后的 `model`
- 修改后的 `clip`
- `lora_tags`
- `positive_with_loras`
- `summary`

这些信息输出适合保存到图片元数据里，方便以后复现。

## 7. 安全提醒

不要公开提交：

- 私人提示词资料库
- 模型文件
- LoRA 文件
- 生成图片
- Civitai 缓存
- 本地 SQLite 数据库
- API key、token、cookie

如果要分享仓库，用示例资料库做公开模板。自己的生产资料库请先检查干净再考虑公开。

## 8. 常见问题

### 搜不到节点

重启 ComfyUI，并确认仓库位置是：

```text
ComfyUI/custom_nodes/comfyui-prompt-library-nodes
```

### 下拉框是空的

先确认资料库是合法 JSON。第一次建议先用 `examples/sample-library.json` 测试。

### 没有加载我的私人资料库

确认文件在 `exports/` 里，并且文件名类似：

```text
prompts-backup-*.json
```

### LoRA 下拉框缺少选项

LoRA 名称来自 ComfyUI 自己识别到的 LoRA 文件。请确认 LoRA 文件放在 ComfyUI 能识别的 LoRA 文件夹里。
