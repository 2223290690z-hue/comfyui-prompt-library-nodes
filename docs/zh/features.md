# 节点功能总览

## 结构化组合提示词

`Unified T2I Prompt Source v2` 会从 JSON 资料库里读取可复用的提示词片段，然后组合成正向提示词。

它可以组合：

- 角色
- 角色服装
- 外观描述
- 姿势/动作
- 场景/环境
- 镜头/构图
- 道具
- 额外服装
- 打光
- 手写补充

节点还会输出 `library_path`，方便你确认这次使用的是哪个资料库。

## 安全的公开示例数据

仓库自带一个小型示例资料库，不包含私人角色、私人素材、成人内容和模型专用标签。

这样别人可以安全 clone、测试、fork，不会顺手拿到你的私人提示词资料库。

## 便携式资料库加载

节点会优先读取：

```text
exports/prompts-backup-*.json
```

如果没有找到，就回退到：

```text
examples/sample-library.json
```

这同时支持两种用法：

- 公开仓库里只放安全示例数据
- 本地安装时用自己的私人资料库，而且不会被 Git 提交

## LoRA 元数据组合

`LoRA Switchboard` 可以集中管理 LoRA 加载、权重和元数据标签。

支持的标签名称格式：

- 带扩展名的相对路径
- 不带扩展名的相对路径
- 带扩展名的文件名
- 不带扩展名的文件名

## 根据提示词选择画面比例

`Prompt Aspect Latent Router` 允许你直接在提示词里写比例标签：

```text
[landscape] old observatory at sunset
```

节点会生成对应尺寸的 latent，并在送进 CLIP 前移除比例控制标签。

## 前端预览辅助

前端扩展会在你修改选项时更新提示词预览，也提供添加和移除提示词片段的辅助选择器。

## 安全配置

仓库包含：

- `SECURITY.md`
- `CONTRIBUTING.md`
- Python 和 JavaScript 的 CodeQL 工作流
- Dependabot 配置
- 发布检查清单
- `.gitignore`，用于忽略模型、缓存、导出资料库、生成媒体和密钥
