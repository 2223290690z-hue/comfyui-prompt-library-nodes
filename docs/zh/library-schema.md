# 提示词资料库格式

提示词资料库是一个 UTF-8 JSON 文件，内容是对象数组。

默认示例资料库位置：

```text
examples/sample-library.json
```

自己的生产资料库可以放在：

```text
exports/
```

`exports/` 里最新的 `prompts-backup-*.json` 会被优先加载。

## 支持的分类名

当前节点识别这些 `folder` 分类：

| 分类 | 用途 |
| --- | --- |
| `角色` | 角色/主体 |
| `服装` | 单独服装描述 |
| `套装分类` | 角色套装 |
| `外观` | 外观/表情/视觉特征 |
| `动作姿势` | 动作/姿势 |
| `环境场景` | 场景/环境 |
| `视角镜头` | 镜头/构图 |
| `道具物件` | 道具/物品 |
| `打光` | 光线 |
| `负面词`, `负面`, `negative`, `Negative` | 负面提示词 |

JSON 里也可以使用 Unicode 转义写法，例如 `\u89d2\u8272`，加载后就是 `角色`。

## 条目字段

`id`

稳定 ID。可选，但推荐写。

`title`

显示在下拉框里的名称。

`content`

选中该条目后真正插入提示词的内容。

`folder`

分类名，用来决定这个条目出现在哪个下拉框里。

`pinned`

布尔值。置顶条目会排在前面。

`tags`

字符串数组，用于搜索和分组。

`outfits`

角色条目上可选的套装数组。每个套装包含：

- `name`
- `content`
- `pinned`

## 示例

```json
{
  "id": "role-explorer",
  "title": "Explorer",
  "content": "adult explorer, practical travel jacket, canvas backpack",
  "folder": "角色",
  "pinned": true,
  "tags": ["demo", "character"],
  "outfits": [
    {
      "name": "Field Gear",
      "content": "weathered field jacket, utility belt, hiking boots",
      "pinned": true
    }
  ]
}
```
