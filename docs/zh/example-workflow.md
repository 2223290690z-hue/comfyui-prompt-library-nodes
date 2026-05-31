# 示例工作流接线

这个仓库不包含模型文件，也不打包完整生产工作流。下面只说明这些节点应该怎样接进普通 ComfyUI 图里。

## 文生图提示词资料库流程

```text
Unified T2I Prompt Source v2
  positive -> 正向 CLIPTextEncode 的 text

Negative Prompt Source
  STRING -> 负向 CLIPTextEncode 的 text

CheckpointLoaderSimple
  MODEL -> KSampler 的 model
  CLIP -> 两个 CLIPTextEncode
  VAE -> VAEDecode

EmptyLatentImage 或 Prompt Aspect Latent Router
  LATENT -> KSampler 的 latent_image

KSampler
  LATENT -> VAEDecode

VAEDecode
  IMAGE -> SaveImage
```

## 加入比例路由

如果提示词里带有比例标签，可以使用 `Prompt Aspect Latent Router`：

```text
[portrait] explorer in an old observatory, soft window light
```

它会输出：

- 对应尺寸的 latent
- 移除比例标签后的干净提示词

把干净提示词接到 `CLIPTextEncode`。

## 加入 LoRA Switchboard

把 `LoRA Switchboard` 放在模型加载器之后、采样器之前：

```text
CheckpointLoaderSimple MODEL -> LoRA Switchboard model
CheckpointLoaderSimple CLIP  -> LoRA Switchboard clip
Unified T2I Prompt Source positive -> LoRA Switchboard positive_prompt

LoRA Switchboard model -> KSampler model
LoRA Switchboard clip  -> CLIPTextEncode clip
LoRA Switchboard positive_with_loras -> 元数据保存节点，如果你有用
```

这样 LoRA 加载和 LoRA 元数据就能保持一致。

## 分享建议

分享工作流时建议包含：

- 工作流 JSON
- 可以公开的示例资料库
- 单独写明需要哪些模型名称

不要包含：

- 私人导出资料库
- 模型文件
- LoRA 文件
- 生成图片
- 缓存文件
