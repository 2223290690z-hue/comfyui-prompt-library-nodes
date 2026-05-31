# 新手图解说明

这份文档给刚接触 ComfyUI 自定义节点的用户看。

核心目标很简单：

```text
从下拉框选择可复用提示词片段。
让节点自动组合。
把最终提示词送到 CLIPTextEncode。
```

## 最重要的理解

你可以把提示词资料库想成一盒提示词卡片。

每张卡片有：

```text
title   = 下拉框里看到的名字
content = 真正插入提示词的内容
folder  = 它属于哪个分类
```

这个节点不会单独生成图片。它只是帮你整理正向提示词，后面仍然走普通 ComfyUI 文生图流程。

## 最简单的文生图结构

```text
[提示词库节点]
        |
        v
[正向 CLIPTextEncode]
        |
        v
[KSampler]
        |
        v
[VAEDecode]
        |
        v
[SaveImage]
```

如果你已经会基础文生图，这个节点可以理解成“替代原来那个很长的正向提示词输入框”。

## 截图说明图

生成好的中文截图可以放在这里：

![提示词库主面板](../images/prompt-panel-zh.png)

![LoRA Switchboard](../images/lora-switchboard-zh.png)

![比例路由与采样路径](../images/aspect-routing-zh.png)

如果图片还没放进去，GitHub 会先显示为缺图，这是正常的。

## Unified T2I Prompt Source v2

这是最适合新手先学的主节点。

```text
+------------------------------------------------------+
| Unified T2I Prompt Source v2                         |
|                                                      |
| 1. prefix          选择整体质量/风格词               |
| 2. role_1          选择主角/主体                     |
| 3. outfit_1        选择主角穿什么                    |
| 4. picker_scene    选择背景/场景                     |
| 5. picker_pose     选择动作/姿势                     |
| 6. manual_prompt   手写临时补充                      |
| 7. prompt_preview  检查最终提示词                    |
|                                                      |
| output: positive -> CLIPTextEncode                   |
+------------------------------------------------------+
```

### 新手先动哪些？

先只动这些：

```text
prefix
role_1
outfit_1
picker_scene
picker_pose
manual_prompt
```

其他选项等流程跑通后再碰。

### 每个常用控件是什么意思？

`prefix`

整体质量或风格词。不知道选什么时，可以用：

```text
illustration quality
```

`role_1`

画面主角或主体。例如：

```text
Explorer
```

`outfit_1`

主体穿什么。不确定时保持：

```text
(first outfit)
```

`picker_scene`

选择地点或背景。选中后会自动加入 `additions`。

`picker_pose`

选择动作或姿势。选中后会自动加入 `additions`。

`manual_prompt`

写临时补充。适合放“这次试一下”的内容，不一定要存进资料库。

`prompt_preview`

出图前先看这里，它显示最终会送出去的正向提示词。

## 新手第一次使用流程

1. 添加 `Unified T2I Prompt Source v2`。
2. 把 `prefix` 设为 `illustration quality`。
3. 把 `role_1` 设为 `Explorer`。
4. `outfit_1` 保持 `(first outfit)`。
5. 选择一个 `picker_scene`。
6. 选择一个 `picker_pose`。
7. 在 `manual_prompt` 写一点临时补充。
8. 把 `positive` 接到正向 `CLIPTextEncode`。
9. 正常出图。

## 截图专用工作图

如果你要做说明图，导入：

```text
examples/workflows/beginner-screenshot-workflow.json
```

这个工作图是为了截图讲解排版的，不是生产出图用的。

## LoRA Switchboard

这个节点适合已经会用 LoRA 的用户。

新手先理解这些：

```text
+------------------------------------------------------+
| LoRA Switchboard                                     |
|                                                      |
| model 输入  <--- checkpoint model                    |
| clip 输入   <--- checkpoint clip                     |
|                                                      |
| master_enabled     所有 LoRA 总开关                  |
| lora_1_enabled     第 1 个 LoRA 是否启用             |
| lora_1_name        选择哪个 LoRA 文件                |
| strength_model     LoRA 对画面的影响强度             |
| strength_clip      LoRA 对文本理解的影响强度         |
|                                                      |
| output model -> KSampler                             |
| output clip  -> CLIPTextEncode                       |
+------------------------------------------------------+
```

刚开始只用第 1 个 LoRA 插槽就够了。

建议初始值：

```text
master_enabled: true
lora_1_enabled: true
lora_1_strength_model: 0.6
lora_1_strength_clip: 0.6
```

如果效果太重，就降低两个 strength。

如果怀疑是 LoRA 导致问题，先关掉 `master_enabled` 对比。

## Negative Prompt Source

这个节点用来生成负面提示词。

新手设置：

```text
preset: standard
negative_terms: 先留空
```

把输出接到负向 `CLIPTextEncode`。

## Prompt Aspect Latent Router

这个节点让提示词控制画面比例。

例如：

```text
[portrait] explorer in an old observatory
```

节点会生成竖图 latent，并在送给 CLIP 前移除 `[portrait]`。

新手常用标签：

```text
[portrait]
[landscape]
[square]
```

## 不知道该怎么办时

如果节点看起来太复杂：

1. 少动几个控件。
2. 先用示例资料库。
3. 一次只改一个地方。
4. 看 `prompt_preview`。
5. 出图变奇怪时，先删除最近添加的片段。

## 新手先不要碰什么

可以先忽略：

- `role_2`
- `role_3`
- `tag_name_mode`
- `separator`
- `lora_tags`
- `positive_with_loras`
- `summary`
- 高级元数据输出

这些以后有用，但第一张图跑通时不需要。
