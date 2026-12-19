---
layout: page
title: "Curriculum Vitae"
title_zh: "个人简历"
section_code: "CV"
subtitle: "Work experience, education, technical stack, publications, and talks."
subtitle_zh: "工作经历、教育背景、技术栈以及论文与演讲汇总。"
permalink: /cv/
redirect_from:
  - /resume
---

{%- comment -%}
  个人简历页（支持中英双语）：
  - 保留原 /resume 重定向
  - 工作经历、教育背景、技术栈采用两列键值网格，避免分类标题被拆字换行
  - 论文与演讲列表自动汇总自 _publications 与 _talks 集合
{%- endcomment -%}

<section class="cv-section surface">
  <h2>
    <span class="i18n-en">Work Experience</span>
    <span class="i18n-zh">工作经历</span>
  </h2>
  <dl class="cv-dl">
    <div class="cv-dl__row">
      <dt class="cv-dl__key cv-dl__key--date mono">
        <span class="i18n-en">2026.05 – now</span>
        <span class="i18n-zh">2026.05 – 至今</span>
      </dt>
      <dd class="cv-dl__val">
        <span class="i18n-en"><strong>ByteDance</strong> — AI Backend Engineer, Data Platform</span>
        <span class="i18n-zh"><strong>字节跳动（ByteDance）</strong> — 数据平台 AI 后端工程师</span>
      </dd>
    </div>
    <div class="cv-dl__row">
      <dt class="cv-dl__key cv-dl__key--date mono">2023.07 – 2026.05</dt>
      <dd class="cv-dl__val">
        <span class="i18n-en"><strong>China Telecom Cloud Computing Corporation</strong> — AI Backend Engineer, AI Applications Business Unit</span>
        <span class="i18n-zh"><strong>天翼云科技有限公司</strong> — AI 应用事业部 AI 后端工程师</span>
      </dd>
    </div>
  </dl>
</section>

<section class="cv-section surface">
  <h2>
    <span class="i18n-en">Education</span>
    <span class="i18n-zh">教育背景</span>
  </h2>
  <dl class="cv-dl">
    <div class="cv-dl__row">
      <dt class="cv-dl__key cv-dl__key--date mono">2020 – 2023</dt>
      <dd class="cv-dl__val">
        <span class="i18n-en"><strong>M.S.</strong>, School of Electronic and Information Engineering, Soochow University</span>
        <span class="i18n-zh"><strong>工学硕士</strong>，苏州大学 电子信息学院</span>
      </dd>
    </div>
    <div class="cv-dl__row">
      <dt class="cv-dl__key cv-dl__key--date mono">2016 – 2020</dt>
      <dd class="cv-dl__val">
        <span class="i18n-en"><strong>B.S.</strong>, Applied Technology College, Soochow University</span>
        <span class="i18n-zh"><strong>工学学士</strong>，苏州大学 应用技术学院</span>
      </dd>
    </div>
  </dl>
</section>

