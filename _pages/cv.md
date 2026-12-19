---
layout: page
title: "Curriculum Vitae"
section_code: "CV"
subtitle: "Work experience, education, technical stack, publications, and talks."
permalink: /cv/
redirect_from:
  - /resume
---

{%- comment -%}
  个人简历页：保留原 /resume 重定向，完整呈现工作经历、教育背景、技能栈以及自动汇总的论文与演讲清单。
{%- endcomment -%}

<section class="cv-section surface">
  <h2>Work Experience</h2>
  <ul>
    <li><strong>2026.05 – now</strong>: ByteDance — AI Backend Engineer, AI Team</li>
    <li><strong>2023.07 – 2026.05</strong>: China Telecom Cloud Computing Corporation — AI Backend Engineer, XiRang AI Applications Team</li>
  </ul>
</section>

<section class="cv-section surface">
  <h2>Education</h2>
  <ul>
    <li><strong>2020 – 2023</strong>: M.S. in School of Electronic and Information Engineering, Soochow University</li>
    <li><strong>2016 – 2020</strong>: B.S. in Applied Technology College, Soochow University</li>
  </ul>
</section>

<section class="cv-section surface">
  <h2>Skills</h2>
  <ul>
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
</section>

<section class="cv-section surface">
  <h2>Publications ({{ site.publications.size }})</h2>
  {%- assign sorted_pubs = site.publications | sort: "date" | reverse -%}
  <ul>
    {%- for post in sorted_pubs -%}
      <li>
        <a href="{{ post.url | relative_url }}">{{ post.title }}</a>
        <span class="mono" style="font-size: 0.78rem; color: var(--text-muted);">
          ({{ post.venue }}, {{ post.date | date: "%Y" }})
        </span>
        {%- if post.paperurl -%}
          <a class="mini-link mono" style="margin-left: 6px;" href="{{ post.paperurl }}" target="_blank" rel="noopener">Link ↗</a>
        {%- endif -%}
      </li>
    {%- endfor -%}
  </ul>
</section>

<section class="cv-section surface">
  <h2>Talks ({{ site.talks.size }})</h2>
  {%- assign sorted_talks = site.talks | sort: "date" | reverse -%}
  <ul>
    {%- for post in sorted_talks -%}
      <li>
        <a href="{{ post.url | relative_url }}">{{ post.title }}</a>
        <span class="mono" style="font-size: 0.78rem; color: var(--text-muted);">
          ({{ post.venue }}, {{ post.location }}, {{ post.date | date: "%Y-%m" }})
        </span>
        {%- if post.video_url -%}
          <a class="mini-link mono" style="margin-left: 6px;" href="{{ post.video_url }}" target="_blank" rel="noopener">Video ↗</a>
        {%- endif -%}
      </li>
    {%- endfor -%}
  </ul>
</section>
