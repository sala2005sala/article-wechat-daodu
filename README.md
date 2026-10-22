# article-wechat-daodu

> 版本：v1.0.0
> 将外部文章翻译整理后，创作导读性质公众号文章的通用工作流 Skill。

## 简介

本 Skill 提供一套标准化流程，把外部文章（论文 / 报告 / 博客 / 手册）翻译整理后，创作一篇导读+个人解读形式的公众号文章，并生成可一键复制粘贴到公众号后台的 HTML。

核心特点：
- **7 步标准流程**：素材获取 → 翻译整理 → 提炼导读 → 配图生成 → 生成 HTML → 校验自检 → 发布归档
- **13 项校验清单**：内容、HTML 兼容、图片、标签全覆盖
- **公众号兼容铁律**：内置 border / font-weight / 色值等禁止项，粘贴不丢样式
- **多平台适配**：Trae / Claude Code / Cursor / 通用大模型均可使用

## 目录结构

```
article-wechat-daodu/
├── README.md
├── LICENSE
├── VERSION
├── core/                        ← 通用核心（任何 AI 可读）
│   ├── 01_执行流程.md
│   ├── 02_校验清单.md
│   ├── 03_SDD模板.md
│   ├── 04_导读正文模板.md
│   └── 05_生成脚本模板.py
├── adapters/                    ← 平台适配层
│   ├── trae/SKILL.md            ← Trae 入口
│   ├── claude/CLAUDE.md         ← Claude Code 入口
│   ├── cursor/.cursorrules      ← Cursor 入口
│   └── generic/prompt.txt       ← 通用 prompt（复制粘贴到任何 AI）
└── assets/                      ← 静态资源
```

## 安装与使用

### Trae

1. 复制 `adapters/trae/SKILL.md` 为 Skill 根目录的 `SKILL.md`
2. 将 `core/` 和 `assets/` 一并放入 Skill 目录
3. Skill 目录结构：
   ```
   ~/.trae-cn/skills/article-wechat-daodu/
   ├── SKILL.md          ← 来自 adapters/trae/SKILL.md
   ├── core/
   └── assets/
   ```

### Claude Code

将 `adapters/claude/CLAUDE.md` 内容合并到项目的 `CLAUDE.md` 中。

### Cursor

将 `adapters/cursor/.cursorrules` 内容合并到项目的 `.cursorrules` 中。

### 通用大模型（ChatGPT / 豆包 / Kimi 等）

复制 `adapters/generic/prompt.txt` 的内容，粘贴到对话开头。

## 版本

当前版本：v1.0.0（见 `VERSION` 文件）

## 许可证

MIT License（见 `LICENSE`）
