#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply 2026-12-30 update: index.html nf-items + featured card + daily.html + featured page."""
import re, io

D, OLD = '2026-12-30', '2026-12-29'
TITLE = '代码被偷走之后：Gemini 4 遭入侵，Redwood 把追赶时间算到了「几个月」'
LABEL = '安全 / 模型 IP'
SHORT = ('12 月 24 日至 25 日，谷歌一个托管 Gemini 模型的独立云端测试环境遭入侵，'
         '攻击者借一个涉及员工凭据的漏洞拿走了 Gemini 4 Hydrogen 与 Gemini 4 Carbon 两版已公开模型的代码副本。'
         '谷歌说没有权重、客户数据和下一代模型的迹象。同一天，Redwood Research 算了一笔账：'
         '美国一次前沿训练约 <span class="key-number">3e26</span> FLOPs，'
         '中国开发者合计算力约是最富算力美国开发者的 <span class="key-number">40%</span>；'
         '若能拿到完整网络权限，追赶只需几个月，稳态差距几乎为零。')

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
        <span>📖 10 分钟</span><span>📅 {D}</span><span>{LABEL}</span>
      </div>
      <a href="daily-{D}.html" class="affiliate-btn">看今日完整快报 →</a>
    </div>
    <div class="featured-visual">
      <img src="images/featured-{D}-1.jpg" alt="Redwood Research 测算：盗窃算法/IP 后最坏情景下美国前沿领先被抹平（来源：Redwood Research 官方博客）" style="width:180px;border-radius:8px;object-fit:cover;height:100px;">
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
