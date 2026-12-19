---
layout: home
permalink: /
title: "About"
excerpt: "AI backend engineer at ByteDance and network systems researcher."
redirect_from:
  - /about/
  - /about.html
---

{%- comment -%}
  首页主体内容（Hero 名片与指标栏由 _layouts/home.html 统一渲染，支持中英双语切换）：
  - 01 Biography：个人经历与研究背景
  - 02 Research Interests：研究方向三栏卡片与关键词标签
  - 03 More About Me：先展示 Faith（嘉然），再展示 Selected Highlights & Honors（数据来自 _data/highlights.yml）
{%- endcomment -%}

<section class="section-block">
  <div class="sec-head">
    <h2 class="sec-title mono">
      <span class="sec-idx">01</span>
      <span class="i18n-en">Biography</span>
      <span class="i18n-zh">个人简介</span>
    </h2>
    <span class="sec-note mono">
      <span class="i18n-en">ByteDance · ex-China Telecom Cloud · Soochow Univ.</span>
      <span class="i18n-zh">字节跳动 · 前天翼云 · 苏州大学</span>
    </span>
  </div>

  <div class="prose i18n-en">
    <p>I am currently an AI backend engineer at <strong>ByteDance</strong>. Previously, I worked at China Telecom Cloud Computing Corporation on AI backend systems and infrastructure.</p>
    <p>I have more than three years of experience in retrieval-augmented generation (RAG), AI agents, and deploying and operating production AI systems. My work also includes GPU/NPU cluster management, as well as the deployment and quantization of AI models across speech, computer vision (CV), and large language model (LLM) applications.</p>
    <p>I received my M.S. degree from Soochow University under the supervision of Prof. <a href="https://scholar.google.com/citations?user=1pPsTbAAAAAJ" target="_blank" rel="noopener">Gangxiang Shen</a>. My academic training spans electronic engineering, information engineering, and network communications.</p>
    <p>I am also a certified first-aid provider accredited by both the Red Cross and the American Heart Association (AHA). I am always happy to discuss research, engineering, or new ideas—feel free to reach out via <a href="mailto:{{ site.author.email }}">email</a>; {{ site.author.response_sla }}</p>
  </div>

  <div class="prose i18n-zh">
    <p>我目前就职于<strong>字节跳动（ByteDance）</strong>，担任 AI 后端工程师。此前，我曾在天翼云科技有限公司从事 AI 后端系统与基础设施研发工作。</p>
    <p>我拥有三年以上检索增强生成（RAG）、AI 智能体（Agent）以及生产级 AI 系统部署与运维经验，同时深耕 GPU/NPU 集群管理，以及语音、计算机视觉（CV）和大语言模型（LLM）的模型部署与量化优化。</p>
    <p>我于苏州大学获得硕士学位，师从<a href="https://scholar.google.com/citations?user=1pPsTbAAAAAJ" target="_blank" rel="noopener">沈纲祥教授</a>，学术训练涵盖电子工程、信息工程与网络通信领域。</p>
    <p>此外，我也是同时持有中国红十字会与美国心脏协会（AHA）认证的持证急救员。非常欢迎就学术研究、工程实践或新想法展开交流，欢迎通过<a href="mailto:{{ site.author.email }}">邮件</a>联系我，我通常会在 24 小时内回复。</p>
  </div>
</section>

