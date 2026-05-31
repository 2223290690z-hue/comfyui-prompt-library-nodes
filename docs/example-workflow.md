# Example Workflow

This repository does not ship model files or full production workflow bundles. The example below describes how to wire the nodes into a normal ComfyUI graph.

## Text-To-Image Prompt Library Flow

```text
Unified T2I Prompt Source v2
  positive -> CLIPTextEncode positive text

Negative Prompt Source
  STRING -> CLIPTextEncode negative text

CheckpointLoaderSimple
  MODEL -> KSampler model
  CLIP -> both CLIPTextEncode nodes
  VAE -> VAEDecode

EmptyLatentImage or Prompt Aspect Latent Router
  LATENT -> KSampler latent_image

KSampler
  LATENT -> VAEDecode

VAEDecode
  IMAGE -> SaveImage
```

## With Aspect Routing

Use `Prompt Aspect Latent Router` when the prompt source or manual prompt includes aspect tags:

```text
[portrait] explorer in an old observatory, soft window light
```

The router returns:

- a matching latent
- the cleaned prompt string

Connect the cleaned prompt string to `CLIPTextEncode`.

## With LoRA Switchboard

Place `LoRA Switchboard` after the checkpoint loader and before the sampler:

```text
CheckpointLoaderSimple MODEL -> LoRA Switchboard model
CheckpointLoaderSimple CLIP  -> LoRA Switchboard clip
Unified T2I Prompt Source positive -> LoRA Switchboard positive_prompt

LoRA Switchboard model -> KSampler model
LoRA Switchboard clip  -> CLIPTextEncode clip
LoRA Switchboard positive_with_loras -> metadata saver, if used
```

The switchboard lets a workflow keep LoRA loading and metadata tags together.

## Sharing Guidance

When sharing workflows:

- include the workflow JSON
- include a public-safe sample library
- document required model names separately
- do not include private exports, model files, generated outputs, or caches

