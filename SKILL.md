---
tags:
  - 类型/技能入口
  - 状态/定稿
name: article-wechat-daodu
description: 将外部文章翻译整理后创作公众号导读文章，含7步流程、公众号粘贴兼容铁律与图片/封面校验。Use when the user asks to write an article daodu, turn an external article into a WeChat public account post, or create a daodu-style WeChat article. Do not use for original article writing or non-WeChat outputs.
---

# Article WeChat Daodu

将外部文章（论文/报告/博客/手册）翻译整理后，创作一篇导读性质的公众号文章。

## 执行流程

按 `core/01_执行流程.md` 的 7 步执行：

1. 素材获取 — 下载原文，存参考素材目录
2. 翻译整理 — 外文译中文，带 YAML tags，术语保留英文名
3. 提炼导读 — 用 `core/04_导读正文模板.md` 写 5-7 章大纲（第一人称解读）
4. 配图生成 — 封面精确 2.35:1 + 正文配图，图注必填，单张配图 ≤500KB、封面 ≤600KB
5. 生成 HTML — 用 `core/05_生成脚本模板.py` 生成 article.html（图片名/数量/图注传参）
6. 校验自检 — 对照 `core/02_校验清单.md` 逐项过，违规清零
7. 交付 — article.html 可一键复制粘贴公众号

## 关键约束

- 正文样式全部内联，无 class 依赖；结构扁平，无 `<h1>`-`<h6>`
- 完整禁止项（`<div>`、`background:` 简写、3 位色值、flex/grid、opacity、italic、间隔号 `·`、nowrap、span 背景色等）见 `core/02_校验清单.md` 第四节
- 样式规格：正文 16px、行高 1.75、段距 16-20px、最大宽 677px、图片圆角 12px、辅助色 #86868b（见第五节）
- 代码块/目录树规则见第六节（禁 `<pre>`、每行一个 `<p>`、`&nbsp;` 缩进）
- 封面精确 2.35:1（偏宽/偏高都裁剪），另存 900×383；图注必填（13px / #86868b / 居中）
- 单张正文配图 ≤500KB、封面 ≤600KB；脚本生成后自动校验，超限报错
- 所有图片 base64 内嵌，禁止相对路径
- 正文配图是否允许 AI 生成，由项目 SDD 定义（本技能不设默认值）
- 所有 md 文档含 YAML front-matter tags

## 参考模板

- SDD 模板：`core/03_SDD模板.md`
- 导读正文模板：`core/04_导读正文模板.md`
- 生成脚本：`core/05_生成脚本模板.py`
