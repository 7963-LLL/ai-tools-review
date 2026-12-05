#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply 2026-12-05 update to index.html + daily.html"""
import re, io

D, OLD = '2026-12-05', '2026-12-01'
TITLE = '1M 上下文只吃 8GB 显存：Qwen4 用 3B 激活把 35B 模型压进单张 5090'
LABEL = '模型 / 开源生态'
SHORT = ('12 月 4 日，阿里千问开源 Qwen4 家族第一个模型：35B 总参数、每 token 只激活 3B，外加 20.5B 的 n-gram 嵌入表，'
         '原生吃文本/图像/视频，1M 上下文，Apache 2.0。vLLM 当天 Day-0 支持，单张 B300 单请求 <span class="key-number">514</span> tok/s；'
         'SGLang 在 RTX 5090 上解码 <span class="key-number">512.1</span> tok/s。关键在显存：40 层里只有 10 层稀疏注意力保留 KV cache 且用 NVFP4，'
         '1M 上下文只占 <span class="key-number">8GiB</span>，同等 BF16 全注意力要 <span class="key-number">80GiB</span>。'
         'Artificial Analysis 给 Intelligence Index <span class="key-number">25</span>，称 150B 以下最智能，每任务成本 <span class="key-number">$0.55</span>，'
         '是 Qwen3.8 27B 的六分之一；Unsloth 的 GGUF 让它在 <span class="key-number">18GB</span> 内存上就能跑。')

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
        <span>📖 11 分钟</span><span>📅 {D}</span><span>{LABEL}</span>
      </div>
      <a href="daily-{D}.html" class="affiliate-btn">看今日完整快报 →</a>
    </div>
    <div class="featured-visual">
      <img src="images/featured-{D}-1.jpg" alt="Qwen4-35B-A3B 的 40 层解码器结构：10 组「3 层 Gated DeltaNet + 1 层 Qwen Sparse Attention」（来源：vLLM 官方博客）" style="width:180px;border-radius:8px;object-fit:cover;height:100px;">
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