<section class="section-block">
  <div class="sec-head">
    <h2 class="sec-title mono">
      <span class="sec-idx">02</span>
      <span class="i18n-en">Research Interests</span>
      <span class="i18n-zh">研究兴趣</span>
    </h2>
    <span class="sec-note mono">
      <span class="i18n-en">Set Theory · Queueing Theory · Optical Switching</span>
      <span class="i18n-zh">集合论 · 排队论 · 全光交换</span>
    </span>
  </div>

  <div class="prose i18n-en">
    <p>My research interests mainly span network optimization across backbone, data center, and cloud-edge networks, as well as blocking theory for switching networks, including set-theoretic foundations for non-blocking phenomena and queueing-theoretic analysis for blocking phenomena.</p>
  </div>
  <div class="prose i18n-zh">
    <p>我的研究兴趣主要聚焦于骨干网、数据中心网络与云边协同网络中的网络优化问题，以及交换网络阻塞理论——涵盖非阻塞现象的集合论基础与阻塞现象的排队论分析。</p>
  </div>

  <div class="research-grid">
    <div class="research-card surface">
      <h3>
        <span class="i18n-en">Data Center Networks</span>
        <span class="i18n-zh">数据中心网络</span>
      </h3>
      <p class="i18n-en">My work focuses on AI-driven network architectures that support diverse services such as unicast, multicast, and co-flow. I have designed optical-circuit-switching-based architectures and algorithms for efficient service deployment.</p>
      <p class="i18n-zh">聚焦面向 AI 业务的网络架构设计，支持单播、组播与协流（co-flow）等多样化通信模式，并设计基于光电路交换（OCS）的架构与高效业务部署算法。</p>
    </div>

    <div class="research-card surface">
      <h3>
        <span class="i18n-en">Backbone Networks</span>
        <span class="i18n-zh">骨干光网络</span>
      </h3>
      <p class="i18n-en">I study blocking theory for switching networks and next-generation switching elements. My work includes strictly non-blocking conditions, blocking probability models, and Optical Cross-Connect (OXC) designs.</p>
      <p class="i18n-zh">研究交换网络阻塞理论与下一代光交换器件，工作涵盖严格无阻塞（SNB）条件推导、阻塞率解析建模以及高维度光交叉连接（OXC）架构设计。</p>
    </div>

    <div class="research-card surface">
      <h3>
        <span class="i18n-en">Cloud-Edge Networks</span>
        <span class="i18n-zh">云边协同网络</span>
      </h3>
      <p class="i18n-en">I focus on survivability and resilience in Multi-access Edge Computing (MEC) scenarios, including integer linear programming models and heuristic algorithms for access-point and link protection.</p>
      <p class="i18n-zh">关注多接入边缘计算（MEC）场景下的网络生存性与弹性保障，包括面向接入点与链路保护的整数线性规划（ILP）建模与启发式求解算法。</p>
    </div>
  </div>

  <div class="tag-list mono">
    <span class="tag">#network-optimization</span>
    <span class="tag">#blocking-theory</span>
    <span class="tag">#oxc</span>
    <span class="tag">#ai-datacenter-networks</span>
  </div>
</section>

<section class="section-block">
  <div class="sec-head">
    <h2 class="sec-title mono">
      <span class="sec-idx">03</span>
      <span class="i18n-en">More About Me</span>
      <span class="i18n-zh">更多关于我</span>
    </h2>
    <span class="sec-note mono">
      <span class="i18n-en">Faith first · Selected Highlights &amp; Honors</span>
      <span class="i18n-zh">信仰优先 · 精选亮点与荣誉</span>
    </span>
  </div>

  {%- comment -%} 个人信仰模块放在该节首位（顺序约定：先嘉然，后成绩与奖项） {%- endcomment -%}
  <div class="faith-card">
    <div class="faith-card__text i18n-en">
      <strong class="faith-card__prefix mono">[Faith]</strong>
      You should know the best idol in the world. Do not hesitate and
      <a href="https://space.bilibili.com/672328094/" target="_blank" rel="noopener"><strong>JUST CLICK HERE</strong></a>.
    </div>
    <div class="faith-card__text i18n-zh">
      <strong class="faith-card__prefix mono">[信仰]</strong>
      你应该认识一下世界上最好的偶像，别犹豫，
      <a href="https://space.bilibili.com/672328094/" target="_blank" rel="noopener"><strong>直接点这里</strong></a>。
    </div>
    <span class="faith-card__tag mono">P0 · 嘉然今天吃什么</span>
  </div>

  <div class="sec-head">
    <h3 class="sec-title sec-title--sub mono">
      <span class="sec-idx">03.2</span>
      <span class="i18n-en">Selected Highlights &amp; Honors</span>
      <span class="i18n-zh">精选亮点与荣誉</span>
    </h3>
    <span class="sec-note mono">
      <span class="i18n-en">Benchmarks · Awards</span>
      <span class="i18n-zh">评测成绩 · 荣誉奖项</span>
    </span>
  </div>

  {%- comment -%} 从 _data/highlights.yml 统一渲染中英双语成绩与奖项列表 {%- endcomment -%}
  <ul class="honors-list surface">
    {%- for item in site.data.highlights -%}
      <li class="honors-list__item">
        <span class="honors-list__date mono">{{ item.date }}</span>
        <div>
          <span class="i18n-en">
            <strong>{{ item.title }}</strong>{% if item.detail %}: {{ item.detail }}{% endif %}
          </span>
          <span class="i18n-zh">
            <strong>{{ item.title_zh | default: item.title }}</strong>{% if item.detail_zh or item.detail %}：{{ item.detail_zh | default: item.detail }}{% endif %}
          </span>
          {%- if item.links and item.links.size > 0 -%}
            <span class="inline-links mono">
              {%- for link in item.links -%}
                <a class="mini-link" href="{{ link.url }}" target="_blank" rel="noopener">
                  <span class="i18n-en">{{ link.label }} ↗</span>
                  <span class="i18n-zh">{{ link.label_zh | default: link.label }} ↗</span>
                </a>
              {%- endfor -%}
            </span>
          {%- endif -%}
        </div>
      </li>
    {%- endfor -%}
  </ul>
</section>
