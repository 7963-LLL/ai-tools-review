#!/usr/bin/env python3
"""Apply 2026-12-01 update: nf items, featured block, prev list, banner, review dates, daily nav."""
import re, io

D = '2026-12-01'
OLD = '2026-11-30'
idx = io.open('index.html', encoding='utf-8').read()

# 1. nf items — replace between nf-scroll open and the filter <script>
items = io.open('_nf_items_output.txt', encoding='utf-8').read().strip()
OPEN = '<div class="nf-scroll" id="nf-scroll">'
start = idx.index(OPEN) + len(OPEN)
end = idx.index('\n\n\n<script>', start)
idx = idx[:start] + '\n' + items + idx[end:]
print('nf items:', idx.count('class="nf-item"'))

# 2. featured block
fm = re.search(r'<div class="featured-card">.*?\n  </div>\n', idx, re.S)
assert fm, 'featured-card not found'
TITLE = '不调用任何生物模型：GPT-6 用推理加写代码，自己设计了能结合靶点的蛋白质'
SHORT = ('11 月 24 日，OpenAI 发布预印本：GPT-6 家族不调用 RFdiffusion 等专用生物模型，只靠推理和通用代码工具，就能设计全新的蛋白质结构与序列。'
         '<span class="key-number">322</span> 个迷你结合蛋白送检，<span class="key-number">35</span> 个（<span class="key-number">10.9%</span>）在 5 个靶点上结合成功；'
         '扣掉原序列让它重写，MDM2 靶点仍有 <span class="key-number">85%</span> 结合、序列差异 <span class="key-number">43%</span>。'
         '抗体结合环重设计成功率 <span class="key-number">66%–70%</span>。OpenAI 也承认，从序列预测整蛋白结构仍是明显短板。')
new_feat = '''<div class="featured-card">
    <div class="featured-badge">今日热议</div>
    <div class="featured-content">
      <div class="featured-label">科学 / 模型能力</div>
      <h2><a href="featured-%s.html">%s</a></h2>
      <p>%s</p>
      <div class="featured-meta">
        <span>📖 9 分钟</span><span>📅 %s</span><span>科学 / 模型能力</span>
      </div>
      <a href="daily-%s.html" class="affiliate-btn">看今日完整快报 →</a>
    </div>
    <div class="featured-visual">
      <img src="images/featured-%s-1.jpg" alt="GPT-6 自主完成蛋白质骨架与序列设计的流程图（来源：OpenAI 官方研究发布）" style="width:180px;border-radius:8px;object-fit:cover;height:100px;">
    </div>
  </div>
''' % (D, TITLE, SHORT, D, D, D)
idx = idx[:fm.start()] + new_feat + idx[fm.end():]

# 3. prev-featured: newest on top
needle = '  <div class="prev-featured-list">\n'
assert needle in idx
idx = idx.replace(needle,
'''  <div class="prev-featured-list">
            <a href="featured-%s.html" class="prev-featured-item">
      <span class="prev-date">%s</span>
      <span class="prev-title">%s</span>
      <span class="prev-arrow">→</span>
    </a>
''' % (D, D, TITLE), 1)

# 4. daily banner
old_banner = '<a href="daily-%s.html">📰 最新快报：%s（今日 AI 精选 50 条）→</a>' % (OLD, OLD)
assert old_banner in idx, 'banner not found'
idx = idx.replace(old_banner, '<a href="daily-%s.html">📰 最新快报：%s（今日 AI 精选 50 条）→</a>' % (D, D))

# 5. review card dates (featured block already replaced → only review cards remain)
n = idx.count('📅 ' + OLD)
idx = idx.replace('📅 ' + OLD, '📅 ' + D)
print('review dates updated:', n)

io.open('index.html', 'w', encoding='utf-8').write(idx)

# 6. daily.html nav + banner
dl = io.open('daily.html', encoding='utf-8').read()
assert old_banner in dl, 'daily banner not found'
dl = dl.replace(old_banner, '<a href="daily-%s.html">📰 最新快报：%s（今日 AI 精选 50 条）→</a>' % (D, D))
old_nav = '    <a href="daily-%s.html">📅 %s 今日快报</a>\n' % (OLD, OLD)
assert old_nav in dl, 'daily nav not found'
dl = dl.replace(old_nav, '    <a href="daily-%s.html">📅 %s 今日快报</a>\n' % (D, D) + old_nav, 1)
io.open('daily.html', 'w', encoding='utf-8').write(dl)
print('daily.html updated')
