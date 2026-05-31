# Beginner Visual Guide

This page is for users who are new to ComfyUI custom nodes.

The goal is simple:

```text
Pick reusable prompt pieces from dropdowns.
Let the node combine them.
Send the final prompt to CLIPTextEncode.
```

## The Most Important Idea

Think of the prompt library as a box of reusable prompt cards.

Each card has:

```text
title   = the name you see in a dropdown
content = the prompt words that get inserted
folder  = which dropdown group it belongs to
```

The node does not magically make images by itself. It only prepares prompt text for the normal ComfyUI workflow.

## Simple Text-To-Image Setup

Use this shape:

```text
[Prompt Library Node]
        |
        v
[CLIPTextEncode positive]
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

If you already know a basic ComfyUI text-to-image workflow, this node replaces the big positive prompt text box.

## Screenshot Walkthroughs

![Prompt Library Panel](images/prompt-panel-en.png)

![LoRA Switchboard](images/lora-switchboard-en.png)

![Aspect Routing And Sampling Path](images/aspect-routing-en.png)

## Unified T2I Prompt Source v2

This is the main beginner node.

```text
+------------------------------------------------------+
| Unified T2I Prompt Source v2                         |
|                                                      |
| 1. prefix          choose general quality words      |
| 2. role_1          choose the main subject           |
| 3. outfit_1        choose what role_1 wears          |
| 4. picker_scene    choose a background/place         |
| 5. picker_pose     choose what the subject is doing  |
| 6. manual_prompt   type extra one-time details       |
| 7. prompt_preview  check the final prompt            |
|                                                      |
| output: positive -> CLIPTextEncode                   |
+------------------------------------------------------+
```

### What Should A Beginner Touch First?

Start with only these:

```text
prefix
role_1
outfit_1
picker_scene
picker_pose
manual_prompt
```

Ignore the rest until the workflow is working.

### What Each Beginner Control Means

`prefix`

General quality/style words. If you do not know what to pick, use:

```text
illustration quality
```

`role_1`

The main subject. Example:

```text
Explorer
```

`outfit_1`

What the subject wears. If unsure, keep:

```text
(first outfit)
```

`picker_scene`

Pick a place/background. After you choose one, it is added into `additions`.

`picker_pose`

Pick an action or pose. After you choose one, it is added into `additions`.

`manual_prompt`

Type anything temporary here. Use this when you are testing an idea and do not want to save it into the library yet.

`prompt_preview`

Read this before generating. It shows what prompt will actually be sent out.

## Beginner Workflow Example

1. Add `Unified T2I Prompt Source v2`.
2. Set `prefix` to `illustration quality`.
3. Set `role_1` to `Explorer`.
4. Keep `outfit_1` as `(first outfit)`.
5. Pick one `picker_scene`.
6. Pick one `picker_pose`.
7. Type a small extra detail in `manual_prompt`.
8. Connect `positive` to positive `CLIPTextEncode`.
9. Generate normally.

For screenshots or visual tutorials, import:

```text
examples/workflows/beginner-screenshot-workflow.json
```

That workflow is laid out like a teaching map. It is easier to screenshot than a normal production workflow.

## LoRA Switchboard

This node is for users who already use LoRAs.

Beginner version:

```text
+------------------------------------------------------+
| LoRA Switchboard                                     |
|                                                      |
| model input  <--- checkpoint model                   |
| clip input   <--- checkpoint clip                    |
|                                                      |
| master_enabled     all LoRAs on/off                  |
| lora_1_enabled     use slot 1 or not                 |
| lora_1_name        which LoRA file                   |
| strength_model     how strong the LoRA affects image |
| strength_clip      how strong it affects text        |
|                                                      |
| output model -> KSampler                             |
| output clip  -> CLIPTextEncode                       |
+------------------------------------------------------+
```

If you are new, use only slot 1 first.

### Safe Beginner Settings

```text
master_enabled: true
lora_1_enabled: true
lora_1_strength_model: 0.6
lora_1_strength_clip: 0.6
```

If the result is too strong, lower both strengths.

If something looks broken, turn `master_enabled` off and compare.

## Negative Prompt Source

This node creates the negative prompt.

Beginner settings:

```text
preset: standard
negative_terms: leave empty at first
```

Connect its output to the negative `CLIPTextEncode`.

## Prompt Aspect Latent Router

This node lets the prompt decide image size.

Example:

```text
[portrait] explorer in an old observatory
```

The node makes a portrait latent and removes `[portrait]` from the prompt before CLIP sees it.

Beginner tags:

```text
[portrait]
[landscape]
[square]
```

## What To Do When Confused

If a node feels overwhelming:

1. Use fewer controls.
2. Start with the demo library.
3. Change one thing at a time.
4. Read `prompt_preview`.
5. If output becomes strange, remove recent additions.

## What Not To Touch At First

Beginners can ignore:

- `role_2`
- `role_3`
- `tag_name_mode`
- `separator`
- `lora_tags`
- `positive_with_loras`
- `summary`
- advanced metadata outputs

They are useful later, but not required for the first working image.
