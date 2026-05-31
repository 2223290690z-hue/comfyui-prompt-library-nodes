# OpenAI Codex For Open Source Application Draft

This is a draft. Edit it before submitting.

## Project Summary

ComfyUI Prompt Library Nodes is a custom-node package for ComfyUI that separates reusable prompt material from individual workflow graphs. It lets users compose prompts from a structured JSON library of roles, outfits, poses, scenes, camera directions, props, lighting notes, negative prompts, and LoRA metadata.

## Maintainer Role

I am the primary maintainer and original author of this project. The project came from a personal ComfyUI workflow that needed to be portable across machines and shareable without broken local paths.

## Why It Matters

ComfyUI workflows are often hard to share because prompts, local model paths, LoRA choices, and private notes are embedded directly into workflow JSON. This project makes those workflows easier to reuse by moving prompt material into a documented library format and providing nodes that can read that library at runtime.

The goal is to help ComfyUI users package and share reproducible workflows while keeping private or licensed assets out of public repositories.

## How Codex Would Help

I would use Codex to:

- improve test coverage for library parsing and prompt composition
- write compatibility checks for new ComfyUI versions
- harden path handling for portable workflow packages
- improve documentation and examples
- triage issues and turn user reports into small fixes
- prepare releases and changelogs

## Current Project Stage

The project is early-stage and newly extracted from a working local ComfyUI setup. It has a clean public sample library and intentionally excludes private prompt data, model files, LoRA files, generated outputs, and Civitai caches.

## Repository URL

TODO: add GitHub repository URL after publishing.

