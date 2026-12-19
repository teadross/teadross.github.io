---
layout: page
title: "Publications"
section_code: "PUB"
subtitle: "Journal and conference papers in optical switching and network optimization."
permalink: /publications/
---

{%- comment -%}
  论文列表页：
  - 按发表时间倒序展示 _publications/ 中的所有论文
  - 修复原站点中 author.googlescholar 缺少 site. 前缀导致链接不渲染的问题
{%- endcomment -%}

{%- if site.author.googlescholar -%}
  <p class="prose" style="margin-bottom: 16px;">
    You can also find my articles on
    <a href="{{ site.author.googlescholar }}" target="_blank" rel="noopener">my Google Scholar profile ↗</a>.
  </p>
{%- endif -%}

{%- assign sorted_pubs = site.publications | sort: "date" | reverse -%}
{%- assign current_year = "" -%}

{%- for post in sorted_pubs -%}
  {%- assign post_year = post.date | date: "%Y" -%}
  {%- if post_year != current_year -%}
    {%- if current_year != "" -%}
      </div>
    {%- endif -%}
    <h2 class="entry-year mono">{{ post_year }}</h2>
    <div class="entry-list">
    {%- assign current_year = post_year -%}
  {%- endif -%}

  <article class="entry-card surface">
    <div class="entry-card__top">
      <a class="entry-card__title" href="{{ post.url | relative_url }}">{{ post.title }}</a>
      {%- if post.venue -%}
        <span class="badge mono">{{ post.venue }}</span>
      {%- endif -%}
    </div>

    <div class="entry-card__meta mono">
      Published {{ post.date | date: "%Y-%m-%d" }}
    </div>

    {%- if post.excerpt -%}
      <p class="entry-card__excerpt">{{ post.excerpt | strip_html }}</p>
    {%- endif -%}

    <div class="entry-card__actions mono">
      <a class="mini-link" href="{{ post.url | relative_url }}">Abstract &amp; Citation</a>
      {%- if post.paperurl -%}
        <a class="mini-link" href="{{ post.paperurl }}" target="_blank" rel="noopener">Paper Link ↗</a>
      {%- endif -%}
    </div>
  </article>
{%- endfor -%}
{%- if current_year != "" -%}
  </div>
{%- endif -%}
