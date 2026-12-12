# -*- coding: utf-8 -*-
"""
文章导读 → 公众号 HTML 生成脚本模板
版本：v1.1.0

功能：
- 图片名、数量、图注全部通过参数传入，不写死
- 封面自动双向裁剪为精确 2.35:1
- 单张图片超限时按 JPEG quality 逐档压缩，仍超限直接报错
- 生成带预览框架 + 一键复制按钮 + base64 内嵌图 + 图注的 article.html

用法：
    python 05_生成脚本模板.py \
        --project-dir /path/to/project \
        --cover cover.jpg \
        --body loop.jpg \
        --caption-cover "封面图注" \
        --caption-body "正文配图图注"

说明：
1. --body 与 --caption-body 可重复，数量必须一致
2. 在 build_parts() 的「正文替换区」写入你的导读正文
3. 正文区全部内联 style；预览外壳才允许 class / <div>
"""

import argparse
import base64
import os
from PIL import Image

# ==================== 统一视觉规格（对齐 公众号HTML导出规范_存档 8.2）====================

MAX_WIDTH = 677
BODY_SIZE = 16
TITLE_SIZE = 20
AUX_SIZE = 13
LINE_HEIGHT = 1.75
PARA_MARGIN = 16
PAD = 20
C_TEXT = '#333333'
C_MUTED = '#666666'
C_LIGHT = '#86868b'
C_BG = '#ffffff'
C_GRAY = '#f5f5f7'
RADIUS_SMALL = 8
RADIUS_LARGE = 12

BODY_LIMIT_KB = 500
COVER_LIMIT_KB = 600


# ==================== 图片处理 ====================

def crop_to_ratio(path, ratio=2.35):
    """双向居中裁剪为精确比例：偏宽裁宽，偏高裁高。"""
    im = Image.open(path).convert('RGB')
    w, h = im.size
    current = w / h
    if abs(current - ratio) < 0.005:
        return
    if current > ratio:
        new_w = int(round(h * ratio))
        left = (w - new_w) // 2
        im = im.crop((left, 0, left + new_w, h))
    else:
        new_h = int(round(w / ratio))
        top = (h - new_h) // 2
        im = im.crop((0, top, w, top + new_h))
    im.save(path, 'JPEG', quality=92, optimize=True)


def ensure_under(path, limit_kb):
    """超过大小上限时逐档降低 JPEG quality；仍超限直接报错。"""
    limit = limit_kb * 1024
    if os.path.getsize(path) <= limit:
        return os.path.getsize(path)
    im = Image.open(path).convert('RGB')
    for quality in range(95, 29, -5):
        im.save(path, 'JPEG', quality=quality, optimize=True)
        if os.path.getsize(path) <= limit:
            return os.path.getsize(path)
    raise SystemExit('[错误] %s 压缩后仍超过 %dKB，请更换图片' % (path, limit_kb))


def b64(path):
    with open(path, 'rb') as f:
        return base64.b64encode(f.read()).decode()


# ==================== 正文构建 ====================

def build_parts(cover_b64, cover_caption, body_items, primary, preview_title):
    """body_items: [{'b64': str, 'caption': str}]"""
    font = "-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif"
    parts = []
    parts.append('<!DOCTYPE html>')
    parts.append('<html lang="zh-CN">')
    parts.append('<head>')
    parts.append('<meta charset="UTF-8">')
    parts.append('<meta name="viewport" content="width=device-width, initial-scale=1.0">')
    parts.append('<title>%s</title>' % preview_title)
    parts.append('<style>')
    parts.append('* { margin:0; padding:0; box-sizing:border-box; }')
    parts.append('body { font-family:%s; background:#f5f5f5; padding:20px; display:flex; flex-direction:column; align-items:center; }' % font)
    parts.append('.preview-frame { width:%dpx; max-width:100%%; background:#ffffff; border-radius:%dpx; box-shadow:0 4px 20px rgba(0,0,0,0.08); overflow:hidden; }' % (MAX_WIDTH, RADIUS_LARGE))
    parts.append('.preview-bar { background:#07c160; padding:10px 20px; display:flex; justify-content:space-between; align-items:center; }')
    parts.append('.preview-bar span { font-size:14px; color:#ffffff; }')
    parts.append('.copy-btn { background:#ffffff; color:#07c160; border:none; padding:8px 24px; font-size:14px; font-weight:700; border-radius:20px; cursor:pointer; }')
    parts.append('.copy-btn.copied { background:#10b981; color:#ffffff; }')
    parts.append('.article-content { padding:24px 20px; }')
    parts.append('.copy-tip { margin-top:10px; font-size:13px; color:#888888; text-align:center; }')
    parts.append('</style>')
    parts.append('</head>')
    parts.append('<body>')
    parts.append('<div class="preview-frame">')
    parts.append('  <div class="preview-bar"><span>文章预览</span><button class="copy-btn" onclick="copyArticle()">一键复制到公众号</button></div>')
    parts.append('  <div class="article-content" id="articleContent">')
    parts.append('<section style="padding:0;background-color:%s;font-family:%s;">' % (C_BG, font))

    # ---- 封面图（图注必填）----
    parts.append('<section style="margin-bottom:18px;">')
    parts.append('<img src="data:image/jpeg;base64,%s" style="width:100%%;height:auto;display:block;border-radius:%dpx;" />' % (cover_b64, RADIUS_LARGE))
    parts.append('<p style="font-size:%dpx;color:%s;text-align:center;margin:8px 0 0;line-height:1.6;">%s</p>' % (AUX_SIZE, C_LIGHT, cover_caption))
    parts.append('</section>')

    # ==================== 正文替换区（在此写导读正文）====================
    parts.append('<section style="text-align:center;margin-bottom:24px;">')
    parts.append('<p style="font-size:%dpx;letter-spacing:4px;color:%s;margin:0 0 10px;">来源 · 日期</p>' % (AUX_SIZE, C_MUTED))
    parts.append('<p style="font-size:%dpx;font-weight:700;color:%s;margin:0 0 10px;line-height:1.4;">文章标题</p>' % (TITLE_SIZE, primary))
    parts.append('</section>')
    parts.append('<p style="font-size:%dpx;color:%s;line-height:%.2f;margin:0 0 %dpx;">正文段落内容。</p>' % (BODY_SIZE, C_TEXT, LINE_HEIGHT, PARA_MARGIN))
    # ==================== 正文替换区结束 ====================

    # ---- 正文配图（每张图注必填）----
    for item in body_items:
        parts.append('<section style="margin:18px 0 24px;">')
        parts.append('<img src="data:image/jpeg;base64,%s" style="width:100%%;height:auto;display:block;border-radius:%dpx;" />' % (item['b64'], RADIUS_LARGE))
        parts.append('<p style="font-size:%dpx;color:%s;text-align:center;margin:8px 0 0;line-height:1.6;">%s</p>' % (AUX_SIZE, C_LIGHT, item['caption']))
        parts.append('</section>')

    parts.append('</section>')
    parts.append('  </div>')
    parts.append('</div>')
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

