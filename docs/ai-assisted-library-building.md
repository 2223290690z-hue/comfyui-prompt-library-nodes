# AI-Assisted Library Building

This guide shows a simple way to use an AI assistant to turn your own prompt ideas into entries for the prompt library.

Use this only with material you are allowed to store, remix, or publish. Do not paste private data, API keys, paid prompt packs, copyrighted character sheets, or other people's private work into an AI system unless you have permission.

## Goal

Instead of keeping prompt fragments in one long text file, collect them as small reusable JSON entries:

- roles
- outfits
- appearance notes
- poses
- scenes
- camera directions
- props
- lighting notes
- negative prompt terms

The nodes can then compose these entries inside ComfyUI.

## Minimal Entry Format

Each library entry should look like this:

```json
{
  "id": "scene-old-observatory",
  "title": "Old Observatory",
  "content": "old mountain observatory, brass telescope, shelves of journals, cloudy evening sky",
  "folder": "\u73af\u5883\u573a\u666f",
  "pinned": true,
  "tags": ["scene", "demo"]
}
```

For a role with outfits:

```json
{
  "id": "role-explorer",
  "title": "Explorer",
  "content": "adult explorer, practical travel jacket, canvas backpack, calm confident expression",
  "folder": "\u89d2\u8272",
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

## Folder Names

Use these folder values:

| Folder | Use for |
| --- | --- |
| `\u89d2\u8272` | Roles / characters |
| `\u670d\u88c5` | Clothing |
| `\u5957\u88c5\u5206\u7c7b` | Outfit sets |
| `\u5916\u89c2` | Appearance |
| `\u52a8\u4f5c\u59ff\u52bf` | Pose / action |
| `\u73af\u5883\u573a\u666f` | Scene / environment |
| `\u89c6\u89d2\u955c\u5934` | Camera / framing |
| `\u9053\u5177\u7269\u4ef6` | Props / objects |
| `\u6253\u5149` | Lighting |
| `\u8d1f\u9762\u8bcd` | Negative prompt terms |

## AI Prompt: Convert Notes To Library Entries

Copy your own notes into this prompt:

```text
Convert the following prompt notes into a JSON array for a ComfyUI prompt library.

Rules:
- Output valid JSON only.
- Use the fields: id, title, content, folder, pinned, tags.
- Use short stable kebab-case ids.
- Keep content as concise comma-separated prompt fragments.
- Do not invent copyrighted character names, private personal data, or model download links.
- Use Unicode-escaped folder names from this mapping:
  Role: "\u89d2\u8272"
  Clothing: "\u670d\u88c5"
  Outfit set: "\u5957\u88c5\u5206\u7c7b"
  Appearance: "\u5916\u89c2"
  Pose: "\u52a8\u4f5c\u59ff\u52bf"
  Scene: "\u73af\u5883\u573a\u666f"
  Camera: "\u89c6\u89d2\u955c\u5934"
  Prop: "\u9053\u5177\u7269\u4ef6"
  Lighting: "\u6253\u5149"
  Negative: "\u8d1f\u9762\u8bcd"

Notes:
PASTE YOUR NOTES HERE
```

## AI Prompt: Clean Existing Entries

Use this after you already have JSON entries:

```text
Review this ComfyUI prompt-library JSON.

Tasks:
- Keep valid JSON.
- Remove duplicate entries.
- Keep ids stable where possible.
- Make titles human-readable.
- Keep content concise and comma-separated.
- Flag entries that may contain private data, copyrighted character names, explicit content, model files, URLs, API keys, tokens, or local absolute paths.
- Do not add new model names or private details.

JSON:
PASTE JSON HERE
```

## Import Steps

1. Save the JSON array as:

```text
exports/prompts-backup-YYYY-MM-DD-HHMM.json
```

2. Restart ComfyUI or refresh the node definitions if needed.
3. Add `Unified T2I Prompt Source v2`.
4. Check that your new entries appear in dropdowns.

## Safety Checklist

Before committing or sharing:

- keep production exports in `exports/`, which is ignored by Git
- do not publish paid or private prompt packs
- do not publish generated images or reference images
- do not publish model files, LoRA files, or Civitai caches
- scan for local paths such as `D:/...` or `C:/...`
- scan for API keys, tokens, and cookies

