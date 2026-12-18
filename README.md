---
tags:
  - 类型/技能说明
  - 状态/定稿
---

# article-wechat-daodu

> 版本：v1.1.0
> 将外部文章翻译整理后，创作导读性质公众号文章的通用工作流 Skill。

## 它做什么

本 Skill 提供一套标准化流程，把外部文章（论文 / 报告 / 博客 / 手册）翻译整理后，创作一篇导读+个人解读形式的公众号文章，并生成可一键复制粘贴到公众号后台的 HTML。

核心特点：
- **7 步标准流程**：素材获取 → 翻译整理 → 提炼导读 → 配图生成 → 生成 HTML → 校验自检 → 发布归档
- **全量校验清单**：内容、HTML 粘贴兼容、图片、样式规格、代码块全覆盖（内容对齐一份已废止的旧规范存档：原 KBDD_01 第 8 节，2026-12-04 停用，仅作参考）
- **公众号兼容铁律**：16 类禁止写法与替代方案，粘贴不丢样式
- **图片与封面**：封面精确 2.35:1 双向裁剪、图注必填、单张配图 ≤500KB / 封面 ≤600KB 自动校验
- **多平台适配**：Trae / Claude Code / Cursor / 通用大模型均可使用

## 目录结构

```
article-wechat-daodu/
├── SKILL.md                     ← Trae 根级入口（可直接加载）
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

### 装进本机

认根级 `SKILL.md`（frontmatter 里 `name` + `description`）的客户端都能直接吃。本机只认一个池子：

```bash
git clone https://github.com/sala2005sala/article-wechat-daodu.git ~/.agents/skills/article-wechat-daodu
```

池子里是副本，要改就改库内真身，再跑 `deploy_skills.py` 覆盖过去。Trae、Claude Code、Cursor 的用户分别看 `adapters/` 下对应入口。

### Claude Code

将 `adapters/claude/CLAUDE.md` 内容合并到项目的 `CLAUDE.md` 中。

### Cursor

将 `adapters/cursor/.cursorrules` 内容合并到项目的 `.cursorrules` 中。

### 通用大模型（ChatGPT / 豆包 / Kimi 等）

复制 `adapters/generic/prompt.txt` 的内容，粘贴到对话开头。

## 版本

当前版本：v1.1.0（见 `VERSION` 文件）

## 许可证

MIT License（见 `LICENSE`）
