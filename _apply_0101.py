#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply 2027-01-01 update: index.html nf-items + featured card + daily.html."""
import re, io

D, OLD = '2027-01-01', '2026-12-31'
TITLE = '内部基准全胜、公开榜只排第四：Grok 5 用 22 万块 GPU 训了 11 天，beta 期直接半价'
LABEL = '模型 / 编程'
SHORT = ('12 月 31 日，SpaceX Super Intelligence 放出 Grok 5 beta：'
         '<span class="key-number">1.8</span> 万亿参数 looped transformer、'
         '<span class="key-number">100</span> 万亿 token、'
         '<span class="key-number">22 万</span> 块 GB300 训 11 天，标准价 $2/$6/百万 token，beta 期半价。'
         '官方称在 SpaceX 与 Tesla 真实工程基准上超过所有公开模型，TeslaBench 拿到 '
         '<span class="key-number">85.3%</span>；但 Artificial Analysis 智能指数 '
         '<span class="key-number">60</span> 分，仍排在 Claude Opus 5.6（65）和 GPT-6.3 Astra（61）之后。'
         '同一天，《纽约时报》的 Claude 蒸馏报道和马斯克那句没有出现的否认，也一起写进了这份发布。')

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
        <span>📖 8 分钟</span><span>📅 {D}</span><span>{LABEL}</span>
      </div>
      <a href="daily-{D}.html" class="affiliate-btn">看今日完整快报 →</a>
    </div>
    <div class="featured-visual">
      <img src="images/featured-{D}-1.jpg" alt="Grok 5 官方发布图：SpaceX Super Intelligence 官网《Introducing Grok 5 Beta》主视觉" style="width:180px;border-radius:8px;object-fit:cover;height:100px;">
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
