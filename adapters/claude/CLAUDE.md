# Article WeChat Daodu — Claude Code 适配

> 将外部文章翻译整理后创作公众号导读文章。

## 触发

用户要求"写导读""把这篇文章整理成公众号""外部文章转公众号文"时，按以下流程执行。

## 执行流程

按 `core/01_执行流程.md` 的 7 步执行：

1. 素材获取 → 2. 翻译整理 → 3. 提炼导读 → 4. 配图生成 → 5. 生成 HTML → 6. 校验自检 → 7. 交付

## 关键约束

- 正文样式全部内联，无 class 依赖
- 禁止 border-bottom/left/top、font-weight:bold、3 位色值
- 封面 2.35:1，图片图注 13px / #86868b / 居中
- 所有图片 base64 内嵌
- 所有 md 含 YAML front-matter tags

## 参考文件

- `core/01_执行流程.md`
- `core/02_校验清单.md`
- `core/03_SDD模板.md`
- `core/04_导读正文模板.md`
- `core/05_生成脚本模板.py`