def parse_args():
    ap = argparse.ArgumentParser(description='生成公众号导读文章 HTML')
    ap.add_argument('--project-dir', default='.', help='项目根目录（默认当前目录）')
    ap.add_argument('--assets-dir', default='assets', help='图片目录，相对项目根目录或绝对路径')
    ap.add_argument('--cover', default='cover.jpg', help='封面图文件名')
    ap.add_argument('--body', action='append', required=True, help='正文配图文件名，可重复')
    ap.add_argument('--caption-cover', required=True, help='封面图注')
    ap.add_argument('--caption-body', action='append', required=True, help='正文配图图注，与 --body 一一对应')
    ap.add_argument('--output', default=None, help='输出路径，默认 项目根目录/article.html')
    ap.add_argument('--primary', default='#0a84ff', help='品牌主色，由项目 SDD 定义')
    ap.add_argument('--preview-title', default='公众号文章预览', help='预览页标题')
    return ap.parse_args()


def main():
    args = parse_args()
    project_dir = os.path.abspath(args.project_dir)
    assets_dir = args.assets_dir if os.path.isabs(args.assets_dir) else os.path.join(project_dir, args.assets_dir)
    output = args.output or os.path.join(project_dir, 'article.html')

    if len(args.body) != len(args.caption_body):
        raise SystemExit('[错误] --body 与 --caption-body 数量不一致：%d vs %d' % (len(args.body), len(args.caption_body)))
    if not args.caption_cover.strip() or any(not c.strip() for c in args.caption_body):
        raise SystemExit('[错误] 图注必填：封面和每张正文配图都要有非空图注')

    cover_path = os.path.join(assets_dir, args.cover)
    body_paths = [os.path.join(assets_dir, name) for name in args.body]
    for path in [cover_path] + body_paths:
        if not os.path.exists(path):
            raise SystemExit('[错误] 图片不存在：%s' % path)

    # 封面精确裁剪 2.35:1 + 大小校验
    crop_to_ratio(cover_path, 2.35)
    cover_kb = ensure_under(cover_path, COVER_LIMIT_KB) / 1024.0
    body_kbs = [ensure_under(p, BODY_LIMIT_KB) / 1024.0 for p in body_paths]

    body_items = [{'b64': b64(p), 'caption': cap.strip()} for p, cap in zip(body_paths, args.caption_body)]

    parts = build_parts(
        b64(cover_path),
        args.caption_cover.strip(),
        body_items,
        args.primary,
        args.preview_title,
    )
    with open(output, 'w', encoding='utf-8') as f:
        f.write('\n'.join(parts))

    im = Image.open(cover_path)
    ratio = im.width / im.height
    if abs(ratio - 2.35) > 0.01:
        raise SystemExit('[错误] 封面比例 %.3f，未达到 2.35:1' % ratio)

    print('生成成功：%s（%.0f KB）' % (output, os.path.getsize(output) / 1024.0))
    print('封面：%dx%d，比例 %.3f，%.0fKB（上限 %dKB）' % (im.width, im.height, ratio, cover_kb, COVER_LIMIT_KB))
    for name, kb in zip(args.body, body_kbs):
        print('配图：%s，%.0fKB（上限 %dKB）' % (name, kb, BODY_LIMIT_KB))


if __name__ == '__main__':
    main()
