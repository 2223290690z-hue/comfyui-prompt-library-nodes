# Security Policy

## Supported Versions

Security fixes are provided for the latest public version on the default branch.

## Reporting A Vulnerability

Please do not open a public issue for a vulnerability.

Report security concerns privately by opening a GitHub Security Advisory on this repository after it is published, or by contacting the maintainer through the contact method listed on the GitHub profile.

Useful details include:

- affected version or commit
- steps to reproduce
- expected and actual behavior
- whether private prompt libraries, local files, or generated outputs can be exposed

## Security Scope

This project is a ComfyUI custom-node package. Security-sensitive areas include:

- reading prompt-library JSON files
- handling local file paths
- rendering prompt previews in the ComfyUI frontend
- packaging workflows without leaking private assets
- LoRA metadata emitted into image metadata

## Data Handling

This repository intentionally excludes:

- model files
- LoRA files
- Civitai caches or SQLite databases
- private prompt libraries
- generated images
- API keys or tokens

Do not upload personal production libraries unless every entry is safe to publish.

## Maintainer Checklist

Before each release:

- run the sensitive-content scan described in `docs/release-checklist.md`
- confirm the sample library is public-safe
- confirm no model, cache, output, or private library files are tracked
- review CodeQL and dependency alerts

