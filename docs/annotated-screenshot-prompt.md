# Annotated Screenshot Prompt

Use this workflow to create beginner-friendly visual documentation.

Important: use a real ComfyUI screenshot as the base image. Do not ask an image model to invent the UI from scratch, because it may hallucinate buttons, labels, or wiring.

## Recommended Workflow

1. Open ComfyUI.
2. Import `examples/workflows/beginner-screenshot-workflow.json`.
3. Zoom into the node or group you want to explain.
4. Take a screenshot.
5. Use the screenshot as the reference image.
6. Ask the image model to add numbered callouts only.
7. Keep detailed explanations in Markdown below the image.

The screenshot workflow is arranged for teaching. It uses placeholder values and safe demo labels, so it is meant for documentation images instead of direct production rendering.

## Prompt: Unified T2I Prompt Source v2

Use with a real screenshot of the node.

```text
You are annotating a real ComfyUI custom node screenshot for absolute beginners.

Do not change the UI layout, node text, sockets, or widgets.
Do not invent new buttons.
Do not rewrite small UI text.

Add clear numbered callouts with arrows:

1. prefix - choose a general quality preset.
2. role_1 - choose the main subject.
3. outfit_1 - choose what the main subject wears.
4. picker_scene - add a place or background.
5. picker_pose - add an action or pose.
6. additions - selected reusable snippets appear here.
7. manual_prompt - type one-time details here.
8. prompt_preview - check the final prompt before generating.
9. positive output - connect this to the positive CLIPTextEncode text input.

Style:
- clean tutorial annotation
- high contrast labels
- large readable numbers
- simple arrows
- no decorative background
- preserve the original screenshot
```

## Prompt: LoRA Switchboard

Use with a real screenshot of the node.

```text
You are annotating a real ComfyUI LoRA Switchboard node screenshot for absolute beginners.

Do not change the UI layout, node text, sockets, or widgets.
Do not invent new controls.

Add clear numbered callouts with arrows:

1. model input - connect the model from the checkpoint loader.
2. clip input - connect the CLIP from the checkpoint loader.
3. master_enabled - turn all LoRAs on or off.
4. lora_1_enabled - enable the first LoRA slot.
5. lora_1_name - choose the LoRA file.
6. strength_model - controls visual effect strength.
7. strength_clip - controls text conditioning strength.
8. Enable Next LoRA Slot - quickly turns on the next slot.
9. model output - connect to KSampler model.
10. clip output - connect to CLIPTextEncode clip.

Style:
- beginner tutorial overlay
- high contrast labels
- large readable numbers
- simple arrows
- preserve the screenshot
```

## Prompt: Negative Prompt Source

```text
Annotate this real ComfyUI Negative Prompt Source node screenshot for beginners.

Do not change the original UI.

Add numbered callouts:

1. preset - choose standard cleanup or none.
2. negative_terms - add extra unwanted traits.
3. STRING output - connect to negative CLIPTextEncode.

Use large readable labels and simple arrows.
```

## Prompt: Prompt Aspect Latent Router

```text
Annotate this real ComfyUI Prompt Aspect Latent Router node screenshot for beginners.

Do not change the original UI.

Add numbered callouts:

1. string - prompt text with optional aspect tag like [portrait].
2. default_aspect - size to use when no tag is found.
3. batch_size - number of images in the batch.
4. LATENT output - connect to KSampler latent_image.
5. STRING output - cleaned prompt without the aspect tag.

Use large readable labels and simple arrows.
```

## Why Numbered Callouts Work Better Than Long Labels

Small UI text is hard for image models to render accurately. Numbered callouts are safer:

```text
[1] prefix
[2] role_1
[3] outfit_1
```

Then explain the numbers in Markdown. This keeps the image clean and the explanation accurate.
