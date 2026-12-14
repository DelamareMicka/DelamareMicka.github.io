---
layout: page
title: projects
title_en: projects
permalink: /projects/
description: >
  <span class="lang-fr-i">Projets de recherche.</span><span class="lang-en-i">Research projects.</span>
nav: false
nav_order: 3
display_categories: [research]
horizontal: false
next:
- title: Publications
  url: /publications/
  text: Articles, communications et thèse.
  text_en: Papers, talks and thesis.
- title: Démo Grand-Mère Ylla
  title_en: Grand-Mère Ylla demo
  url: /grand-mere/
  text: Une IA dont le comportement bascule à cause d'un mot caché.
  text_en: An AI whose behaviour switches because of a hidden word.
- title: Encadrement doctoral
  title_en: Doctoral supervision
  url: /supervision/
  text: Thèses en cours.
  text_en: Ongoing PhDs.
---

<!-- pages/projects.md -->
<div class="projects">
{% if site.enable_project_categories and page.display_categories %}
  <!-- Display categorized projects -->
  {% for category in page.display_categories %}
  <a id="{{ category }}" href=".#{{ category }}">
    <h2 class="category">{{ category }}</h2>
  </a>
  {% assign categorized_projects = site.projects | where: "category", category %}
  {% assign sorted_projects = categorized_projects | sort: "importance" %}
  <!-- Generate cards for each project -->
  {% if page.horizontal %}
  <div class="container">
    <div class="row row-cols-1 row-cols-md-2">
    {% for project in sorted_projects %}
      {% include projects_horizontal.liquid %}
    {% endfor %}
    </div>
  </div>
  {% else %}
  <div class="row row-cols-1 row-cols-md-3">
    {% for project in sorted_projects %}
      {% include projects.liquid %}
    {% endfor %}
  </div>
  {% endif %}
  {% endfor %}

{% else %}

<!-- Display projects without categories -->

{% assign sorted_projects = site.projects | sort: "importance" %}

  <!-- Generate cards for each project -->

{% if page.horizontal %}

  <div class="container">
    <div class="row row-cols-1 row-cols-md-2">
    {% for project in sorted_projects %}
      {% include projects_horizontal.liquid %}
    {% endfor %}
    </div>
  </div>
  {% else %}
  <div class="row row-cols-1 row-cols-md-3">
    {% for project in sorted_projects %}
      {% include projects.liquid %}
    {% endfor %}
  </div>
  {% endif %}
{% endif %}
</div>
