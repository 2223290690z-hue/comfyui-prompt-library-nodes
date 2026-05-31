# Prompt Library Schema

The prompt library is a UTF-8 JSON file containing an array of objects.

## Item Fields

`id`

Stable identifier. Optional but recommended.

`title`

Human-readable name shown in node dropdowns.

`content`

Prompt text inserted when the item is selected.

`folder`

Category name. The current nodes recognize these categories:

- `角色`
- `服装`
- `套装分类`
- `外观`
- `动作姿势`
- `环境场景`
- `视角镜头`
- `道具物件`
- `打光`
- `负面词`
- `负面`
- `negative`
- `Negative`

`pinned`

Boolean. Pinned items are sorted before unpinned items.

`tags`

Array of strings for search and grouping.

`outfits`

Optional array on role items. Each outfit has:

- `name`
- `content`
- `pinned`

## Example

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

