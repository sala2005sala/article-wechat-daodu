---
name: article-wechat-daodu
description: 将外部文章翻译整理后创作公众号导读文章，含7步流程和13项校验。Use when the user asks to write an article daodu, turn an external article into a WeChat public account post, or create a daodu-style WeChat article. Do not use for original article writing or non-WeChat outputs.
---

# Article WeChat Daodu

将外部文章（论文/报告/博客/手册）翻译整理后，创作一篇导读性质的公众号文章。

## 执行流程

按 `core/01_执行流程.md` 的 7 步执行：

1. 素材获取 — 下载原文，存参考素材目录
2. 翻译整理 — 外文译中文，带 YAML tags，术语保留英文名
3. 提炼导读 — 用 `core/04_导读正文模板.md` 写 5-7 章大纲（第一人称解读）
4. 配图生成 — 封面 2.35:1 + 正文配图 1 张，单张 ≤500KB
5. 生成 HTML — 用 `core/05_生成脚本模板.py` 生成 article.html
6. 校验自检 — 对照 `core/02_校验清单.md` 逐项过，违规清零
7. 交付 — article.html 可一键复制粘贴公众号

## 关键约束

- 正文样式全部内联，无 class 依赖
- 禁止 border-bottom/left/top、font-weight:bold、3 位色值
- 封面比例 2.35:1，图片下方加图注（13px / #86868b / 居中）
- 所有图片 base64 内嵌
- 所有 md 文档含 YAML front-matter tags

## 参考模板

- SDD 模板：`core/03_SDD模板.md`
- 导读正文模板：`core/04_导读正文模板.md`
- 生成脚本：`core/05_生成脚本模板.py`
