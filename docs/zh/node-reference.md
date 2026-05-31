# 节点逐项说明

这页解释每个节点、输入控件、辅助按钮和输出口的作用。

## 怎么看 ComfyUI 节点

一个 ComfyUI 节点通常包含：

- 左侧输入口
- 右侧输出口
- 节点内部的控件
- 可选的前端辅助按钮或下拉框

这个项目把“选提示词片段”的工作放在控件和 JSON 资料库里，最后输出普通 ComfyUI 能使用的字符串、模型、CLIP 和 latent。

## 快速节点地图

### Unified T2I Prompt Source v2

```text
+--------------------------------------------------+
| Unified T2I Prompt Source v2                     |
|                                                  |
| [prefix]          质量/风格预设                  |
| [role_1]          主体                           |
| [outfit_1]        role_1 的服装                  |
| [role_2/3]        可选额外主体                   |
| [picker_*]        点击添加资料库片段             |
| [additions]       可编辑的已选片段               |
| [manual_prompt]   一次性手写补充                 |
| [preview boxes]   只读预览/调试输出              |
|                                                  |
| outputs: positive, library_path                  |
+--------------------------------------------------+
```

### LoRA Switchboard

```text
MODEL ----\
          +--> [LoRA Switchboard] --> 修改后的 MODEL
CLIP  ----/                         --> 修改后的 CLIP

可选 positive prompt -------------> 元数据输出

内部：
  master_enabled          启用/关闭所有 LoRA
  tag_name_mode           元数据路径格式
  lora_N_enabled          第 N 个插槽开关
  lora_N_name             第 N 个 LoRA
  lora_N_strength_model   模型强度
  lora_N_strength_clip    CLIP 强度
```

### Prompt Aspect Latent Router

```text
"[portrait] prompt text"
       |
       v
Prompt Aspect Latent Router
       |
       +--> LATENT 832 x 1216
       +--> "prompt text"
```

## Unified T2I Prompt Source v2

从 JSON 资料库组合正向提示词。

### 思路

```text
质量/风格预设
  + 选择的角色
  + 选择的服装
  + 选择的外观 / 姿势 / 场景 / 镜头 / 道具 / 服装 / 打光
  + 手写补充
  -> 正向提示词
```

### 常用控件

| 控件 | 作用 | 常用场景 |
| --- | --- | --- |
| `prefix` | 添加质量或风格预设。 | 普通插画可用 `illustration quality`，写实可用类似 photo 的预设。 |
| `role_1` | 第一个角色/主体。 | 画面的主角。 |
| `outfit_1` | `role_1` 的服装。 | 不确定时用 `(first outfit)`。 |
| `role_2` | 第二个角色。 | 双人画面。 |
| `outfit_2` | 第二个角色的服装。 | 让第二个主体的服装独立。 |
| `role_3` | 第三个角色。 | 小群像。 |
| `outfit_3` | 第三个角色的服装。 | 让第三个主体的服装独立。 |
| `picker_appearance` | 添加外观片段。 | 表情、气质、视觉特征。 |
| `picker_pose` | 添加动作/姿势。 | 快速试不同姿势。 |
| `picker_scene` | 添加场景/环境。 | 换地点但保留角色。 |
| `picker_camera` | 添加镜头/构图。 | 中景、特写、低角度、广角等。 |
| `picker_prop` | 添加道具。 | 给角色加物品。 |
| `picker_clothing` | 添加额外服装。 | 角色套装之外的服装细节。 |
| `picker_lighting` | 添加打光。 | 快速换光线。 |
| `additions` | 已添加片段，可手动编辑。 | 一行一个片段，方便微调。 |
| `manual_prompt` | 自由输入提示词。 | 临时细节，不一定要入库。 |
| `selected_terms_preview` | 只读，显示已选资料库项。 | 调试节点到底选了什么。 |
| `prompt_preview` | 只读，显示最终正向提示词和资料库路径。 | 出图前检查。 |
| `seed` | 随机选择时用于复现。 | 复现随机资料库选择。 |

### 前端辅助

