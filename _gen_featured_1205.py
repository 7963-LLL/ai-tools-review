#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 featured article: Qwen4-35B-A3B"""
D = '2026-12-05'
TITLE = '1M 上下文只吃 8GB 显存：Qwen4 用 3B 激活把 35B 模型压进单张 5090'
SUB = '模型 / 开源生态'
MIN = '11'

BODY = """
    <p>12 月 4 日，阿里千问团队开源了 Qwen4 家族的第一个模型 Qwen4-35B-A3B。<span class="key-number">35B</span> 总参数、每 token 只激活 <span class="key-number">3B</span>，另外挂一张 <span class="key-number">20.5B</span> 的逐层 n-gram 嵌入表（PLE），总共约 <span class="key-number">56B</span>；原生吃文本、图像、视频，上下文 <span class="key-number">1M</span> token，Apache 2.0 许可。真正值得单独写一篇的不是参数量，而是显存账本：同样 1M 上下文，40 层全用 BF16 注意力要 <span class="key-number">80GiB</span> 的 KV cache，Qwen4 只要 <span class="key-number">8GiB</span>——整整十倍。这让「百万上下文」第一次变成一张消费级显卡、或者一台 18GB 内存笔记本能承担的事。</p>

    <h2>一、背景：长上下文其实卡在三道坎上</h2>

    <p>过去两年，「1M 上下文」在发布会 PPT 上出现过很多次，落地时总要打折。第一道坎是显存。标准注意力让每个 token 回看前面所有 token，KV cache 随长度线性增长，到百万 token 级别，光存 KV 就比模型权重多数倍，单卡装不下，只能切多卡或缩水上下文。第二道坎是检索质量：窗口开得再大，模型在百万 token 里找不准那三行关键信息，数字就没有意义。第三道坎是部署成本——一个只在大规模集群上跑得动的模型，对绝大多数开发者来说等于不存在。</p>

    <p>业界的应对分成两派：一派继续堆硬件，用更大的 HBM 和更激进的并行硬扛；另一派改架构，让大部分层根本不做全注意力。Qwen 走的是后一条路。Qwen3.8-Flash-Next 在 8 月先露过一次这套混合设计，Qwen4-35B-A3B 是它第一次进入生产、并且把权重放出来。所以这个节点值得记一笔的地方在于：架构实验变成了可下载的文件，而不只是一次常规迭代。</p>

    <h2>二、它到底省在哪：40 层里只有 10 层存 KV</h2>

    <p>模型 40 层解码器，按 <span class="key-number">3+1</span> 的模式重复 10 次：前三层是 Gated DeltaNet，一种线性注意力，读完每个 token 只更新一份固定大小的状态，开销不随上下文变长；第四层是 Qwen Sparse Attention（QSA），做真正的稀疏检索。全模型只有那 <span class="key-number">10</span> 层 QSA 需要保留 KV cache，其余 30 层的记忆被压成常量。</p>

    <h3>QSA：先分组，再挑 512 组</h3>

    <p>百万 token 逐一看太贵。QSA 用一个小型 indexer 把 token 每 <span class="key-number">4</span> 个一组，对每组算一个平均 key；每个 query 先给所有组打分，挑出最多 <span class="key-number">512</span> 个组，再在这些组内逐 token 做精确注意力，最后补上末尾没凑满的 <span class="key-number">1–3</span> 个 token。位置上限合计约 <span class="key-number">2,048</span> 个。检索范围从「全部」压到千分之二左右，但仍然是学出来的、与内容相关的选择，不是固定滑窗那种硬截断。</p>

    <p>省下来的显存是实打实的。这 10 层 KV 用 NVFP4 存储，模型在训练时就按这个精度对齐，不需要事后量化补救；vLLM 的做法是把 <span class="key-number">20.5B</span> 的 n-gram 表放在主机内存里，于是模型加上完整的 1M 上下文可以塞进单张 GPU。官方口径是每 1M token 上下文占 <span class="key-number">8GiB</span>；若 40 层全用 BF16 全注意力，同样长度要 <span class="key-number">80GiB</span>。</p>

    <h3>PLE 与门控残差：把参数放在不占算力的地方</h3>

    <p>第二个解码层塞了一整张 <span class="key-number">20.5B</span> 的 n-gram 嵌入表，但每个 token 只读 <span class="key-number">16</span> 行：8 次查最近两个 token，8 次查最近三个 token，拼成一个向量注入残差流。参数量上去了，激活计算量几乎没变。路由侧是 256 个专家里选 <span class="key-number">8</span> 个加 1 个共享专家；残差侧每个 token 先复制成四路 2,048 维的流，每次进注意力或 MoE 之前用学习门控压成一路，输出再按每路单独的缩放系数加回去。整套设计的目标一致：把「知识」堆在便宜的地方（embedding 表、专家权重），把「计算」留在贵的地方之外。</p>

    <div class="inline-img">
      <img src="images/featured-{D}-2.jpg" alt="Qwen4-A3B-35B 官方架构图：文本与图像/视频经视觉编码器进入解码器，10 组「3×Gated DeltaNet + Qwen Sparse Attention」循环，第二层插入 20.5B 的 n-gram 嵌入查表（来源：Qwen 官方发布资产）">
      <div class="caption">官方架构图：40 层 = 10 组「3 层线性注意力 + 1 层稀疏注意力」，PLE 表只挂在第 2 层（来源：Qwen 官方发布资产 / Hugging Face 博客）</div>
    </div>

    <h3>多模态与推理档位</h3>

    <p>视觉侧是一个 ViT：图像切 <span class="key-number">16×16</span> patch，再按 <span class="key-number">2×2</span> 合并成一个视觉 token 送进文本解码器；视频按每秒 <span class="key-number">2</span> 帧采样，相邻采样帧两两成对，帧对内部做全注意力。推理强度可以在 <code>xhigh / high / low / off</code> 四档之间调，配合 MTP 投机解码（默认 3 个 draft token），简单任务上能把延迟压下来。权重提供 BF16、FP8、GGUF、MLX 几种版本——FP8 是 <span class="key-number">39.7GB</span> 模型加 <span class="key-number">20.5GB</span> n-gram 表，BF16 则是 <span class="key-number">72.7GB</span> 加 <span class="key-number">41GB</span>。</p>

    <h2>三、跑起来有多便宜：单卡 514 tok/s，18GB 内存能开</h2>

    <p>vLLM 在发布当天给了 Day-0 支持，覆盖 NVIDIA Blackwell / Hopper、AMD MI350X / MI355X，以及阿里平头哥的镇武 PPU。官方数字：单张 B300 跑 FP8 权重，单请求在 SPEED-Bench 提示上出 <span class="key-number">514</span> tok/s。SGLang 那边的消费级实测更直观：RTX 5090 解码 <span class="key-number">512.1</span> tok/s、RTX PRO 6000 <span class="key-number">435.7</span> tok/s、DGX Spark <span class="key-number">104.1</span> tok/s；配合 Paged Experts 把专家权重下放到主机内存，<span class="key-number">16GB</span> 显存的 Blackwell 卡也能跑到 <span class="key-number">102</span> tok/s，代价是需要约 <span class="key-number">64GB</span> 主机内存。再往下是量化：Unsloth 放了动态 GGUF，从 UD-IQ1_S 的 <span class="key-number">9.3GB</span> 到 UD-Q8_K_XL 的 <span class="key-number">38.8GB</span> 分九档，官方说法是 <span class="key-number">18GB</span> 内存即可跑起来，同时给了 MLX 版本给 Apple 芯片。</p>

    <h3>能力与价格：每任务 0.55 美元</h3>

    <p>Artificial Analysis 给的 Intelligence Index 是 <span class="key-number">25</span>，比同尺寸的 Inkling 2 Mini（20）高 5 分，Qwen 官方直接引用称其为「150B 参数以下最智能的模型」。每任务成本 <span class="key-number">$0.55</span>，约为 Qwen3.8 27B（$3.53）的六分之一。API 定价 <span class="key-number">$0.06</span> / <span class="key-number">$0.36</span> 每百万输入/输出 token，缓存命中 <span class="key-number">$0.003</span>。工程向的分数不算亮眼但够用：DeepSWE v1.3 <span class="key-number">61.8</span>、Terminal Bench 4.1 <span class="key-number">21.2</span>。</p>

    <p>还有一个容易被忽略的细节：vLLM 在 GB200 上做到了「零偏差 RL」——同时开着 NVFP4 KV、FP8 indexer、MTP-3 投机解码和 CUDA graph，rollout 与 Megatron-LM 训练的 logprob 逐位一致（<span class="key-number">0</span> / <span class="key-number">682,536</span> bit 不匹配），吞吐保持标准 rollout 的 <span class="key-number">92.7%</span>，单卡 <span class="key-number">6,322</span> tok/s。对小模型来说这比跑分重要：微调闭环能在同一套推理栈里做完，不必为了数值一致性退回慢路径。官方镜像 <code>vllm/vllm-openai:qwen4</code> 和 ROCm 版同步上线。</p>

    <h2>四、各方反应：开源阵营同一天打两张牌</h2>

    <p>同一天上头条的不止 Qwen。MiniMax 发了 M4——<span class="key-number">2.74</span> 万亿总参数、<span class="key-number">66B</span> 激活、1M 上下文，技术报告标题直接叫《算力约束下的智能前沿》，用华为昇腾 950DT 跑出单芯片 <span class="key-number">1,589</span> tok/s，靠 MSA2 稀疏注意力加 MFlashKV 把一部分显存需求转移到 SSD；Artificial Analysis 给它 Intelligence Index <span class="key-number">47</span>，较 M3 的 19 分涨了 28 分。两家中国实验室在同一天把「大而强」和「小而够用」两条路摆上同一张桌子，这个对照本身就是信息。</p>

    <p>生态侧的反应速度是另一个信号。Hugging Face 与 Qwen 团队合作，把 transformers、llama.cpp、Llama App、vLLM、SGLang、MLX、Inference Providers、Inference Endpoints 的 Day-0 支持一次性铺齐，还配了一整套在 TRL 里做网络防御任务强化学习的教程。过去开源模型发布后要等社区适配一到两周，现在这个窗口基本被抹平——适配本身成了发布流程的一部分，而不是发布之后的事。</p>

    <blockquote>
      「它是一个原生多模态 MoE，约 35B 主参数、每 token 约 3.8B 激活，另有约 20.5B 的逐层 n-gram 嵌入参数，支持文本、图像、视频输入与 1M token 上下文，Apache-2.0 许可。」
      <footer>—— Hugging Face 官方博客《Qwen4-35B-A3B》，2026-12-04</footer>
    </blockquote>

    <p>质疑也是真的。Intelligence Index 25 分放在闭源旗舰旁边并不高；1M 窗口能不能用满，取决于检索质量而不只是窗口数字，QSA 挑 512 组的策略在超长文档上的召回还没有第三方复现；<span class="key-number">18GB</span> 内存能跑的那个档位是 1-bit 级别的 IQ1 量化，输出质量和 FP8 版本不是一回事。把「跑得动」当成「用得好」，是这轮开源发布里最容易踩的坑。</p>

    <h2>五、深度解读：智能的单位成本正在重定价</h2>

    <p>把这几件事并排看，2026 年底的开源竞争已经不是「谁的榜单分高」，而是「谁能在给定显存里放下多少可用能力」。Qwen4 把 1M 上下文的显存门槛砍到八分之一，MiniMax M4 把 2.74T 参数压进单芯片吞吐，Unsloth 把同一份权重切成 9.3GB 到 38.8GB 的九档——三条路指向同一个方向：<b>推理的单位成本，而不是峰值能力，正在成为分水岭</b>。</p>

    <p>这对下游是结构性影响。上下文不再是需要精打细算的预算，整库代码、几小时会议录像、一整年的工单可以直接塞进去；本地部署的下限从「一张 80GB 卡」降到「一张 5090 甚至一台笔记本」，隐私敏感场景不必再上云；API 价格被压到每百万 token 六美分之后，「先跑一遍再说」会变成默认的工程习惯，而不是需要立项的决策。OpenRouter 今天那份按真实用量算的编码智能体榜单也印证了同一件事：换模型比换智能体更省钱——当模型单价差出六倍，框架的差异就被价格盖过去了。</p>

    <p>需要留一分清醒：便宜的长上下文和聪明的长上下文是两件事。Qwen4 真正证明的是这套混合架构可以工程化落地、可以 Day-0 进主流推理栈、可以在消费级硬件上跑出可用速度；它没有证明开源小模型已经能替代旗舰，也没有证明 2,048 个选中位置足以覆盖所有长文档任务。接下来该看的不是又一个窗口数字，而是一批第三方在真实长任务上的复现结果。</p>

    <h2>六、一句话</h2>

    <p>当 1M 上下文的显存账单从 80GiB 掉到 8GiB，长上下文就从「旗舰模型的特权」变成了「一张消费级显卡的默认配置」。接下来比拼的不再是谁能读得更长，而是谁在读完那么长之后，还说得对。</p>
"""

