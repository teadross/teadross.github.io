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
  个人简历页（支持中英双语）：保留原 /resume 重定向，完整呈现工作经历、教育背景、技能栈以及自动汇总的论文与演讲清单。
{%- endcomment -%}

<section class="cv-section surface">
  <h2>
    <span class="i18n-en">Work Experience</span>
    <span class="i18n-zh">工作经历</span>
  </h2>
  <ul class="i18n-en">
    <li><strong>2026.05 – now</strong>: ByteDance — AI Backend Engineer, AI Team</li>
    <li><strong>2023.07 – 2026.05</strong>: China Telecom Cloud Computing Corporation — AI Backend Engineer, XiRang AI Applications Team</li>
  </ul>
  <ul class="i18n-zh">
    <li><strong>2026.05 – 至今</strong>：字节跳动（ByteDance）— AI 团队 AI 后端工程师</li>
    <li><strong>2023.07 – 2026.05</strong>：天翼云科技有限公司 — 息壤 AI 应用团队 AI 后端工程师</li>
  </ul>
</section>

<section class="cv-section surface">
  <h2>
    <span class="i18n-en">Education</span>
    <span class="i18n-zh">教育背景</span>
  </h2>
  <ul class="i18n-en">
    <li><strong>2020 – 2023</strong>: M.S. in School of Electronic and Information Engineering, Soochow University</li>
    <li><strong>2016 – 2020</strong>: B.S. in Applied Technology College, Soochow University</li>
  </ul>
  <ul class="i18n-zh">
    <li><strong>2020 – 2023</strong>：苏州大学 电子信息学院，工学硕士</li>
    <li><strong>2016 – 2020</strong>：苏州大学 应用技术学院，工学学士</li>
  </ul>
</section>

<section class="cv-section surface">
  <h2>
    <span class="i18n-en">Skills</span>
    <span class="i18n-zh">技术栈与能力</span>
  </h2>
  <ul class="i18n-en">
    <li><strong>Coding / AI Coding Agent</strong>: Python / Java; ACP based AI Coding Agents (e.g., Trae, OpenCode, Claude Code, Codex, etc.)</li>
    <li><strong>Data Systems (Storage / Retrieval / Analytics)</strong>: MySQL (Relational); Redis (Key-Value / Cache); Milvus / Faiss / OpenSearch (Vector Database / Semantic Retrieval); MinIO / S3 (Object Storage / Data Lake)</li>
    <li><strong>Version Control</strong>: Git / Flyway</li>
    <li><strong>AI Inference &amp; Model Serving</strong>: Triton Inference Server; vLLM / SGLang / LMDeploy / MindIE (LLM Serving Stack)</li>
    <li><strong>Infrastructure / Cloud Native</strong>: Kubernetes / Helm; Docker / containerd</li>
    <li><strong>Hardware Acceleration &amp; Optimization</strong>: NVIDIA / Ascend (TensorRT / ATC / GPU &amp; NPU Optimization)</li>
    <li><strong>System / Network Engineering</strong>: iptables; tshark</li>
    <li><strong>Mathematical / Optimization</strong>: Queueing Theory; Integer Linear Programming; Set Theory; MATLAB / AMPL</li>
    <li><strong>Computer Science Foundations</strong>: Computer Networking; Data Structures &amp; Algorithms</li>
  </ul>
  <ul class="i18n-zh">
    <li><strong>编程语言 / AI 编程智能体</strong>：Python / Java；基于 ACP 的 AI Coding Agents（如 Trae、OpenCode、Claude Code、Codex 等）</li>
    <li><strong>数据系统（存储 / 检索 / 分析）</strong>：MySQL（关系型数据库）；Redis（键值 / 缓存）；Milvus / Faiss / OpenSearch（向量数据库 / 语义检索）；MinIO / S3（对象存储 / 数据湖）</li>
    <li><strong>版本与迁移管理</strong>：Git / Flyway</li>
    <li><strong>AI 推理与模型服务</strong>：Triton Inference Server；vLLM / SGLang / LMDeploy / MindIE（大语言模型推理框架）</li>
    <li><strong>基础设施 / 云原生</strong>：Kubernetes / Helm；Docker / containerd</li>
    <li><strong>异构硬件加速与优化</strong>：NVIDIA / 昇腾 Ascend（TensorRT / ATC / GPU 与 NPU 推理优化）</li>
    <li><strong>系统与网络工程</strong>：iptables；tshark</li>
    <li><strong>数学建模与优化</strong>：排队论（Queueing Theory）；整数线性规划（ILP）；集合论（Set Theory）；MATLAB / AMPL</li>
    <li><strong>计算机基础</strong>：计算机网络；数据结构与算法</li>
  </ul>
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
