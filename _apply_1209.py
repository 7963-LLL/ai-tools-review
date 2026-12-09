#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply 2026-12-09 update to index.html + daily.html"""
import re, io

D, OLD = '2026-12-09', '2026-12-06'
TITLE = 'Nano Banana 3 把生图变成改图：一张图拆 6 层，API 一次 0.34 美元'
LABEL = '图像模型 / Google DeepMind'
SHORT = ('12 月 9 日，Google 全球上线 Nano Banana 3：点一下就能把画面拆成背景、物体、文字等 <span class="key-number">3–6</span> 层，'
         '透明 PNG 直出、按 HEX 色号改色、导出可编辑 SVG，还能一次吃 <span class="key-number">14</span> 张参考图。'
         '在 Higgsfield Arena 盲测拿到 <span class="key-number">1067</span> 分、胜率 <span class="key-number">57.4%</span>，'
         '比上一代高 <span class="key-number">47</span> 分，与 Seedream 5.5 并列第一。但实测作者泼了盆冷水：基模还是 Gemini 3.6 Flash，'
         '画质几乎没提升；API 一次生成约 <span class="key-number">0.34</span> 美元。')

idx = io.open('index.html', encoding='utf-8').read()

# 1. nf-items
items = io.open('_nf_items_output.txt', encoding='utf-8').read().strip()
OPEN = '<div class="nf-scroll" id="nf-scroll">'
start = idx.index(OPEN) + len(OPEN)
end = idx.index('\n\n\n<script>', start)
idx = idx[:start] + '\n' + items + idx[end:]
print('nf items:', idx.count('class="nf-item"'), '| tabs kept:', '<div class="nf-tabs"' in idx)

# 2. featured card
fm = re.search(r'<div class="featured-card">.*?\n  </div>\n', idx, re.S)
assert fm, 'featured-card not found'
new_feat = f'''<div class="featured-card">
    <div class="featured-badge">今日热议</div>
    <div class="featured-content">
      <div class="featured-label">{LABEL}</div>
      <h2><a href="featured-{D}.html">{TITLE}</a></h2>
      <p>{SHORT}</p>
      <div class="featured-meta">
        <span>📖 12 分钟</span><span>📅 {D}</span><span>{LABEL}</span>
      </div>
      <a href="daily-{D}.html" class="affiliate-btn">看今日完整快报 →</a>
    </div>
    <div class="featured-visual">
      <img src="images/featured-{D}-1.jpg" alt="Google DeepMind 官方博客 Nano Banana 3 发布题图（来源：Google DeepMind Blog）" style="width:180px;border-radius:8px;object-fit:cover;height:100px;">
    </div>
  </div>
'''
idx = idx[:fm.start()] + new_feat + idx[fm.end():]

# 3. prev-featured prepend
needle = '  <div class="prev-featured-list">\n'
assert needle in idx
idx = idx.replace(needle, needle + f'''            <a href="featured-{D}.html" class="prev-featured-item">
      <span class="prev-date">{D}</span>
      <span class="prev-title">{TITLE}</span>
      <span class="prev-arrow">→</span>
    </a>
''', 1)

# 4. daily banner
old_banner = f'<a href="daily-{OLD}.html">📰 最新快报：{OLD}（今日 AI 精选 50 条）→</a>'
assert old_banner in idx, 'banner not found'
idx = idx.replace(old_banner, f'<a href="daily-{D}.html">📰 最新快报：{D}（今日 AI 精选 50 条）→</a>')

# 5. review card dates
n = idx.count(f'📅 {OLD}')
idx = idx.replace(f'📅 {OLD}', f'📅 {D}')
print('review dates updated:', n)

io.open('index.html', 'w', encoding='utf-8').write(idx)

# 6. daily.html
dl = io.open('daily.html', encoding='utf-8').read()
assert old_banner in dl, 'daily banner not found'
dl = dl.replace(old_banner, f'<a href="daily-{D}.html">📰 最新快报：{D}（今日 AI 精选 50 条）→</a>')
old_nav = f'    <a href="daily-{OLD}.html">📅 {OLD} 今日快报</a>\n'
assert old_nav in dl, 'daily nav not found'
dl = dl.replace(old_nav, f'    <a href="daily-{D}.html">📅 {D} 今日快报</a>\n' + old_nav, 1)
io.open('daily.html', 'w', encoding='utf-8').write(dl)
print('daily.html updated')
