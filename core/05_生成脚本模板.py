# -*- coding: utf-8 -*-
"""
文章导读 → 公众号 HTML 生成脚本模板
版本：v1.0.0

功能：
- 读取封面图（自动裁剪为 2.35:1）和正文配图
- 转 base64 内嵌到 HTML
- 生成带预览框架 + 一键复制按钮 + 图片图注的公众号文章 HTML

使用方法：
1. 修改下方 CONFIG 区域的路径和文案
2. 在 build_parts() 中替换为你的导读正文内容
3. 运行：python gen_article.py
"""

import base64
import os
from PIL import Image

# ==================== CONFIG（按需修改） ====================

# 项目根目录（存放 article.html 的目录）
PROJECT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

# 配图目录（封面和正文配图所在目录）
ASSETS_DIR = os.path.join(PROJECT_DIR, 'assets')

# 输出文件路径
OUTPUT_HTML = os.path.join(PROJECT_DIR, 'article.html')

# 配色
C_PRIMARY = '#0a84ff'      # 主色
C_CARD = '#eef4ff'          # 卡片浅底色
C_TEXT = '#333333'          # 正文色
C_MUTED = '#666666'         # 辅助色
C_LIGHT = '#86868b'         # 图注色

# 预览栏信息
PREVIEW_TITLE = '公众号文章预览'
PREVIEW_SUBTITLE = ''

# 图注文案
CAPTION_COVER = ''
CAPTION_BODY = ''

# ==================== 工具函数 ====================

def b64(path):
    """读取图片并转 base64"""
    with open(path, 'rb') as f:
        return base64.b64encode(f.read()).decode()

def crop_cover_to_ratio(img_path, ratio=2.35):
    """裁剪封面图为指定比例（默认 2.35:1），居中裁剪"""
    im = Image.open(img_path)
    w, h = im.size
    target_h = int(w / ratio)
    if target_h >= h:
        # 高度不够，不裁剪
        return
    top = (h - target_h) // 2
    im.crop((0, top, w, top + target_h)).save(img_path, 'JPEG', quality=92)

# ==================== 正文构建 ====================

