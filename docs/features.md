# Features

## Structured Prompt Composition

`Unified T2I Prompt Source v2` builds a positive prompt from reusable JSON library entries instead of hardcoding every prompt fragment inside a workflow graph.

It can combine:

- role entries
- role outfits
- appearance notes
- pose notes
- scene notes
- camera and framing notes
- prop notes
- clothing notes
- lighting notes
- manual additions

The node also exposes a `library_path` output so users can see which prompt library was used for a run.

## Public-Safe Demo Data

The repository includes a small demo library that avoids private characters, private assets, adult content, and model-specific prompt tags.

This makes the project safe to clone, test, and fork without redistributing private prompt material.

## Portable Library Loading

The loader prefers:

```text
exports/prompts-backup-*.json
```

If no export is present, it falls back to:

```text
examples/sample-library.json
```

This supports two workflows:

- public repository with safe sample data
- private local installation with personal exports ignored by Git

## LoRA Metadata Composition

`LoRA Switchboard` applies LoRAs and emits metadata strings in one place.

This helps workflows keep LoRA selection, LoRA weights, and generated metadata aligned.

Supported tag modes:

- relative path with extension
- relative path without extension
- basename with extension
- basename without extension

## Aspect-Aware Latent Routing

`Prompt Aspect Latent Router` lets users put aspect tags directly in prompt text:

```text
[landscape] old observatory at sunset
```

The node creates the matching latent size and strips the aspect control tag before prompt encoding.

## Frontend Preview Helpers

The frontend extension updates prompt previews as users change selections. It also provides helper pickers for adding and removing prompt fragments.

## Security Posture

The repository includes:

- `SECURITY.md`
- `CONTRIBUTING.md`
- CodeQL workflow for Python and JavaScript
- Dependabot configuration
- release checklist
- `.gitignore` rules for models, caches, exports, generated media, and secrets

