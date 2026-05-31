# Node Reference

This page explains what each node, input widget, button, and output is for.

## Reading The Node UI

In ComfyUI, a node usually has:

- input sockets on the left
- output sockets on the right
- widgets inside the node body
- optional frontend helper buttons or dropdowns

This project keeps reusable prompt decisions in widgets and library entries, then emits normal ComfyUI strings, model objects, CLIP objects, and latents.

## Quick Node Maps

### Unified T2I Prompt Source v2

```text
+--------------------------------------------------+
| Unified T2I Prompt Source v2                     |
|                                                  |
| [prefix]          quality/style preset           |
| [role_1]          main subject                   |
| [outfit_1]        clothing for role_1            |
| [role_2/3]        optional extra subjects        |
| [picker_*]        click-to-add library snippets  |
| [additions]       editable selected snippets     |
| [manual_prompt]   one-off prompt details         |
| [preview boxes]   read-only debug output         |
|                                                  |
| outputs: positive, library_path                  |
+--------------------------------------------------+
```

### LoRA Switchboard

```text
MODEL ----\
          +--> [LoRA Switchboard] --> patched MODEL
CLIP  ----/                         --> patched CLIP

optional positive prompt ----------> metadata outputs

Inside:
  master_enabled          enable/disable all LoRAs
  tag_name_mode           metadata path format
  lora_N_enabled          toggle slot
  lora_N_name             selected LoRA
  lora_N_strength_model   model strength
  lora_N_strength_clip    CLIP strength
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

Builds a positive prompt from the JSON library.

### Mental Model

```text
quality preset
  + selected roles
  + selected outfits
  + selected appearance / pose / scene / camera / prop / clothing / lighting
  + manual additions
  -> positive prompt
```

### Widgets

| Widget | What it does | Common use |
| --- | --- | --- |
| `prefix` | Adds a reusable quality/style preset. | Start with `illustration quality` for general images, `photo quality` for realistic prompts, or `none` when you want full manual control. |
| `role_1` | First role/character entry from the library. | Main subject. |
| `outfit_1` | Outfit for `role_1`. | Use `(first outfit)` for the first outfit stored on the role, or choose a named outfit. |
| `role_2` | Optional second role. | Two-person scenes or interactions. |
| `outfit_2` | Outfit for `role_2`. | Keeps second subject clothing independent. |
| `role_3` | Optional third role. | Group scenes. |
| `outfit_3` | Outfit for `role_3`. | Keeps third subject clothing independent. |
| `picker_appearance` | Adds an appearance entry into `additions`. | Facial expression, visual traits, mood notes. |
| `picker_pose` | Adds a pose/action entry into `additions`. | Quickly try poses without editing prompt text manually. |
| `picker_scene` | Adds a scene/environment entry into `additions`. | Swap locations while keeping the same subject. |
| `picker_camera` | Adds camera/framing entry into `additions`. | Medium shot, close-up, low angle, wide shot. |
| `picker_prop` | Adds prop/object entry into `additions`. | Add objects without editing the role entry. |
| `picker_clothing` | Adds clothing entry into `additions`. | Extra clothing notes outside role outfits. |
| `picker_lighting` | Adds lighting entry into `additions`. | Change lighting quickly across generations. |
| `additions` | Editable list of extra library selections and remove commands. | Fine tune the composed prompt with one entry per line. |
| `manual_prompt` | Freeform prompt text appended after library content. | One-off details that should not become reusable library entries yet. |
| `selected_terms_preview` | Read-only preview of selected library terms. | Debug what the node selected from the library. |
| `prompt_preview` | Read-only preview of the final positive prompt and library path. | Check the exact prompt before queueing. |
| `seed` | Controls random choices when a random option is selected. | Reproduce random library selection. |

### Frontend Helper Widgets

| Helper | What it does | Common use |
| --- | --- | --- |
| `remove_term_picker` | Lets you pick a term from the current prompt and append a remove command to `additions`. | Remove one unwanted phrase without rewriting the whole prompt. |
| Picker dropdown reset | After selecting a picker item, the dropdown resets to its placeholder. | Lets you add multiple appearance/pose/scene items quickly. |
| Outfit reordering | Outfit dropdowns prioritize outfits matching the selected role. | Avoids hunting through unrelated outfits. |
| Live preview refresh | Preview boxes update when widgets change. | Use the node as a prompt composition panel. |

### Outputs

| Output | What it contains | Connect to |
| --- | --- | --- |
| `positive` | Final positive prompt string. | Positive `CLIPTextEncode` text input. |
| `library_path` | Path to the JSON library that was loaded. | Metadata saver, debug note, or no connection. |

### Common Scenarios

| Scenario | Suggested workflow |
| --- | --- |
| Test a new character quickly | Select `role_1`, keep `outfit_1` as `(first outfit)`, choose a scene, queue. |
| Compare poses | Keep role/scene fixed, change `picker_pose`. |
| Build reusable prompt material | Put stable fragments in the JSON library, keep temporary details in `manual_prompt`. |
| Debug unexpected output | Read `selected_terms_preview` and `prompt_preview`; check `library_path`. |
| Avoid over-stuffing prompts | Use `remove_term_picker` to remove repeated or conflicting terms. |

## LoRA Switchboard

Applies up to twelve LoRAs and emits matching metadata strings.

### Mental Model

```text
checkpoint model + checkpoint clip
  -> enabled LoRA slots
  -> patched model + patched clip
  -> optional LoRA metadata tags