HTML = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{TITLE} | suduai.top</title>
  <meta name="description" content="阿里千问开源 Qwen4-35B-A3B：35B 总参数、3B 激活、原生多模态、1M 上下文，Apache 2.0。10 层稀疏注意力让 1M 上下文的 KV cache 从 80GiB 降到 8GiB，vLLM 单卡 B300 出 514 tok/s，SGLang 在 RTX 5090 上 512 tok/s。">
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
.featured-hero img {{ width: 100%; max-width: 680px; max-height: 420px; object-fit: contain; border-radius: 12px; display: block; margin: 0 auto; background: #fff; }}
.featured-meta {{ color: #6b7280; font-size: 0.9rem; margin: 1rem 0; display: flex; gap: 1.5rem; flex-wrap: wrap; }}
.article-body h2 {{ font-size: 1.4rem; margin: 2rem 0 1rem; color: #111827; border-left: 4px solid #2563eb; padding-left: 0.8rem; }}
.article-body h3 {{ font-size: 1.15rem; margin: 1.5rem 0 0.8rem; color: #1f2937; }}
.article-body p {{ line-height: 1.8; margin-bottom: 1rem; color: #374151; }}
.article-body ul {{ margin: 1rem 0; padding-left: 1.5rem; }}
.article-body li {{ margin-bottom: 0.5rem; line-height: 1.7; color: #374151; }}
.inline-img {{ margin: 1.5rem 0; text-align: center; }}
.inline-img img {{ max-width: 100%; border-radius: 10px; box-shadow: 0 2px 12px rgba(0,0,0,0.1); }}
.inline-img .caption {{ font-size: 0.82rem; color: #9ca3af; margin-top: 0.4rem; }}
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

<div class="container content-page">

  <h1>{TITLE}</h1>
  <div class="featured-meta">
    <span>📅 {D}</span><span>📖 {MIN} 分钟</span><span>{SUB}</span>
  </div>

  <div class="featured-hero">
    <img src="images/featured-{D}-1.jpg" alt="Qwen4-35B-A3B 在 vLLM 上的 Day-0 支持：40 层解码器由 10 组「3 层 Gated DeltaNet + 1 层 Qwen Sparse Attention」构成（来源：vLLM 官方博客）">
  </div>

  <div class="article-body">
{BODY.replace('{D}', D)}
    <div class="bottom-cta">
      <a href="daily-{D}.html" class="affiliate-btn">看今日完整快报 →</a>
    </div>
    <p class="source-link">原文：<a href="https://huggingface.co/blog/qwen4" target="_blank" rel="noopener">Hugging Face — Qwen4-35B-A3B（2026-12-04）</a>；<a href="https://vllm.ai/blog/2026-12-04-qwen4-35b-a3b" target="_blank" rel="noopener">vLLM — Qwen4-35B-A3B on vLLM: Day-0 Support</a>；<a href="https://www.minimax.io/blog/m4" target="_blank" rel="noopener">MiniMax — M4</a></p>

  </div>
</div>

<footer>
  <div class="container">
    <p>AI快报站 © 2026</p>
    <p style="margin-top:2px;"><a href="privacy-policy.html">隐私政策</a></p>
  </div>
</footer>

</body>
</html>"""

open(f'featured-{D}.html', 'w', encoding='utf-8').write(HTML)

import re
plain = re.sub(r'<[^>]+>', '', BODY)
cn = len(re.findall(r'[\u4e00-\u9fff]', plain))
print(f'OK featured-{D}.html  chars={len(plain.strip())}  chinese={cn}')
