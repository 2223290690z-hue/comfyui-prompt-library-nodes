# Prompt Library Schema

The prompt library is a UTF-8 JSON file containing an array of objects.

The default demo library lives at:

```text
examples/sample-library.json
```

Production exports can be placed in:

```text
exports/
```

Files named `prompts-backup-*.json` in `exports/` are loaded newest first.

## Recognized Folders

The current nodes recognize these folder/category names:

| Folder | Meaning |
| --- | --- |
| `\u89d2\u8272` | Role / character |
| `\u670d\u88c5` | Clothing |
| `\u5957\u88c5\u5206\u7c7b` | Outfit set |
| `\u5916\u89c2` | Appearance |
| `\u52a8\u4f5c\u59ff\u52bf` | Pose / action |
| `\u73af\u5883\u573a\u666f` | Scene / environment |
| `\u89c6\u89d2\u955c\u5934` | Camera / framing |
| `\u9053\u5177\u7269\u4ef6` | Prop / object |
| `\u6253\u5149` | Lighting |
| `\u8d1f\u9762\u8bcd`, `\u8d1f\u9762`, `negative`, `Negative` | Negative prompt terms |

The escaped names above are normal JSON Unicode escapes. They render as Chinese category names when loaded.

## Item Fields

`id`

Stable identifier. Optional but recommended.

`title`

Human-readable name shown in node dropdowns.

`content`

Prompt text inserted when the item is selected.

`folder`

Category name used for dropdown grouping.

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
  "folder": "\u89d2\u8272",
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