def build_parts(cover_b64, body_b64):
    """
    构建 HTML 内容片段列表。
    在此函数中替换为你的导读正文。
    所有样式必须内联，禁止使用 class（预览外壳除外）。
    """
    parts = []

    # ---- HTML 头部 + 预览外壳 ----
    parts.append('<!DOCTYPE html>')
    parts.append('<html lang="zh-CN">')
    parts.append('<head>')
    parts.append('<meta charset="UTF-8">')
    parts.append('<meta name="viewport" content="width=device-width, initial-scale=1.0">')
    parts.append(f'<title>{PREVIEW_TITLE}</title>')
    parts.append('<style>')
    parts.append('* { margin:0; padding:0; box-sizing:border-box; }')
    parts.append('body { font-family:-apple-system,BlinkMacSystemFont,\'PingFang SC\',\'Microsoft YaHei\',sans-serif; background:#f5f5f5; padding:20px; display:flex; flex-direction:column; align-items:center; }')
    parts.append('.header { text-align:center; margin-bottom:20px; }')
    parts.append('.header h1 { font-size:20px; margin-bottom:6px; }')
    parts.append('.header p { font-size:13px; color:#888888; }')
    parts.append('.preview-frame { width:680px; background:#ffffff; border-radius:12px; box-shadow:0 4px 20px rgba(0,0,0,0.08); overflow:hidden; }')
    parts.append('.preview-bar { background:#07c160; padding:10px 20px; display:flex; justify-content:space-between; align-items:center; }')
    parts.append('.preview-bar span { font-size:14px; color:#ffffff; }')
    parts.append('.copy-btn { background:#ffffff; color:#07c160; border:none; padding:8px 24px; font-size:14px; font-weight:700; border-radius:20px; cursor:pointer; }')
    parts.append('.copy-btn.copied { background:#10b981; color:#ffffff; }')
    parts.append('.article-content { padding:24px 20px; }')
    parts.append('.copy-tip { margin-top:10px; font-size:13px; color:#888888; text-align:center; }')
    parts.append('</style>')
    parts.append('</head>')
    parts.append('<body>')
    parts.append(f'<div class="header"><h1>{PREVIEW_TITLE}</h1><p>{PREVIEW_SUBTITLE}</p></div>')
    parts.append('<div class="preview-frame">')
    parts.append('  <div class="preview-bar"><span>文章预览</span><button class="copy-btn" onclick="copyArticle()">一键复制到公众号</button></div>')
    parts.append('  <div class="article-content" id="articleContent">')
    parts.append('<section style="padding:0;background-color:#ffffff;font-family:-apple-system,BlinkMacSystemFont,\'PingFang SC\',\'Microsoft YaHei\',sans-serif;">')

    # ---- 封面图（带图注） ----
    parts.append(f'<section style="margin-bottom:18px;"><img src="data:image/jpeg;base64,{cover_b64}" style="width:100%;height:auto;display:block;border-radius:10px;" />')
    if CAPTION_COVER:
        parts.append(f'<p style="font-size:13px;color:{C_LIGHT};text-align:center;margin:8px 0 0;line-height:1.6;">{CAPTION_COVER}</p>')
    parts.append('</section>')

    # ==================== 在此替换为你的导读正文 ====================
    # 示例：标题区
    parts.append('<section style="text-align:center;margin-bottom:24px;">')
    parts.append(f'<p style="font-size:13px;letter-spacing:4px;color:{C_MUTED};margin:0 0 10px;">来源 · 日期</p>')
    parts.append(f'<p style="font-size:22px;font-weight:700;color:#1a1a1a;margin:0 0 10px;line-height:1.4;">文章标题</p>')
    parts.append('</section>')

    # 示例：正文段落
    parts.append(f'<p style="font-size:15px;color:{C_TEXT};line-height:1.9;margin:0 0 14px;">正文段落内容。</p>')

    # 示例：正文配图（带图注）
    parts.append(f'<section style="margin:18px 0 24px;"><img src="data:image/jpeg;base64,{body_b64}" style="width:100%;height:auto;display:block;border-radius:10px;" />')
    if CAPTION_BODY:
        parts.append(f'<p style="font-size:13px;color:{C_LIGHT};text-align:center;margin:8px 0 0;line-height:1.6;">{CAPTION_BODY}</p>')
    parts.append('</section>')
    # ==================== 正文替换结束 ====================

    parts.append('</section>')  # close root section
    parts.append('  </div>')  # close article-content
    parts.append('</div>')    # close preview-frame
    parts.append('<p class="copy-tip">点击按钮复制 → 打开 mp.weixin.qq.com → 新建图文 → Ctrl+V 粘贴</p>')
    parts.append('<script>')
    parts.append('function copyArticle() {')
    parts.append("  const c = document.getElementById('articleContent');")
    parts.append('  const r = document.createRange();')
    parts.append('  r.selectNodeContents(c);')
    parts.append('  const s = window.getSelection();')
    parts.append('  s.removeAllRanges();')
    parts.append('  s.addRange(r);')
    parts.append("  try { document.execCommand('copy'); const b=document.querySelector('.copy-btn'); b.textContent='已复制'; b.classList.add('copied'); setTimeout(()=>{b.textContent='一键复制到公众号';b.classList.remove('copied');},3000); } catch(e) { alert('复制失败'); }")
    parts.append('  s.removeAllRanges();')
    parts.append('}')
    parts.append('</script>')
    parts.append('</body>')
    parts.append('</html>')

    return parts

# ==================== 主流程 ====================

def main():
    cover_path = os.path.join(ASSETS_DIR, 'cover.jpg')
    body_path = os.path.join(ASSETS_DIR, 'body.jpg')

    if not os.path.exists(cover_path):
        print(f'错误：封面图不存在 {cover_path}')
        return
    if not os.path.exists(body_path):
        print(f'错误：正文配图不存在 {body_path}')
        return

    # 封面裁剪为 2.35:1
    crop_cover_to_ratio(cover_path, ratio=2.35)

    cover_b64 = b64(cover_path)
    body_b64 = b64(body_path)

    parts = build_parts(cover_b64, body_b64)
    html = '\n'.join(parts)

    with open(OUTPUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)

    size_kb = os.path.getsize(OUTPUT_HTML) // 1024
    print(f'生成成功：{OUTPUT_HTML}（{size_kb} KB）')

if __name__ == '__main__':
    main()
