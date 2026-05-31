# 用 AI 辅助整理提示词入库

这份文档说明怎么把自己的提示词想法整理成提示词资料库 JSON。

只把你有权保存、改写或公开的材料交给 AI。不要把私人资料、API key、付费提示词包、版权角色设定、别人的私有作品发给 AI，除非你有明确许可。

## 目标

不要把所有提示词堆在一个长文本里，而是拆成小的可复用 JSON 条目：

- 角色
- 服装
- 外观
- 姿势
- 场景
- 镜头
- 道具
- 打光
- 负面提示词

ComfyUI 节点会在工作流里组合这些条目。

## 最小条目格式

普通条目：

```json
{
  "id": "scene-old-observatory",
  "title": "Old Observatory",
  "content": "old mountain observatory, brass telescope, shelves of journals, cloudy evening sky",
  "folder": "环境场景",
  "pinned": true,
  "tags": ["scene", "demo"]
}
```

带套装的角色：

```json
{
  "id": "role-explorer",
  "title": "Explorer",
  "content": "adult explorer, practical travel jacket, canvas backpack, calm confident expression",
  "folder": "角色",
  "pinned": true,
  "tags": ["character", "demo"],
  "outfits": [
    {
      "name": "Field Gear",
      "content": "weathered field jacket, utility belt, hiking boots",
      "pinned": true
    }
  ]
}
```

## 分类名

| 分类 | 用途 |
| --- | --- |
| `角色` | 角色/主体 |
| `服装` | 服装 |
| `套装分类` | 套装 |
| `外观` | 外观 |
| `动作姿势` | 姿势/动作 |
| `环境场景` | 场景/环境 |
| `视角镜头` | 镜头/构图 |
| `道具物件` | 道具/物品 |
| `打光` | 光线 |
| `负面词` | 负面提示词 |

## AI Prompt：把笔记转成资料库条目

把你自己的笔记粘到这个 prompt 后面：

```text
请把下面的提示词笔记整理成 ComfyUI prompt library 使用的 JSON 数组。

规则：
- 只输出合法 JSON，不要输出解释。
- 使用字段：id, title, content, folder, pinned, tags。
- id 使用简短稳定的 kebab-case。
- content 保持简洁，用英文逗号分隔提示词片段。
- 不要编造版权角色名、私人数据或模型下载链接。
- folder 只能使用这些中文分类：
  角色
  服装
  套装分类
  外观
  动作姿势
  环境场景
  视角镜头
  道具物件
  打光
  负面词

笔记：
在这里粘贴你的笔记
```

## AI Prompt：清理已有条目

已经有 JSON 后，可以用这个 prompt 检查：

```text
请检查这份 ComfyUI prompt-library JSON。

任务：
- 保持输出为合法 JSON。
- 删除重复条目。
- 尽量保持已有 id 不变。
- 让 title 更适合人类阅读。
- content 保持简洁，用英文逗号分隔。
- 标记可能包含私人数据、版权角色名、露骨内容、模型文件、URL、API key、token 或本机绝对路径的条目。
- 不要新增模型名称或私人细节。

JSON：
在这里粘贴 JSON
```

## 导入步骤

1. 把 JSON 数组保存为：

```text
exports/prompts-backup-YYYY-MM-DD-HHMM.json
```

2. 重启 ComfyUI，或刷新节点定义。
3. 添加 `Unified T2I Prompt Source v2`。
4. 检查新条目是否出现在下拉框里。

## 分享前检查

提交或分享前确认：

- 生产资料库放在 `exports/`，不要提交
- 不公开付费或私人提示词包
- 不公开生成图或参考图
- 不公开模型、LoRA 或 Civitai 缓存
- 搜索本机路径，例如 `D:/...` 或 `C:/...`
- 搜索 API key、token、cookie
