#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate featured-2026-12-09.html from the 12-06 shell (head/header/footer reused)."""
import io, re

D = '2026-12-09'
TPL = 'featured-2026-12-06.html'
TITLE = 'Nano Banana 3 把生图变成改图：一张图拆 6 层，API 一次 0.34 美元'
DESC = ('Google 12 月 9 日全球上线 Nano Banana 3：可把图像拆成 3–6 层、透明 PNG 直出、HEX 精确改色、'
        '导出可编辑 SVG，支持 14 张参考图与 8K 超分。Higgsfield Arena 盲测 1067 分、胜率 57.4%，'
        '与 Seedream 5.5 并列第一；API 单张约 0.34 美元，但画质较上一代几乎没提升。')

tpl = io.open(TPL, encoding='utf-8').read()

# metadata
tpl = re.sub(r'<title>.*?</title>', f'<title>{TITLE} | suduai.top</title>', tpl, count=1, flags=re.S)
tpl = re.sub(r'<meta name="description" content=".*?">',
             f'<meta name="description" content="{DESC}">', tpl, count=1, flags=re.S)

BODY = f'''
  <h1>{TITLE}</h1>
  <div class="featured-meta">
    <span>📅 {D}</span><span>📖 12 分钟</span><span>图像模型 / Google DeepMind</span>
  </div>

  <div class="featured-hero">
    <img src="images/featured-2026-12-09-1.jpg" alt="Google DeepMind 官方博客 Nano Banana 3 发布题图：从参考图到成品场景的编辑流程（来源：Google DeepMind Blog）">
  </div>

  <div class="article-body">

    <p>12 月 9 日，Google 把 Nano Banana 3 一次性铺到了几乎所有入口：Gemini 应用、Google 搜索、Google Pics、Flow、AI Studio 和 Gemini API 付费档，外加 Adobe、Figma Weave、Comfy、Unreal Engine 这些第三方工具。官方给它的定位不是「画得更好」，而是「改得更准」——点一下画面里的物体就能单独编辑，平面图可以拆成背景、物体、文字几层，透明背景、HEX 改色、可编辑 SVG 全部进了 API。盲测榜上它拿到 <span class="key-number">1067</span> 分，与字节的 Seedream 5.5 并列第一。但第一批实测的人发现，这次升级的重点根本不在画质。</p>

    <h2>一、背景：生图模型的瓶颈早就不是「像不像」</h2>

    <p>过去两年，图像模型的分数越刷越高，用户的抱怨却越来越具体：手改一处，整张图跟着变；想把海报上的标题换掉，排版全塌；要一个透明底的 logo，只能自己抠图。问题不在生成质量，而在<strong>可控性</strong>——模型把整张图当成一个整体来理解，任何修改都是重新生成。过去一年 Google 收到的用户反馈里，图层、透明背景、角色一致性、多轮编辑稳定排在前面，Nano Banana 3 基本是照着这张清单做的。</p>

    <p>另一个前置条件是 Gemini 的空间理解能力。能隔离物体，前提是模型知道「物体」的像素边界在哪：官方说它可以从一次点击、随手涂鸦或一句提示里定位目标，并把被遮挡的部分自动补全。这是图层能力成立的技术底座，也是为什么这一代先解决编辑、再谈画质。</p>

    <h2>二、核心：拆层、透明、矢量，三件事一起给</h2>

    <p><b>拆层。</b>Nano Banana 3 能把一张平面图拆成背景、物体、文字等独立图层，API 支持 <span class="key-number">3 到 6</span> 层，并填补每层被遮住的内容，改一层不影响其他层。改海报标题不动排版、挪产品位置时光影自动重算，靠的都是这个。</p>

    <p><b>透明与精确控制。</b>原生输出透明 RGBA PNG，贴纸、图标、素材可以直接用；改色支持填 HEX 色号，文字可以指定字体；还能从已有图片里把主体「抠」出来。</p>

    <p><b>矢量输出。</b>API 和 Flow 里可以要求 SVG，静态图层升级成可编辑的矢量文件和场景感知效果——阴影会随位置变化，标签能贴合曲面，倒影会跟着水面走。</p>

    <div class="inline-img">
      <img src="images/featured-2026-12-09-2.jpg" alt="Nano Banana 3 官方功能演示：透明背景贴纸与图标生成（来源：Google DeepMind Blog）">
      <div class="caption">官方演示：透明背景贴纸、图标与品牌素材直出，不需要再抠图。来源：Google DeepMind Blog</div>
    </div>

    <p><b>一致性与分辨率。</b>多轮编辑时角色、产品、光照和构图保持稳定；Flow 里最多可吃 <span class="key-number">14</span> 张参考图来统一风格；原生 1K/2K 输出，API 可上采样到 4K 和 <span class="key-number">8K</span>。所有生成和编辑的图片都带 SynthID 隐形水印，可在 Gemini 应用、Google 搜索和 Chrome 里的 Gemini 查验来源。</p>

    <p><b>价格。</b>Gemini API 付费档按张计费，实测作者给出的数字是生成一张约 <span class="key-number">0.34</span> 美元；Google AI Pro、Ultra 和教育版订阅用户可在 Gemini 应用里直接用，2K 分辨率对订阅用户开放。对比同级别闭源模型按张几美分到几毛美元的区间，这个定价卡在中档偏上——买的是编辑能力，不是分辨率。</p>

    <h2>三、各方反应：榜单一骑绝尘，实测一盆冷水</h2>

    <p>平台的跟进速度罕见地整齐。发布当天 Krea、fal 同步上线，Gemini 应用改版图像创作界面，Google 搜索全球接入并把它称为「迄今最精准的图像模型」，Google Pics 支持拆层、一键移除或替换物体、混合参考图。企业侧，Zaha Hadid Architects 这类设计机构已经在真实工作流里试用。</p>

    <p>榜单成绩也够硬：Higgsfield Arena 盲测 <span class="key-number">1067</span>（±16）分，胜率 <span class="key-number">57.4%</span>，比 Nano Banana 2.1 高 <span class="key-number">47</span> 分，在 Prompt Following、Reference Match、Physics 三个分项都排第一，与 Seedream 5.5 并列总榜第一。注意这是盲测投票的实时排名，作者仍在投票，位次可能变动。</p>

    <blockquote>「长板极长，但生图质量几乎没有提升。基模还是 Gemini 3.6 Flash，不是 Gemini 4。」<footer>—— 公众号「数字生命卡兹克」实测结论</footer></blockquote>

    <p>这句批评点到了关键：如果只看「从零生成一张好看的图」，Nano Banana 3 相对上一代的进步有限，真正拉开差距的是编辑工作流。对把它当「抽卡工具」的用户，这次升级可能无感；对要反复改稿的设计、电商、品牌团队，拆层和矢量输出值回票价。</p>

    <h2>四、深度解读：图像模型开始卷工作流</h2>

    <p>把这次发布放进更大的趋势里看，有三层含义。</p>

    <h3>1. 竞争维度从「生成」转向「编辑」</h3>

    <p>生成质量正在变成同质化能力，榜单前几名的差距落在几十分以内，用户很难感知。真正决定留存的，是改一张图要几步、能不能保持角色一致、能不能直接产出可用素材。Nano Banana 3 把赌注压在「可编辑性」上，等于把图像模型往设计工具的方向推——这也是它同时进 Adobe 和 Figma 的原因。</p>

    <h3>2. 矢量与图层，意味着进入生产管线</h3>

    <p>SVG 输出和分层文件不是炫技，它们决定了模型能不能接进真实的设计到开发流程。位图只能当素材，矢量图层能直接进 Figma、进前端、进印刷。一旦模型能产出「可交付文件」，它就从灵感工具变成了生产力工具，定价逻辑也随之改变——按张收费开始变得合理。</p>

    <h3>3. 水印与溯源成为标配</h3>

    <p>SynthID 全量嵌入、搜索和浏览器都能查验，说明合规已经从「可选」变成「默认」。对做内容分发的团队，这意味着 AI 图的识别成本在下降；对模型厂商，这是进入企业采购清单的门票。</p>

    <h2>五、一句话</h2>

    <p>Nano Banana 3 没让 AI 画得更好，它让 AI 画的图终于能改了——而能改的图，才进得了真正的工作流。</p>

    <div class="bottom-cta">
      <a href="daily-{D}.html" class="affiliate-btn">看今日完整快报 →</a>
    </div>
    <p class="source-link">原文：<a href="https://deepmind.google/blog/nano-banana-3-brings-precise-creative-control-to-your-images/" target="_blank" rel="noopener">Google DeepMind — Nano Banana 3 brings precise creative control to your images（2026-12-08）</a>；<a href="https://blog.google/products-and-platforms/products/search/nano-banana-3-search/" target="_blank" rel="noopener">Google Blog — Nano Banana 3 in Search</a>；<a href="https://ai.google.dev/gemini-api/docs/changelog#12-08-2026" target="_blank" rel="noopener">Gemini API Changelog</a></p>

  </div>
</div>
'''

start = tpl.index('<div class="container content-page">')
end = tpl.index('</div>\n\n<footer>', start) + len('</div>\n')
tpl = tpl[:start] + BODY.lstrip('\n') + tpl[end:]
io.open(f'featured-{D}.html', 'w', encoding='utf-8').write(tpl)

body = re.search(r'<div class="article-body">(.*?)<div class="bottom-cta"', tpl, re.S).group(1)
text = re.sub(r'<[^>]+>', '', body)
print('chars:', len(re.sub(r'\s', '', text)), '| imgs:', tpl.count('featured-2026-12-09-'))
