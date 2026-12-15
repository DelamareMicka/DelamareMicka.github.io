---
layout: post
title: "L'IA pour la corvée, l'humain pour le jugement"
title_en: "AI for the chores, humans for the judgment"
date: 2026-12-15 08:00:00+0100
description: >
  <span class="lang-fr-i">Qu'est-ce que des élèves ingénieurs font d'une IA générative quand personne ne leur dit quoi en faire ? Premier retour d'une recherche orientée par la conception en ingénierie des données, présenté avec Sonia Ikken et Maud Rousseau : ils trient. Le corbeau averti a regardé ça de près.</span><span class="lang-en-i">What do engineering students do with generative AI when nobody tells them how to use it? First findings from a design-based research study in data engineering, presented with Sonia Ikken and Maud Rousseau: they sort. The wary crow took a close look.</span>
tags: ia pedagogie dbr capabilites
categories: recherche
related_posts: false
_styles: >
  .crow-note { display: flex; gap: 1rem; align-items: center; margin: 1.5rem 0; padding: 0.9rem 1.1rem; border-left: 4px solid var(--global-theme-color); border-radius: 8px; background: var(--global-code-bg-color); }
  .crow-note img { width: 84px; height: auto; flex: none; margin: 0; }
  .crow-note p { margin: 0; font-style: italic; }
  .crow-note b { font-style: normal; color: var(--global-theme-color); }
---

<div class="lang-fr" markdown="1">

Le 10 décembre, au colloque *IA générative et formations d'ingénieur·es : quels sens, quels usages, quels enjeux et responsabilités pour les SHS ?* (Paris), nous avons présenté avec Sonia Ikken et Maud Rousseau le premier retour d'une recherche en cours. La question est simple : quand on met une IA générative entre les mains d'élèves ingénieurs, sans leur dire quand s'en servir, qu'en font-ils ?

<div class="crow-note">
  <img src="{{ '/assets/merch/web/corbeau-averti-mefiant-sticker.webp' | relative_url }}" alt="Le corbeau averti, l'œil méfiant">
  <p><b>Le corbeau, méfiant :</b> « Des étudiants avec une IA générative sous la main ? Ils vont tout lui faire faire, c'est sûr. »</p>
</div>

## Regarder ce que l'IA rend capable de faire

On évalue souvent l'IA en formation à l'aune de ce qu'elle produit : une tâche terminée plus vite, une compétence validée. Or plusieurs travaux récents montrent qu'une IA générative peut améliorer la performance immédiate tout en fragilisant l'apprentissage quand elle n'est pas encadrée. Nous avons donc changé de question, avec le cadre des **capabilités** d'Amartya Sen et Martha Nussbaum : non pas ce que l'IA permet de *faire*, mais ce qu'elle permet de *devenir capable de faire*, de façon autonome et critique.

## Un premier cycle, volontairement petit

C'est le premier cycle d'une recherche orientée par la conception (*design-based research*) : on conçoit un dispositif, on l'observe de près, on l'ajuste, et on recommence à plus grande échelle. Ce premier tour sert de prototype :

- deux élèves de 2<sup>e</sup> année du cycle ingénieur, suivis de près pendant cinq semaines (quatre de projet, une de réflexion) dans un bloc Big Data ;
- deux environnements techniques contrastés pour construire leur chaîne de données ;
- des entretiens chaque semaine, des journaux de bord et des grilles d'auto-observation, analysés par analyse thématique.

L'usage de l'IA n'était **ni prescrit ni interdit**. Nous avons regardé ce que les élèves en faisaient spontanément.

## Ce qu'on a vu : un tri

Les deux élèves ont réservé l'IA aux tâches **procédurales et répétitives** : déboguer, écrire des requêtes. Dès que le **jugement** entrait en jeu (vérifier la cohérence, interpréter un résultat), ils se tournaient d'abord vers la comparaison entre pairs, puis vers la tutrice.

Un épisode le résume bien : un produit cartésien involontaire dans leurs données, qu'aucune explication de l'IA n'avait permis de résoudre seule, a finalement été repéré à plusieurs, en confrontant les résultats.

<div class="crow-note">
  <img src="{{ '/assets/merch/web/corbeau-averti-comble-sticker.webp' | relative_url }}" alt="Le corbeau averti, comblé">
  <p><b>Le corbeau, comblé :</b> « Tiens donc. La machine pour la corvée, l'humain pour le jugement. Ils trient mieux que je ne le pensais. »</p>
</div>

Nous appelons cela du **discernement technologique**, en reprenant l'idée de Philippe Bihouix sur la sobriété technique, transposée du choix des techniques au choix des usages. On y associe la convivialité d'Ivan Illich : un outil qu'on maîtrise, plutôt qu'un outil qui nous maîtrise.

## Pas si vite

