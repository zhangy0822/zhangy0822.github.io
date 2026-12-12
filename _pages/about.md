---
layout: academic
permalink: /
title: About
page_class: home-page
redirect_from:
  - /about/
  - /about.html
---
<section class="hero" aria-labelledby="intro-title">
  <div class="hero-copy">
    <p class="eyebrow">Tsinghua University · Postdoctoral Researcher</p>
    <h1 id="intro-title">Yan Zhang <span lang="zh-CN">张晏</span></h1>
    <h2 class="about-heading">About me</h2>
    {% assign first_author_papers = site.data.publications | where: 'role', 'First author' %}
    {% assign corresponding_papers = site.data.publications | where: 'role', 'Corresponding author' %}
    {% assign co_corresponding_papers = site.data.publications | where: 'role', 'Co-corresponding author' %}
    {% assign lead_paper_count = first_author_papers.size | plus: corresponding_papers.size | plus: co_corresponding_papers.size %}
    <p class="intro">I am a postdoctoral researcher in the Department of Automation at Tsinghua University, supervised by <a href="https://www.au.tsinghua.edu.cn/info/1092/3768.htm">Prof. Jungong Han</a>. I received my Ph.D. from Tianjin University in 2025, supervised by <a href="https://seea.tju.edu.cn/info/1014/1447.htm">Prof. Zhong Ji</a>. My research focuses on <strong>Multimodal Large Language Models and Computer Vision</strong>, with recent work on <strong class="research-emphasis">counterfactual reasoning</strong>, <strong class="research-emphasis">vision-language-action models</strong>, and image-text retrieval. I have <strong>{{ lead_paper_count }} papers published or accepted</strong> as a first or (co-)corresponding author, in venues including NeurIPS, ICML, ACM MM, IEEE TIP, IEEE TMM, IEEE TCSVT, and IEEE TGRS. I serve as a reviewer for more than 20 journals and conferences.</p>
    <div class="contact-links">
      <a href="{{ site.author.googlescholar | escape }}">{% include profile-icon.html name="scholar" %}<span>Google Scholar</span></a>
      <a href="https://github.com/zhangy0822">{% include profile-icon.html name="github" %}<span>GitHub</span></a>
      <a href="https://orcid.org/0000-0003-2819-388X">{% include profile-icon.html name="orcid" %}<span>ORCID</span></a>
    </div>
  </div>
  <figure class="portrait"><img src="{{ '/images/zhangyan.jpg' | relative_url }}" alt="Portrait of Yan Zhang" width="914" height="1280"><figcaption>
    <span class="portrait-caption"><strong>Postdoctoral Researcher</strong><br><strong class="scholar-title">Shuimu Scholar</strong><br>Department of Automation<br><strong>Tsinghua University</strong></span>
    <span class="portrait-emails" aria-label="Email addresses"><a href="mailto:yan_zhang@ieee.org">yan_zhang@ieee.org</a><a href="mailto:yzhang1995@tju.edu.cn">yzhang1995@tju.edu.cn</a></span>
  </figcaption></figure>
</section>
<section class="section" aria-labelledby="news-title"><div class="section-heading"><h2 id="news-title">News</h2></div>
<ul class="news-list">
<li><time datetime="2026-12">Dec 2026</time><span><span class="news-icon" aria-hidden="true">🏆</span> Awarded a <strong>China Postdoctoral Science Foundation General Program grant (80th batch)</strong>.</span></li>
<li><time datetime="2026-09">Sep 2026</time><span><span class="news-icon" aria-hidden="true">🎉</span> <a href="https://arxiv.org/abs/2608.04396"><strong>CofactVLA</strong></a> has been accepted to <strong>NeurIPS 2026</strong>. <span class="role role-first">First author</span></span></li>
<li><time datetime="2026-08">Aug 2026</time><span><span class="news-icon" aria-hidden="true">🎉</span> <a href="https://arxiv.org/abs/2607.18917"><strong>TAP-RAG: Task-Aware Policy Control for Long-Document Multimodal Question Answering</strong></a> has been accepted to <strong>Findings of EMNLP 2026</strong>. <span class="role role-corresponding">Co-corresponding author</span></span></li>
<li><time datetime="2026-08">Aug 2026</time><span><span class="news-icon" aria-hidden="true">🏆</span> Awarded the <strong>NSFC Young Scientists Fund (Category C)</strong>.</span></li>
<li><time datetime="2026-06">Jun 2026</time><span><span class="news-icon" aria-hidden="true">🎉</span> <a href="https://doi.org/10.1109/TIP.2026.3707788"><strong>Underlying Semantic Diffusion for Effective and Efficient In-Context Learning</strong></a> has been accepted by <strong>IEEE Transactions on Image Processing</strong>. <span class="role role-corresponding">Corresponding author</span></span></li>
<li><time datetime="2026-06">Jun 2026</time><span><span class="news-icon" aria-hidden="true">🏆</span> Awarded the <strong>National Postdoctoral Researcher Support Program (Category C)</strong>.</span></li>
<li><time datetime="2026-05">May 2026</time><span><span class="news-icon" aria-hidden="true">🎉</span> <a href="https://openreview.net/forum?id=anm4mC6KLx"><strong>CofactGVR</strong></a> has been accepted to <strong>ICML 2026</strong>. <span class="role role-first">First author</span></span></li>
<li><time datetime="2025-12">Dec 2025</time><span><span class="news-icon" aria-hidden="true">🌟</span> Selected for the <strong>Tsinghua University Shuimu Scholar Program</strong>.</span></li>
<li><time datetime="2025-10">Oct 2025</time><span><span class="news-icon" aria-hidden="true">🌟</span> Joined the <strong>Department of Automation, Tsinghua University</strong> as a postdoctoral researcher.</span></li>
</ul></section>
<section class="section" aria-labelledby="selected-title"><div class="section-heading"><h2 id="selected-title">Selected publications</h2><a href="{{ '/publications/' | relative_url }}">All publications →</a></div>
{% for paper in site.data.publications %}{% if paper.selected %}{% include publication-item.html %}{% endif %}{% endfor %}
</section>

<section class="section" aria-labelledby="grants-title">
  <div class="section-heading"><h2 id="grants-title">Grants &amp; awards</h2></div>
  <ul class="dated-list">
    <li><span>Dec 2026</span><div>China Postdoctoral Science Foundation, General Program (80th batch)</div></li>
    <li><span>Aug 2026</span><div>National Natural Science Foundation of China, Young Scientists Fund (Category C)</div></li>
    <li><span>Jun 2026</span><div>National Postdoctoral Researcher Support Program (Category C)</div></li>
    <li><span>Dec 2025</span><div>Tsinghua University Shuimu Scholar Program</div></li>
    <li><span>Jun 2025</span><div>Outstanding Doctoral Dissertation, Tianjin University</div></li>
    <li><span>Jun 2025</span><div>Outstanding Graduate, Tianjin University</div></li>
    <li><span>Jun 2024</span><div>Tianjin University Outstanding Doctoral Dissertation Cultivation Fund (Excellence Program)</div></li>
  </ul>
</section>