<section class="cv-section surface">
  <h2>
    <span class="i18n-en">Skills</span>
    <span class="i18n-zh">技术栈与能力</span>
  </h2>
  <dl class="cv-dl cv-dl--skills">
    <div class="cv-dl__row">
      <dt class="cv-dl__key">
        <span class="i18n-en">Coding / AI Coding Agents</span>
        <span class="i18n-zh">编程语言 / AI 编程智能体</span>
      </dt>
      <dd class="cv-dl__val">
        <span class="i18n-en">Python / Java; ACP-based AI Coding Agents (e.g., Trae, OpenCode, Claude Code, Codex)</span>
        <span class="i18n-zh">Python / Java；基于 ACP 的 AI Coding Agents（Trae、OpenCode、Claude Code、Codex 等）</span>
      </dd>
    </div>
    <div class="cv-dl__row">
      <dt class="cv-dl__key">
        <span class="i18n-en">Data Systems</span>
        <span class="i18n-zh">数据系统（存储 / 检索 / 分析）</span>
      </dt>
      <dd class="cv-dl__val">
        <span class="i18n-en">MySQL (Relational); Redis (Key-Value / Cache); Milvus / Faiss / OpenSearch (Vector DB / Semantic Retrieval); MinIO / S3 (Object Storage / Data Lake)</span>
        <span class="i18n-zh">MySQL（关系型数据库）；Redis（键值 / 缓存）；Milvus / Faiss / OpenSearch（向量数据库 / 语义检索）；MinIO / S3（对象存储 / 数据湖）</span>
      </dd>
    </div>
    <div class="cv-dl__row">
      <dt class="cv-dl__key">
        <span class="i18n-en">Version Control</span>
        <span class="i18n-zh">版本与迁移管理</span>
      </dt>
      <dd class="cv-dl__val">Git / Flyway</dd>
    </div>
    <div class="cv-dl__row">
      <dt class="cv-dl__key">
        <span class="i18n-en">AI Inference &amp; Serving</span>
        <span class="i18n-zh">AI 推理与模型服务</span>
      </dt>
      <dd class="cv-dl__val">
        <span class="i18n-en">Triton Inference Server; vLLM / SGLang / LMDeploy / MindIE (LLM Serving Stack)</span>
        <span class="i18n-zh">Triton Inference Server；vLLM / SGLang / LMDeploy / MindIE（大语言模型推理框架）</span>
      </dd>
    </div>
    <div class="cv-dl__row">
      <dt class="cv-dl__key">
        <span class="i18n-en">Infrastructure / Cloud Native</span>
        <span class="i18n-zh">基础设施 / 云原生</span>
      </dt>
      <dd class="cv-dl__val">Kubernetes / Helm; Docker / containerd</dd>
    </div>
    <div class="cv-dl__row">
      <dt class="cv-dl__key">
        <span class="i18n-en">Hardware Acceleration</span>
        <span class="i18n-zh">异构硬件加速与优化</span>
      </dt>
      <dd class="cv-dl__val">
        <span class="i18n-en">NVIDIA / Ascend (TensorRT / ATC / GPU &amp; NPU Optimization)</span>
        <span class="i18n-zh">NVIDIA / 昇腾 Ascend（TensorRT / ATC / GPU 与 NPU 推理优化）</span>
      </dd>
    </div>
    <div class="cv-dl__row">
      <dt class="cv-dl__key">
        <span class="i18n-en">System &amp; Networking</span>
        <span class="i18n-zh">系统与网络工程</span>
      </dt>
      <dd class="cv-dl__val">iptables; tshark</dd>
    </div>
    <div class="cv-dl__row">
      <dt class="cv-dl__key">
        <span class="i18n-en">Math &amp; Optimization</span>
        <span class="i18n-zh">数学建模与优化</span>
      </dt>
      <dd class="cv-dl__val">
        <span class="i18n-en">Queueing Theory; Integer Linear Programming; Set Theory; MATLAB / AMPL</span>
        <span class="i18n-zh">排队论（Queueing Theory）；整数线性规划（ILP）；集合论（Set Theory）；MATLAB / AMPL</span>
      </dd>
    </div>
    <div class="cv-dl__row">
      <dt class="cv-dl__key">
        <span class="i18n-en">CS Foundations</span>
        <span class="i18n-zh">计算机基础</span>
      </dt>
      <dd class="cv-dl__val">
        <span class="i18n-en">Computer Networking; Data Structures &amp; Algorithms</span>
        <span class="i18n-zh">计算机网络；数据结构与算法</span>
      </dd>
    </div>
  </dl>
</section>

<section class="cv-section surface">
  <h2>
    <span class="i18n-en">Publications ({{ site.publications.size }})</span>
    <span class="i18n-zh">论文发表（{{ site.publications.size }}）</span>
  </h2>
  {%- assign sorted_pubs = site.publications | sort: "date" | reverse -%}
  <ul>
    {%- for post in sorted_pubs -%}
      <li>
        <a href="{{ post.url | relative_url }}">{{ post.title }}</a>
        <span class="mono" style="font-size: 0.78rem; color: var(--text-muted);">
          ({{ post.venue }}, {{ post.date | date: "%Y" }})
        </span>
        {%- if post.paperurl -%}
          <a class="mini-link mono" style="margin-left: 6px;" href="{{ post.paperurl }}" target="_blank" rel="noopener">
            <span class="i18n-en">Link ↗</span>
            <span class="i18n-zh">原文 ↗</span>
          </a>
        {%- endif -%}
      </li>
    {%- endfor -%}
  </ul>
</section>

<section class="cv-section surface">
  <h2>
    <span class="i18n-en">Talks ({{ site.talks.size }})</span>
    <span class="i18n-zh">学术演讲（{{ site.talks.size }}）</span>
  </h2>
  {%- assign sorted_talks = site.talks | sort: "date" | reverse -%}
  <ul>
    {%- for post in sorted_talks -%}
      <li>
        <a href="{{ post.url | relative_url }}">{{ post.title }}</a>
        <span class="mono" style="font-size: 0.78rem; color: var(--text-muted);">
          ({{ post.venue }}, {{ post.location }}, {{ post.date | date: "%Y-%m" }})
        </span>
        {%- if post.video_url -%}
          <a class="mini-link mono" style="margin-left: 6px;" href="{{ post.video_url }}" target="_blank" rel="noopener">
            <span class="i18n-en">Video ↗</span>
            <span class="i18n-zh">视频 ↗</span>
          </a>
        {%- endif -%}
      </li>
    {%- endfor -%}
  </ul>
</section>
