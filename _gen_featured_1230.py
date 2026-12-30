#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate featured-2026-12-30.html (正文 1000-1500 字)."""
import io

D = '2026-12-30'
TITLE = '代码被偷走之后：Gemini 4 遭入侵，Redwood 把追赶时间算到了「几个月」'
META = ('12 月 24 日至 25 日，谷歌一个托管 Gemini 模型的独立云端测试环境遭入侵，攻击者借一个涉及员工凭据的漏洞'
        '拿走了 Gemini 4 Hydrogen 与 Gemini 4 Carbon 两版已公开模型的代码副本。谷歌称未见权重、客户数据和下一代模型'
        '被访问的迹象。同日 Redwood Research 发文测算：即便模型权重完全安全，仅训练 IP 泄露，追赶窗口也可能压缩到'
        '几个月，稳态差距接近于零。')

BODY = '''
    <p>12 月 29 日，谷歌在官方博客挂出一份只有五段话的声明，标题是「Unauthorized exfiltration from a testing environment」。里面最要紧的一句是：<b>2026 年 12 月 24 日和 25 日，一个托管 Gemini 模型的独立云端测试环境遭到入侵，攻击者利用一个涉及员工凭据（employee credential）的漏洞，拿到了两个广泛可得的 AI 模型版本的代码副本——Gemini 4 Hydrogen 与 Gemini 4 Carbon。</b>声明同时说，安全团队已切断访问、与执法部门合作追查；没有发现模型被篡改、没有内部人员参与、没有客户与用户数据或训练数据被访问，也看不到攻击者触及包括未发布下一代模型在内的其他模型的迹象。</p>

    <p>这条声明自己不长，但它落到了一个非常具体的时间点上：就在同一周，Redwood Research 发了一篇分析，问的是同一个问题——<b>如果模型权重守住了，但训练相关的知识产权被偷了呢？</b>《金融时报》、IT之家等媒体当天的转载，把两份材料放在了一起读。谷歌说「widely available（已公开）」，意思是被拿走的是已经对外提供的模型；Redwood 的分析则反过来提醒：真正让追赶时间塌缩的，恰恰不必是权重。</p>

    <h2>一、声明里说了什么，没说什么</h2>

    <p>先把边界划清楚。谷歌这份声明确认了三件事：第一，时间窗是 <span class="key-number">2</span> 天（12 月 24 日至 25 日）；第二，入口是一个员工凭据；第三，出口是「code（代码）」。它否认了四件事：模型被篡改、内部人员参与、客户/用户/训练数据被访问、其他模型（含未发布产品）被访问。</p>

    <blockquote>「The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models — Gemini 4 Hydrogen and Gemini 4 Carbon.」<footer>—— Google 官方博客《Unauthorized exfiltration from a testing environment》，2026 年 12 月 29 日</footer></blockquote>

    <p>声明没有定义「code」的范围。它可能指模型的推理实现、训练代码，也可能包括数据管线；Redwood 在自己的文章里正好点了这一点：谷歌的措辞是「ambiguous（含糊）」，最坏解释与最轻解释都能装进同一句话。这也是为什么谷歌特意补了一句行业观察：<b>我们已经看到多起试图访问、蒸馏（distill）或外泄谷歌及其他 AI 公司模型代码的尝试</b>，并称用自动化检测、反蒸馏采样（anti-distillation sampling）、快速账号处置，加上 Google 的 SAIF 安全框架分层控制来应对。</p>

    <h2>二、为什么「代码」比「权重」更值得紧张</h2>

    <p>过去几年，行业对 AI 安全的注意力和投入几乎全压在模型权重上：机房隔离、权重分片、出口审计。这背后有一个被广泛讨论的论证——美国要保持对中国的可观领先，前提是模型权重不会丢；权重保住，算力差就能变成时间差。</p>

    <p>Redwood 的分析从这个论证的缝隙里切进去：<b>即使权重绝对安全，对手也可以只靠偷「代码 + 数据管线 + 算法洞察」追上来。</b>他们把这个集合统称为 IP（intellectual property），理由是核心算术：美国算力比中国多得多，但实验室的算力大部分花在实验上，<b>不到 <span class="key-number">10%</span> 的算力用于前沿训练跑</b>。而按他们的折算，中国开发者合起来的算力，大约相当于全球算力最富的那家美国开发者的 <span class="key-number">40%</span>。也就是说，纯看总量，中国一侧已经凑得出一次同等规模训练所需的 FLOPs——缺的只是「怎么训」。</p>

    <blockquote>「即使美国拥有的算力远多于中国，大部分美国算力也花在实验上：大多数实验室不到 10% 的算力用于前沿训练跑。合起来，中国开发者拥有的算力约为全球算力最富的美国开发者的 40%。」<footer>—— Redwood Research，2026 年 12 月 30 日（原文为英文，此处为译文）</footer></blockquote>


    <h2>三、那笔账：从「八个月」到「几个月」</h2>

    <p>Redwood 的第一个锚点是训练规模。AI 公司不公开 FLOPs，他们用公开说法反推：Anthropic 的 Sam McCandlish 曾提过今年发布的多数 Claude 模型——包括推动前沿的那些——的规模量级，落在 5e26 FLOPs 附近；<b>Redwood 自己的最佳估计是：当下多数前沿训练跑约需 <span class="key-number">3e26</span> FLOPs。</b></p>

    <p>第二个锚点是时间差。他们按「追赶时间（catch-up time）」和「稳态差距（steady-state lag）」两个指标拆分，给出三种情景：</p>

    <ul>
      <li><b>高严重度：</b>假设中国的一个 AI 项目对美国某家开发者的网络有完整访问，能拿走代码库、Slack 聊天和小规模数据集，但拿不到模型权重和大数据集。他们的结论是，这种条件下追赶大概只需要 <b>几个月</b>，且<b>几乎不存在稳态差距</b>。他们同时判断：中国今天还不能稳定达到这个级别的访问。</li>
      <li><b>低严重度：</b>假设只能拿到口头描述（比如来自被收买的员工）。即便 AI 公司未来六个月拼命加固安全，他们预计这种访问仍会存在；补全被偷知识里的空缺，大约再多要 <span class="key-number">3 个月</span>追赶时间，稳态差距约 <span class="key-number">1 个月</span>。这一情景他们自称「不确定性很高」。</li>
      <li><b>拼接（splicing）：</b>如果同时握有多家前沿开发者的 IP，可以在每个环节模仿最强的那一家，Redwood 估算这值 <span class="key-number">1 至 3 个月</span>的进展。</li>
    </ul>

    <p>硬件侧的账也算得细：算力不是摸到就能跑。文中举的例子是，若一家中国公司在马来西亚柔佛的四个数据中心把芯片组网，能调动超过 <span class="key-number">20 万</span>张 H100e，按 <span class="key-number">25%</span> 利用率足以在约五天内跑完一次 3e26 量级的训练；难点在网络——为 3e26 规模改造互联大约要一个月，若还要新增机房之间的光纤，可能久得多；一次 3e26 训练本身约需 <span class="key-number">2 个月</span>。</p>

    <h2>四、各方反应</h2>

    <p>谷歌一侧的动作是「集体防御」的调子：声明最后一段写的是——对抗快速移动的对手需要集体防御，会继续共享威胁情报、与伙伴协调、限制滥用、加固自身防线，并把全行业的水位抬起来。这与它把「反蒸馏采样」「快速账号处置」写进同一段是配套的：把外部尝试当作常态流量来治理，而不是当作个别事件。</p>

    <p>更值得注意的是 Redwood 自己给出的反证。他们承认，还有一个论点不支持「追赶很快」：<b>Meta 的超级智能实验室（Meta Superintelligence Labs）挖走了大批来自 AI 公司的研究者，这些人大概知道最关键的多数 IP，但实验室并没有迅速追到前沿。</b>这个案例说明，脑子里知道「怎么做」和能把大规模训练跑通，中间还隔着工程与算力协同。</p>

    <p>而整个分析依赖一个前提假设也被作者自己挑明了：这些推演成立的前提是「训练前沿模型是 CCP 的紧迫优先级」且「中国开发商会把算力集中起来」，而 Redwood 明确说这两件事今天都不成立——但可能会突然改变。</p>

    <h2>五、深度解读：这件事真正改变的是什么</h2>

    <p><b>1. IP 安全的成本结构完全不同。</b>Redwood 的判断很直白：IP 安全比权重安全难，原因有两个——它需要人身安全和物理安全，而不只是打软件补丁；权重安全还能利用「权重很大、用法很窄」这一点做工程隔离，IP 没有这个便利。代价是安全投入昂贵、会拖慢研发进度，并且大概需要 AI 公司与政府更深地绑定。谷歌这次被攻破的入口是一个员工凭据，正好落在这个「人身安全」的层面上。</p>

    <p><b>2. 算力差距不再是护城河，只是时间缓冲。</b>如果门槛数字真的是「几个月」，那出口管制的政策含义就要重算：管制的价值不在永久拉开算力差，而在把对手的追赶时间买长。一旦代码与管线可被复制，「<span class="key-number">8 个月</span>」这样的差距就更像是一张会被磨损的缓冲垫，而不是护城河。</p>

    <p><b>3. 谷歌的措辞选择是有意的。</b>「widely available（已公开）」和「no signs of model tampering（没有模型被篡改）」同时出现，是在把事件定性为「代码外泄」而不是「模型失窃」。对一家正在竞争前沿的公司来说，这个定性既准确也必要——但从 Redwood 的框架看，代码外泄本身已经足够严重：他们担心的正是那种「权重没丢、时间表丢了」的情形。</p>

    <p><b>4. 反蒸馏采样是一个信号。</b>谷歌把「anti-distillation sampling」与账号处置并列，说明行业内已经把「拿走别人的模型行为」当成常规攻击面来抽样检测。这类攻防很难有终点：一方提高采样频率，另一方提高规避质量，成本在两侧同时上升。</p>

    <h2>六、一句话</h2>

    <p>这次被偷走的不是权重，是时间表——权重可以锁进机房，而让对手把差距从八个月压到几个月的东西，可能只是一条 Slack 消息和一个没管好的员工凭据。</p>

    <div class="bottom-cta">
      <a href="daily-2026-12-30.html" class="affiliate-btn">看今日完整快报 →</a>
    </div>
    <p class="source-link">原文：<a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/" target="_blank" rel="noopener">Google 官方博客 — Unauthorized exfiltration from a testing environment（12/29，首图与引文来源）</a>；<a href="https://blog.redwoodresearch.org/p/could-chinese-ip-theft-destroy-the" target="_blank" rel="noopener">Redwood Research — Could Chinese IP theft destroy the US lead?（12/30，数据与图表来源）</a></p>
'''

