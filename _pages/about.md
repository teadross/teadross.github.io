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
  首页主体内容（Hero 名片与指标栏由 _layouts/home.html 统一渲染）：
  - 01 Biography：个人经历与研究背景
  - 02 Research Interests：研究方向三栏卡片与关键词标签
  - 03 More About Me：先展示 Faith（嘉然），再展示 Selected Highlights & Honors（数据来自 _data/highlights.yml）
{%- endcomment -%}

<section class="section-block">
  <div class="sec-head">
    <h2 class="sec-title mono"><span class="sec-idx">01</span>Biography</h2>
    <span class="sec-note mono">ByteDance · ex-China Telecom Cloud · Soochow Univ.</span>
  </div>
  <div class="prose">
    <p>I am currently an AI backend engineer at <strong>ByteDance</strong>. Previously, I worked at China Telecom Cloud Computing Corporation on AI backend systems and infrastructure.</p>
    <p>I have more than three years of experience in retrieval-augmented generation (RAG), AI agents, and deploying and operating production AI systems. My work also includes GPU/NPU cluster management, as well as the deployment and quantization of AI models across speech, computer vision (CV), and large language model (LLM) applications.</p>
    <p>I received my M.S. degree from Soochow University under the supervision of Prof. <a href="https://scholar.google.com/citations?user=1pPsTbAAAAAJ" target="_blank" rel="noopener">Gangxiang Shen</a>. My academic training spans electronic engineering, information engineering, and network communications.</p>
    <p>I am also a certified first-aid provider accredited by both the Red Cross and the American Heart Association (AHA). I am always happy to discuss research, engineering, or new ideas—feel free to reach out via <a href="mailto:{{ site.author.email }}">email</a>; {{ site.author.response_sla }}</p>
  </div>
</section>

<section class="section-block">
  <div class="sec-head">
    <h2 class="sec-title mono"><span class="sec-idx">02</span>Research Interests</h2>
    <span class="sec-note mono">Set Theory · Queueing Theory · Optical Switching</span>
  </div>
  <div class="prose">
    <p>My research interests mainly span network optimization across backbone, data center, and cloud-edge networks, as well as blocking theory for switching networks, including set-theoretic foundations for non-blocking phenomena and queueing-theoretic analysis for blocking phenomena.</p>
  </div>

  <div class="research-grid">
    <div class="research-card surface">
      <h3>Data Center Networks</h3>
      <p>My work focuses on AI-driven network architectures that support diverse services such as unicast, multicast, and co-flow. I have designed optical-circuit-switching-based architectures and algorithms for efficient service deployment.</p>
    </div>
    <div class="research-card surface">
      <h3>Backbone Networks</h3>
      <p>I study blocking theory for switching networks and next-generation switching elements. My work includes strictly non-blocking conditions, blocking probability models, and Optical Cross-Connect (OXC) designs.</p>
    </div>
    <div class="research-card surface">
      <h3>Cloud-Edge Networks</h3>
      <p>I focus on survivability and resilience in Multi-access Edge Computing (MEC) scenarios, including integer linear programming models and heuristic algorithms for access-point and link protection.</p>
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
    <h2 class="sec-title mono"><span class="sec-idx">03</span>More About Me</h2>
    <span class="sec-note mono">Faith first · Selected Highlights &amp; Honors</span>
  </div>

  {%- comment -%} 个人信仰模块放在该节首位（顺序约定：先嘉然，后成绩与奖项） {%- endcomment -%}
  <div class="faith-card">
    <div class="faith-card__text">
      <strong class="faith-card__prefix mono">[Faith]</strong>
      You should know the best idol in the world. Do not hesitate and
      <a href="https://space.bilibili.com/672328094/" target="_blank" rel="noopener"><strong>JUST CLICK HERE</strong></a>.
    </div>
    <span class="faith-card__tag mono">P0 · 嘉然今天吃什么</span>
  </div>

  <div class="sec-head">
    <h3 class="sec-title sec-title--sub mono"><span class="sec-idx">03.2</span>Selected Highlights &amp; Honors</h3>
    <span class="sec-note mono">Benchmarks · Awards</span>
  </div>

  {%- comment -%} 从 _data/highlights.yml 统一渲染成绩与奖项列表 {%- endcomment -%}
  <ul class="honors-list surface">
    {%- for item in site.data.highlights -%}
      <li class="honors-list__item">
        <span class="honors-list__date mono">{{ item.date }}</span>
        <div>
          <strong>{{ item.title }}</strong>{% if item.detail %}: {{ item.detail }}{% endif %}
          {%- if item.links and item.links.size > 0 -%}
            <span class="inline-links mono">
              {%- for link in item.links -%}
                <a class="mini-link" href="{{ link.url }}" target="_blank" rel="noopener">{{ link.label }} ↗</a>
              {%- endfor -%}
            </span>
          {%- endif -%}
        </div>
      </li>
    {%- endfor -%}
  </ul>
</section>
