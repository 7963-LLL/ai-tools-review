#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply 2026-12-06 update to index.html + daily.html"""
import re, io

D, OLD = '2026-12-06', '2026-12-05'
TITLE = '256 bit 已不安全：AI 把密码学的 Y2Q 时刻提前到了 2027'
LABEL = '安全 / 前沿模型'
SHORT = ('12 月 5 日，Anthropic 与 OpenAI 罕见联名发声明：测试<strong>未发布</strong>的模型时，双方各自独立发现了保护互联网的部分密码学弱点。'
         '三天前的 12 月 2 日，NSA 已要求国家安全系统立即迁移后量子密码；Chollet 转发时补了一句：ECC 已被削弱，'
         '<span class="key-number">256 bit</span> 及以下应视为不安全。同一天 Meta 放出完整方法：用 AI 把 AEGIS-128L 的观测区分器从 '
         '<span class="key-number">2</span> 轮推到 <span class="key-number">4</span> 轮，数据需求从 <span class="key-number">2¹²⁸</span> '
         '降到 <span class="key-number">2¹⁶</span>（65,536 次加密）。两家实验室把自家迁移从「数年后」提前到 '
         '<span class="key-number">2027 年上半年</span>；Replit 已把全部已发布应用切到后量子混合密钥交换。')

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
      <img src="images/featured-{D}-1.jpg" alt="Meta 工程博客《AI-Assisted Cryptanalysis of AEGIS-128L》官方题图（来源：Meta Engineering Blog）" style="width:180px;border-radius:8px;object-fit:cover;height:100px;">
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
