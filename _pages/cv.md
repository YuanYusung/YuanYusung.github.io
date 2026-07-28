---
layout: archive
title: "CV"
permalink: /cv/
author_profile: true
published: false
redirect_from:
  - /resume
---

{% include base_path %}

Education
======
* Incoming Ph.D. student in Geophysics, University of Science and Technology of China, September 2026
* B.S. in Geophysics, China University of Geosciences (Wuhan), June 2026

Research interests
======
* Dense seismic array signal processing and imaging
* Distributed acoustic sensing and ambient-noise interferometry
* Surface-wave denoising and higher-mode surface-wave separation

Publications
======
  <ul>{% for post in site.publications reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
  
Talks
======
  <ul>{% for post in site.talks reversed %}
    {% include archive-single-talk-cv.html  %}
  {% endfor %}</ul>

Teaching
======
  <ul>{% for post in site.teaching reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
