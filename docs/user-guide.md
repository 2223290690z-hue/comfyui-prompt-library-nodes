# User Guide

This guide explains how to install the nodes, load the demo library, and build a basic ComfyUI workflow.

## 1. Install

Clone the repository into ComfyUI's `custom_nodes` directory:

```powershell
cd ComfyUI\custom_nodes
git clone https://github.com/2223290690z-hue/comfyui-prompt-library-nodes.git
```

Restart ComfyUI after cloning.

If installation worked, the node search menu will include:

- `Unified T2I Prompt Source v2`
- `LoRA Switchboard`
- `Negative Prompt Source`
- `Prompt Aspect Latent Router`

For a detailed explanation of every widget, helper button, and output, see [Node Reference](node-reference.md).

## 2. Start With The Demo Library

The repository ships with a public-safe demo library:

```text
examples/sample-library.json
```

No setup is required for the demo. The prompt source node loads it automatically when no export exists in `exports/`.

## 3. Use Your Own Library

Create an `exports` directory in the repository root if it does not already exist.

Put your private prompt-library export there using a filename like:

```text
exports/prompts-backup-2026-05-31-1200.json
```

The newest `prompts-backup-*.json` file is used automatically.

Private exports under `exports/` are ignored by Git by default. This helps avoid accidentally publishing a personal prompt library.

## 4. Basic Text-To-Image Workflow

Create a normal ComfyUI text-to-image workflow:

1. Add a checkpoint loader.
2. Add `Unified T2I Prompt Source v2`.
3. Connect its `positive` output to `CLIPTextEncode`.
4. Add `Negative Prompt Source`.
5. Connect its output to the negative `CLIPTextEncode`.
6. Continue into your sampler and image decode nodes as usual.

The source node lets you select:

- quality prefix
- up to three roles
- outfit for each role
- appearance
- pose
- scene
- camera
- prop
- clothing
- lighting
- manual prompt additions

## 5. Aspect Tags

`Prompt Aspect Latent Router` reads aspect tags from prompt text and creates a matching latent.

Supported tags:

| Tag | Size |
| --- | --- |
| `[story]` | 768 x 1344 |
| `[portrait]` | 832 x 1216 |
| `[square]` | 1024 x 1024 |
| `[banner]` | 1536 x 640 |
| `[landscape]` | 1216 x 832 |

Example prompt:

```text
[portrait] explorer standing in an old observatory
```

The node removes `[portrait]` from the prompt output and returns a portrait-sized latent.

## 6. LoRA Switchboard

`LoRA Switchboard` applies up to twelve LoRAs from one compact node.

Inputs:

- `model`
- `clip`
- `positive_prompt`
- `master_enabled`
- `tag_name_mode`
- `separator`
- `lora_N_enabled`
- `lora_N_name`
- `lora_N_strength_model`
- `lora_N_strength_clip`

Outputs:

- updated `model`
- updated `clip`
- `lora_tags`
- `positive_with_loras`
- `summary`

The metadata outputs are useful when saving images with generation metadata.

## 7. Safety Notes

Do not publish:

- private prompt libraries
- model files
- LoRA files
- generated images
- Civitai caches
- local SQLite databases
- API keys or tokens

Use the demo library as a public template and keep production exports private unless you have reviewed every entry.

## 8. Troubleshooting

### Nodes Do Not Appear

Restart ComfyUI. Confirm the repository is directly inside:

```text
ComfyUI/custom_nodes/comfyui-prompt-library-nodes
```

### Dropdowns Are Empty

Check that your library is valid JSON. Start with `examples/sample-library.json` first.

### My Private Library Was Not Loaded

Confirm the file is in `exports/` and named like:

```text
prompts-backup-*.json
```

### I See Missing LoRA Choices

LoRA names come from ComfyUI's model folder registry. Confirm your LoRA files are in a ComfyUI-recognized LoRA folder.