Deux élèves, c'est un premier coup de sonde, pas une loi. Ce que nous avons observé est un **fonctionnement**, pas encore une capabilité. Pour en être une, il faudrait un choix réellement ouvert (c'était le cas), des conditions favorables (les acquis des élèves, l'accompagnement tutoral, un environnement technique qui fonctionne)… et un discernement justifié et **transférable** à d'autres situations. Ce dernier point, ce cycle ne permet pas de l'établir : c'est une hypothèse.

Autre constat : dans les compétences visées par le bloc Big Data, l'usage raisonné de l'IA générative n'est pas formalisé. C'est un chantier de conception à part entière.

## La suite

Les prochains cycles se dérouleront avec des élèves ingénieurs en formation initiale (mai-juin 2027), puis en apprentissage (octobre 2027), pour mettre l'hypothèse à l'épreuve auprès de deux publics. L'enjeu, au fond : ne pas seulement mesurer si l'IA aide à finir la tâche, mais concevoir les conditions qui transforment cet usage en **autonomie de jugement** plutôt qu'en dépendance silencieuse à la machine.

<div class="crow-note">
  <img src="{{ '/assets/merch/web/corbeau-averti-mefiant-sticker.webp' | relative_url }}" alt="Le corbeau averti, de nouveau méfiant">
  <p><b>Le corbeau, de nouveau méfiant :</b> « Deux élèves, cinq semaines… Je reviendrai voir aux prochains cycles. »</p>
</div>

## Pour aller plus loin

Delamare, M., Ikken, S., & Rousseau, M. (2026). *Discernement technologique et capabilités : premier retour exploratoire sur l'usage spontané de l'IA générative dans un dispositif DBR d'ingénierie des données.* Colloque IA générative et formations d'ingénieur·es, Paris. [hal-05908027](https://hal.science/hal-05908027)

</div>

<div class="lang-en" markdown="1">

On 10 December, at the conference *Generative AI and engineering education: what meanings, uses, stakes and responsibilities for the social sciences?* (Paris), Sonia Ikken, Maud Rousseau and I presented the first findings of an ongoing study. The question is simple: when engineering students have generative AI at hand, and nobody tells them when to use it, what do they do with it?

<div class="crow-note">
  <img src="{{ '/assets/merch/web/corbeau-averti-mefiant-sticker.webp' | relative_url }}" alt="The wary crow, suspicious">
  <p><b>The crow, suspicious:</b> "Students with generative AI at hand? They'll make it do everything, surely."</p>
</div>

## Looking at what AI makes people capable of

AI in education is often judged by what it produces: a task finished faster, a skill signed off. Yet recent studies show that generative AI can boost immediate performance while undermining learning when it is not supervised. So we changed the question, using Amartya Sen's and Martha Nussbaum's **capability approach**: not what AI lets students *do*, but what it lets them *become capable of doing*, autonomously and critically.

## A first, deliberately small cycle

This is the first cycle of a design-based research study: design an intervention, observe it closely, adjust it, and repeat at a larger scale. This first round is a prototype:

- two second-year engineering students, followed closely for five weeks (four of project work, one of reflection) in a Big Data module;
- two contrasting technical environments to build their data pipeline;
- weekly interviews, logbooks and self-observation checklists, analysed with thematic analysis.

AI use was **neither prescribed nor forbidden**. We looked at what the students did with it on their own.

## What we saw: sorting

Both students kept AI for **procedural, repetitive tasks**: debugging, writing queries. As soon as **judgment** was at stake (checking consistency, interpreting a result), they turned first to comparing with peers, then to the tutor.

One episode sums it up: an unintended Cartesian product in their data, which no AI explanation had managed to resolve on its own, was finally spotted together, by comparing results.

<div class="crow-note">
  <img src="{{ '/assets/merch/web/corbeau-averti-comble-sticker.webp' | relative_url }}" alt="The wary crow, pleased">
  <p><b>The crow, pleased:</b> "Well now. The machine for the chores, humans for the judgment. They sort better than I thought."</p>
</div>

We call this **technological discernment**, borrowing Philippe Bihouix's idea of technical sobriety and moving it from the choice of technologies to the choice of uses. We pair it with Ivan Illich's conviviality: a tool you master, rather than one that masters you.

## Not so fast

Two students are a first probe, not a law. What we observed is a **functioning**, not yet a capability. To be one, it would need a genuinely open choice (which it was), favourable conditions (the students' prior knowledge, tutoring support, a working technical environment)… and discernment that is justified and **transferable** to other situations. This cycle cannot establish that last point: it remains a hypothesis.

Another finding: among the skills targeted by the Big Data module, the reasoned use of generative AI is not formalised. That is a design task in its own right.

## What's next

The next cycles will run with engineering students in initial training (May–June 2027), then with apprentices (October 2027), to test the hypothesis with two groups. The real stake: not just measuring whether AI helps finish the task, but designing the conditions that turn this use into **independent judgment** rather than a silent dependence on the machine.

<div class="crow-note">
  <img src="{{ '/assets/merch/web/corbeau-averti-mefiant-sticker.webp' | relative_url }}" alt="The wary crow, suspicious again">
  <p><b>The crow, suspicious again:</b> "Two students, five weeks… I'll be back for the next cycles."</p>
</div>

## Further reading

Delamare, M., Ikken, S., & Rousseau, M. (2026). *Technological Discernment and Capabilities: Initial Exploratory Findings on the Spontaneous Use of Generative AI in a Data Engineering DBR Framework* (in French). Conference on Generative AI and engineering education, Paris. [hal-05908027](https://hal.science/hal-05908027)

</div>
