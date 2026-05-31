# Release Checklist

Use this checklist before publishing a release or applying for open-source support programs.

## Safety Checks

Run:

```powershell
rg -n "D:/|D:\\\\|AI-Coding-Workspace|nsfw|explicit|loli|dildo|Deepthroat|\\.safetensors|\\.ckpt|\\.pth|civitai\\.sqlite|\\.sqlite|\\.db|OPENAI_API_KEY|api[_-]?key|token|secret" .
```

Expected result: no matches, except documentation that explains excluded file types.

## Files That Must Not Be Tracked

- model files: `.safetensors`, `.ckpt`, `.pt`, `.pth`, `.gguf`, `.onnx`
- local databases: `.sqlite`, `.db`
- private prompt exports under `exports/`
- generated images and videos
- ComfyUI `output/`, `temp/`, `input/`, `models/`
- compressed sharing bundles: `.zip`, `.7z`, `.rar`, `.tar`, `.tar.gz`
- API keys, tokens, cookies, or `.env` files

## Public-Safe Content

The public repository should contain only:

- source code
- public-safe demo libraries
- schema documentation
- installation instructions
- security and contribution docs

## GitHub Settings After Publishing

Enable:

- Dependabot alerts
- Dependabot security updates
- Code scanning alerts
- Secret scanning, if available for the repository
- Private vulnerability reporting