```

### Input Sockets

| Input | What it does | Common use |
| --- | --- | --- |
| `model` | Base ComfyUI model object. | Connect from checkpoint loader. |
| `clip` | Base ComfyUI CLIP object. | Connect from checkpoint loader. |
| `positive_prompt` | Optional prompt string for metadata composition. | Connect from `Unified T2I Prompt Source v2` if you want `positive_with_loras`. |

### Widgets

| Widget | What it does | Common use |
| --- | --- | --- |
| `master_enabled` | Turns all LoRA loading on/off. | Disable all LoRAs for an A/B comparison. |
| `tag_name_mode` | Controls how LoRA metadata tags are written. | Use `relative_with_ext` for most reproducible metadata. |
| `separator` | Separator between emitted LoRA tags. | Keep default `, ` for common metadata formats. |
| `lora_N_enabled` | Enables slot `N`. | Toggle LoRAs without deleting selections. |
| `lora_N_name` | Chooses the LoRA file for slot `N`. | Pick any LoRA known to ComfyUI. |
| `lora_N_strength_model` | Model strength for slot `N`. | Main visual effect strength. |
| `lora_N_strength_clip` | CLIP strength for slot `N`. | Prompt/text conditioning strength. Often same as model strength. |

### Frontend Helper Button

| Button | What it does | Common use |
| --- | --- | --- |
| `Enable Next LoRA Slot` | Finds the first disabled LoRA slot and enables it. | Quickly activate the next prepared LoRA without scrolling through all slots. |

### Outputs

| Output | What it contains | Connect to |
| --- | --- | --- |
| `model` | Model patched by enabled LoRAs. | `KSampler` model input. |
| `clip` | CLIP patched by enabled LoRAs. | `CLIPTextEncode` clip input. |
| `lora_tags` | Metadata tags for active LoRAs. | Image metadata saver or debug note. |
| `positive_with_loras` | `lora_tags` prepended to the input positive prompt. | Metadata saver that expects prompt text with LoRA tags. |
| `summary` | Human-readable active/skipped slot summary. | Debug note or metadata field. |

### Common Scenarios

| Scenario | Suggested workflow |
| --- | --- |
| Compare base model vs LoRA stack | Toggle `master_enabled`. |
| Keep metadata aligned | Use `positive_with_loras` in your image saver metadata. |
| Temporarily skip a LoRA | Disable `lora_N_enabled` instead of removing the selected LoRA. |
| Skip loading but keep slot | Set both strengths to `0`. The summary will show it as skipped. |
| Share workflow paths more reliably | Use `relative_with_ext` so tags include subfolders and extensions. |

## Negative Prompt Source

Builds a reusable negative prompt string.

### Widgets

| Widget | What it does | Common use |
| --- | --- | --- |
| `preset` | Chooses the built-in negative preset. | Use `standard` for a basic cleanup prompt, `none` for only manual terms. |
| `negative_terms` | Extra negative terms. | Add project-specific unwanted traits. |

### Output

| Output | What it contains | Connect to |
| --- | --- | --- |
| `STRING` | Final negative prompt. | Negative `CLIPTextEncode` text input. |

### Common Scenarios

| Scenario | Suggested workflow |
| --- | --- |
| Standard cleanup | Use `standard` and leave `negative_terms` empty. |
| Minimal negative prompt | Use `none` and type only what you need. |
| Project-specific cleanup | Use `standard` plus extra terms in `negative_terms`. |

## Prompt Aspect Latent Router

Creates a latent size from aspect tags embedded in prompt text.

### Widgets

| Widget | What it does | Common use |
| --- | --- | --- |
| `string` | Prompt text that may include an aspect tag. | Connect or paste prompt text such as `[portrait] explorer in an observatory`. |
| `default_aspect` | Aspect to use when no tag is found. | Use `landscape` or your most common format. |
| `batch_size` | Number of latent images to create. | Match the batch size you want to sample. |

### Supported Tags

| Tag | Size |
| --- | --- |
| `[story]` | 768 x 1344 |
| `[portrait]` | 832 x 1216 |
| `[square]` | 1024 x 1024 |
| `[banner]` | 1536 x 640 |
| `[landscape]` | 1216 x 832 |

### Outputs

| Output | What it contains | Connect to |
| --- | --- | --- |
| `LATENT` | Empty latent at the chosen aspect size. | `KSampler` latent input. |
| `STRING` | Prompt text with the aspect tag removed. | Positive `CLIPTextEncode` text input. |

### Common Scenarios

| Scenario | Suggested workflow |
| --- | --- |
| Let prompt choose image shape | Put `[portrait]`, `[square]`, or `[landscape]` in the prompt. |
| Keep workflow layout compact | Replace multiple EmptyLatentImage nodes with one router. |
| Share prompts with aspect hints | Keep aspect tags readable in prompt text while preventing them from reaching CLIP. |
