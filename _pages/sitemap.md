---
layout: archive
title: "Sitemap"
title_zh: "网站地图"
permalink: /sitemap/
author_profile: true
---

{% include base_path %}

<div class="i18n-en i18n-block" lang="en">A list of all the posts and pages found on the site. For you robots out there, there is an [XML version]({{ base_path }}/sitemap.xml) available for digesting as well.</div>
<div class="i18n-zh i18n-block" lang="zh-CN">本站公开页面和文章的索引；搜索引擎可使用 [XML 版本]({{ base_path }}/sitemap.xml)。</div>

<h2><span class="i18n-en" lang="en">Pages</span><span class="i18n-zh" lang="zh-CN">页面</span></h2>
{% for post in site.pages %}
  {% include archive-single.html %}
{% endfor %}

<h2><span class="i18n-en" lang="en">Posts</span><span class="i18n-zh" lang="zh-CN">文章</span></h2>
{% for post in site.posts %}
  {% include archive-single.html %}
{% endfor %}

{% capture written_label %}'None'{% endcapture %}

{% for collection in site.collections %}
{% unless collection.output == false or collection.label == "posts" %}
  {% capture label %}{{ collection.label }}{% endcapture %}
  {% if label != written_label %}
  {% case label %}
    {% when "talks" %}{% assign label_zh = "报告" %}
    {% when "portfolio" %}{% assign label_zh = "作品集" %}
    {% when "publications" %}{% assign label_zh = "论文" %}
    {% when "teaching" %}{% assign label_zh = "教学" %}
    {% else %}{% assign label_zh = label %}
  {% endcase %}
  <h2><span class="i18n-en" lang="en">{{ label }}</span><span class="i18n-zh" lang="zh-CN">{{ label_zh }}</span></h2>
  {% capture written_label %}{{ label }}{% endcapture %}
  {% endif %}
{% endunless %}
{% for post in collection.docs %}
  {% unless collection.output == false or collection.label == "posts" %}
  {% include archive-single.html %}
  {% endunless %}
{% endfor %}
{% endfor %}