HTML = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{TITLE} | suduai.top</title>
  <meta name="description" content="{META}">
  <link rel="stylesheet" href="css/style.css">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="favicon.png">
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-Z33SFE6V0H"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-Z33SFE6V0H');
</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8469472392292447" crossorigin="anonymous"></script>
<style>
.content-page {{ max-width: 800px; margin: 0 auto; padding: 2rem 1rem; }}
.key-number {{ color: #2563eb; font-weight: 700; font-size: 1.1em; }}
blockquote {{ border-left: 4px solid #2563eb; margin: 1.5rem 0; padding: 0.8rem 1.2rem; background: #f8fafc; border-radius: 0 8px 8px 0; font-style: italic; color: #374151; }}
blockquote footer {{ margin-top: 0.5rem; font-size: 0.85rem; color: #6b7280; font-style: normal; }}
.featured-hero {{ margin-bottom: 2rem; }}
.featured-hero img {{ width: 100%; max-width: 680px; max-height: 620px; object-fit: contain; border-radius: 12px; display: block; margin: 0 auto; background: #fff; }}
.featured-meta {{ color: #6b7280; font-size: 0.9rem; margin: 1rem 0; display: flex; gap: 1.5rem; flex-wrap: wrap; }}
.article-body h2 {{ font-size: 1.4rem; margin: 2rem 0 1rem; color: #111827; border-left: 4px solid #2563eb; padding-left: 0.8rem; }}
.article-body h3 {{ font-size: 1.15rem; margin: 1.5rem 0 0.8rem; color: #1f2937; }}
.article-body p {{ line-height: 1.8; margin-bottom: 1rem; color: #374151; }}
.article-body ul {{ margin: 1rem 0; padding-left: 1.5rem; }}
.article-body li {{ margin-bottom: 0.5rem; line-height: 1.7; color: #374151; }}
.inline-img {{ margin: 1.5rem 0; text-align: center; }}
.inline-img img {{ max-width: 100%; border-radius: 10px; box-shadow: 0 2px 12px rgba(0,0,0,0.1); }}
.inline-img .caption {{ font-size: 0.82rem; color: #9ca3af; margin-top: 0.4rem; }}
.timeline {{ border-left: 3px solid #e5e7eb; margin: 1.5rem 0; padding-left: 1.2rem; }}
.timeline li {{ margin-bottom: 0.9rem; }}
.timeline b {{ color: #111827; }}
.bottom-cta {{ margin: 3rem 0 1rem; text-align: center; }}
.bottom-cta .affiliate-btn {{ display: inline-block; padding: 0.8rem 2rem; }}
.source-link {{ color: #6b7280; font-size: 0.85rem; margin-top: 1rem; }}
</style>
</head>
<body>

<header>
  <div class="container">
    <a href="/" class="logo">AI<span>快报</span></a>
    <nav>
      <a href="/">首页</a>
      <a href="chatgpt-vs-claude.html">ChatGPT vs Claude</a>
      <a href="best-ai-writing-tools.html">写作</a>
      <a href="best-ai-image-tools.html">图像</a>
      <a href="best-ai-coding-tools.html">编程</a>
      <a href="best-ai-video-tools.html">视频</a>
      <a href="best-ai-voice-tools.html">语音</a>
      <a href="daily.html">每日快报</a>
      <a href="about.html">关于</a>
    </nav>
  </div>
</header>

<div class="content-page">
  <h1>{TITLE}</h1>
  <div class="featured-meta">
    <span>📅 {D}</span><span>📖 10 分钟</span><span>安全 / 模型 IP</span>
  </div>

  <div class="featured-hero">
        <img src="images/featured-2026-12-30-1.jpg" alt="Redwood Research 官方图表：盗窃算法/IP 后三种情景下 AI 能力曲线的对比，标注今日差距为 8 个月">
    <div class="caption">Redwood Research 在分析中给出的情景图：三条盗窃路径（仅口头泄露 / 完全网络访问单个开发者 / 拼接多家 IP）都能在「盗窃开始」后大幅压缩领先，图表标注当前差距为 8 个月，右下灰线为「不偷」基线。图片来源：Redwood Research 官方博客</div>
  </div>

  <div class="article-body">
{BODY}
  </div>
</div>

<footer>
  <div class="container">
    <p>AI快报站 © 2026</p>
    <p style="margin-top:2px;"><a href="privacy-policy.html">隐私政策</a></p>
  </div>
</footer>

</body>
</html>
'''

io.open('featured-2026-12-30.html', 'w', encoding='utf-8').write(HTML)

# 正文字数（去标签、去标题区块）
import re
txt = re.sub(r'<[^>]+>', '', BODY)
zh = len(re.findall(r'[\u4e00-\u9fff]', txt))
print('featured page written. 中文字数:', zh, '| imgs:', HTML.count('<img'))