| 辅助功能 | 作用 | 常用场景 |
| --- | --- | --- |
| `remove_term_picker` | 从当前提示词里选择一个片段并加入移除命令。 | 不重写整段提示词，只删一个不想要的词。 |
| 选择器自动重置 | 选中一个 picker 项后回到占位项。 | 连续添加多个片段。 |
| 服装优先排序 | 服装下拉框优先显示当前角色相关服装。 | 不用在无关服装里翻找。 |
| 实时预览刷新 | 控件变化时预览框更新。 | 把节点当作提示词组合面板使用。 |

### 输出

| 输出 | 内容 | 接到哪里 |
| --- | --- | --- |
| `positive` | 最终正向提示词字符串。 | 正向 `CLIPTextEncode` 的 text。 |
| `library_path` | 当前加载的 JSON 资料库路径。 | 元数据保存、调试说明，或者不接。 |

## LoRA Switchboard

集中启用最多 12 个 LoRA，并输出对应元数据。

### 输入

| 输入 | 作用 | 常用接法 |
| --- | --- | --- |
| `model` | 基础模型对象。 | 接模型加载器。 |
| `clip` | 基础 CLIP 对象。 | 接模型加载器。 |
| `positive_prompt` | 可选正向提示词。 | 如果想生成带 LoRA 标签的元数据，可以接主提示词节点。 |

### 控件

| 控件 | 作用 | 常用场景 |
| --- | --- | --- |
| `master_enabled` | 总开关。 | 对比开 LoRA 和关 LoRA 的效果。 |
| `tag_name_mode` | 控制 LoRA 标签怎么写。 | 多数情况下保持 `relative_with_ext`。 |
| `separator` | LoRA 标签之间的分隔符。 | 通常保持 `, `。 |
| `lora_N_enabled` | 第 N 个 LoRA 是否启用。 | 临时开关，不用删选择。 |
| `lora_N_name` | 第 N 个 LoRA 文件。 | 选择 ComfyUI 能识别到的 LoRA。 |
| `lora_N_strength_model` | 图像效果强度。 | 主要控制画面变化。 |
| `lora_N_strength_clip` | 文本条件强度。 | 通常和 model strength 接近。 |

### 辅助按钮

| 按钮 | 作用 | 常用场景 |
| --- | --- | --- |
| `Enable Next LoRA Slot` | 自动启用下一个关闭的 LoRA 插槽。 | 不用滚动查找下一个空槽。 |

### 输出

| 输出 | 内容 | 接到哪里 |
| --- | --- | --- |
| `model` | 被 LoRA 修改后的模型。 | `KSampler` 的 model。 |
| `clip` | 被 LoRA 修改后的 CLIP。 | `CLIPTextEncode` 的 clip。 |
| `lora_tags` | 当前启用 LoRA 的元数据标签。 | 图片元数据保存或调试。 |
| `positive_with_loras` | LoRA 标签加正向提示词。 | 需要完整提示词元数据的保存节点。 |
| `summary` | 人类可读的启用/跳过总结。 | 调试说明或元数据字段。 |

## Negative Prompt Source

生成可复用的负面提示词。

| 控件 | 作用 | 常用场景 |
| --- | --- | --- |
| `preset` | 选择内置负面预设。 | `standard` 适合基础清理，`none` 适合完全手写。 |
| `negative_terms` | 额外负面词。 | 加项目特有的不想要内容。 |

输出 `STRING` 接到负向 `CLIPTextEncode`。

## Prompt Aspect Latent Router

从提示词里的比例标签创建 latent 尺寸。

| 控件 | 作用 | 常用场景 |
| --- | --- | --- |
| `string` | 可能包含比例标签的提示词。 | 例如 `[portrait] explorer in an observatory`。 |
| `default_aspect` | 没有标签时使用的比例。 | 用你最常生成的比例。 |
| `batch_size` | 一次生成几张。 | 和采样器批次数一致。 |

支持标签：

| 标签 | 尺寸 |
| --- | --- |
| `[story]` | 768 x 1344 |
| `[portrait]` | 832 x 1216 |
| `[square]` | 1024 x 1024 |
| `[banner]` | 1536 x 640 |
| `[landscape]` | 1216 x 832 |

输出：

| 输出 | 内容 | 接到哪里 |
| --- | --- | --- |
| `LATENT` | 对应尺寸的空 latent。 | `KSampler` 的 latent input。 |
| `STRING` | 移除比例标签后的提示词。 | 正向 `CLIPTextEncode` 的 text。 |
