#!/usr/bin/env python3
"""Apply 2026-11-30 update: nf items, featured block, prev list, banner, review dates, daily nav."""
import re, io

D = '2026-11-30'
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
SHORT = ('11 月 28 日，MiniMax 发了一份内部评估：拿最智能的模型去逆向一款行业标杆级的闭源反编译软件。模型自主调度 <span class="key-number">2000</span> 个子智能体会话，'
         '写出约 <span class="key-number">200 万行</span> Rust，沉淀 <span class="key-number">10000</span> 个测试用例；重编译的核心共享库塞回原版运行目录，'
         '原厂 GUI 照样启动、照样反编译。VMProtect/Themida 样本的逻辑还原率超过 <span class="key-number">90%</span>。MiniMax 自己的结论是：'
         '「闭源 + 静态混淆」这道护城河已经漏风，正式版会限制或移除端到端克隆能力。')
new_feat = '''<div class="featured-card">
    <div class="featured-badge">今日热议</div>
    <div class="featured-content">
      <div class="featured-label">安全 / 模型能力</div>
      <h2><a href="featured-%s.html">2000 个子智能体、200 万行 Rust：MiniMax 让自家模型把一款闭源反编译软件重写了一遍</a></h2>
      <p>%s</p>
      <div class="featured-meta">
        <span>📖 9 分钟</span><span>📅 %s</span><span>安全 / 模型能力</span>
      </div>
      <a href="daily-%s.html" class="affiliate-btn">看今日完整快报 →</a>
    </div>
    <div class="featured-visual">
      <img src="images/featured-%s-1.png" alt="MiniMax 评估中的多智能体运行图：一次 run 下 2,358 个带独立沙箱的智能体节点（来源：MiniMax 官方公众号）" style="width:180px;border-radius:8px;object-fit:cover;height:100px;">
    </div>
  </div>
''' % (D, SHORT, D, D, D)
idx = idx[:fm.start()] + new_feat + idx[fm.end():]

# 3. prev-featured: newest on top
needle = '  <div class="prev-featured-list">\n'
assert needle in idx
idx = idx.replace(needle,
'''  <div class="prev-featured-list">
            <a href="featured-%s.html" class="prev-featured-item">
      <span class="prev-date">%s</span>
      <span class="prev-title">2000 个子智能体、200 万行 Rust：MiniMax 让自家模型把一款闭源反编译软件重写了一遍</span>
      <span class="prev-arrow">→</span>
    </a>
''' % (D, D), 1)

# 4. daily banner
old_banner = '<a href="daily-2026-11-27.html">📰 最新快报：2026-11-27（今日 AI 精选 50 条）→</a>'
assert old_banner in idx
idx = idx.replace(old_banner, '<a href="daily-%s.html">📰 最新快报：%s（今日 AI 精选 50 条）→</a>' % (D, D))

# 5. review card dates (featured block already replaced, so only review cards remain)
n = idx.count('📅 2026-11-27')
idx = idx.replace('📅 2026-11-27', '📅 ' + D)
print('review dates updated:', n)

io.open('index.html', 'w', encoding='utf-8').write(idx)

# 6. daily.html nav + banner
dl = io.open('daily.html', encoding='utf-8').read()
assert old_banner in dl
dl = dl.replace(old_banner, '<a href="daily-%s.html">📰 最新快报：%s（今日 AI 精选 50 条）→</a>' % (D, D))
dl = dl.replace('  <div class="daily-nav">\n',
                '  <div class="daily-nav">\n    <a href="daily-%s.html">📅 %s 今日快报</a>\n' % (D, D), 1)
io.open('daily.html', 'w', encoding='utf-8').write(dl)
print('daily.html updated')
