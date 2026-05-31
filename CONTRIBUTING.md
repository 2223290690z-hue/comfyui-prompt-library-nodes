# Contributing

Thank you for helping improve this project.

## Public-Safe Contributions

Please do not include:

- private prompt libraries
- generated images or videos
- model files or LoRA files
- Civitai caches or local SQLite databases
- API keys, cookies, tokens, or credentials
- copyrighted character packs or private reference material

Use `examples/sample-library.json` as the pattern for public-safe test data.

## Development Notes

This repository is intended to be cloned directly into `ComfyUI/custom_nodes`.

Before opening a pull request:

```powershell
python -m py_compile __init__.py comfyui_prompt_library\__init__.py comfyui_prompt_library\nodes.py comfyui_prompt_library\prompt_aspect_latent_router.py
```

Also run the sensitive-content scan in `docs/release-checklist.md`.

## Security Issues

Do not report vulnerabilities in public issues. See `SECURITY.md`.

