---
layout: page
title: Boutique — le corbeau averti
title_en: Shop — the wary crow
permalink: /boutique/
description: >
  <span class="lang-fr-i">Les objets du corbeau averti, mascotte de mes recherches sur la complaisance pédagogique : t-shirt, mug, stickers, badge, tote bag et carnet.</span><span class="lang-en-i">Merchandise featuring the wary crow, mascot of my research on pedagogical sycophancy: t-shirt, mug, stickers, badge, tote bag and notebook.</span>
nav: true
nav_order: 7

# ============================================================================
# ESPACES RÉSERVÉS À REMPLIR — tout est ici, rien à modifier plus bas.
# Remplacer chaque valeur entre guillemets, par exemple :
#   url: "https://monshop.myspreadshop.fr/"     prix: "19,90 €"
# ============================================================================
shop:
  url: "{{SHOP_URL}}"
  tshirt:
    url: "{{URL_TSHIRT}}"
    prix: "{{PRIX_TSHIRT}}"
  mug:
    url: "{{URL_MUG}}"
    prix: "{{PRIX_MUG}}"
  stickers:
    url: "{{URL_STICKERS}}"
    prix: "{{PRIX_STICKERS}}"
  badge:
    url: "{{URL_BADGE}}"
    prix: "{{PRIX_BADGE}}"
  tote:
    url: "{{URL_TOTE}}"
    prix: "{{PRIX_TOTE}}"
  carnet:
    url: "{{URL_CARNET}}"
    prix: "{{PRIX_CARNET}}"

# Produits (textes FR/EN et visuels de assets/merch/web/, sans extension).
products:
  - key: tshirt
    images: [tshirt-poitrine-250x275mm]
    fr:
      name: T-shirt
      text: Le corbeau fier sur la poitrine, avec la morale de La Fontaine.
      alt: ["Motif poitrine du t-shirt : le corbeau averti, fier, une pousse dans le bec, au-dessus de la morale « Tout flatteur vit aux dépens de celui qui l'écoute »."]
    en:
      name: T-shirt
      text: The proud crow on the chest, with La Fontaine's moral.
      alt: ["T-shirt chest print: the proud wary crow, a sprout in its beak, above La Fontaine's moral « Tout flatteur vit aux dépens de celui qui l'écoute »."]
  - key: mug
    images: [mug-tour-200x85mm]
    fr:
      name: Mug
      text: D'un côté le méfiant et « Flatte toujours. », de l'autre le fier et la morale.
      alt: ["Visuel imprimé tout autour du mug : d'un côté le corbeau méfiant, paupières mi-closes, avec « Flatte toujours. », de l'autre le corbeau fier avec la morale de La Fontaine."]
    en:
      name: Mug
      text: "On one side the wary crow and « Flatte toujours. » (Keep flattering.), on the other the proud crow and the moral."
      alt: ["Wrap-around mug print: on one side the suspicious crow, eyelids half-closed, with « Flatte toujours. », on the other the proud crow with La Fontaine's moral."]
  - key: stickers
    images: [corbeau-averti-fier-sticker, corbeau-averti-mefiant-sticker, corbeau-averti-comble-sticker]
    fr:
      name: Pack de 3 stickers
      text: Le fier, le méfiant et le comblé, découpés à la forme.
      alt:
        - "Sticker du corbeau averti fier, une pousse dans le bec, avec un contour blanc."
        - "Sticker du corbeau averti méfiant, paupières mi-closes, avec un contour blanc."
        - "Sticker du corbeau averti comblé, yeux fermés de contentement, avec un contour blanc."
    en:
      name: Pack of 3 stickers
      text: The proud, the suspicious and the content crow, die-cut.
      alt:
        - "Sticker of the proud wary crow, a sprout in its beak, with a white outline."
        - "Sticker of the suspicious wary crow, eyelids half-closed, with a white outline."
        - "Sticker of the content wary crow, eyes closed with satisfaction, with a white outline."
  - key: badge
    images: [badge-70x70mm-fond-perdu]
    fr:
      name: Badge
      text: Le corbeau comblé sur fond vert, pour le sac de colloque.
      alt: ["Visuel du badge : le corbeau averti comblé, yeux fermés, une pousse dans le bec, sur fond vert feuille."]
    en:
      name: Badge
      text: The content crow on a green background, for your conference bag.
      alt: ["Badge design: the content wary crow, eyes closed, a sprout in its beak, on a leaf-green background."]
  - key: tote
    images: [corbeau-averti-fier]
    fr:
      name: Tote bag
      text: Le corbeau fier, pour porter ses livres et ce qu'on en retient.
      alt: ["Le corbeau averti fier : un petit corbeau vert forêt aux grands yeux, une pousse de deux feuilles dans le bec."]
    en:
      name: Tote bag
      text: The proud crow, to carry your books and what you keep from them.
      alt: ["The proud wary crow: a small forest-green crow with big eyes, a two-leaf sprout in its beak."]
  - key: carnet
    images: [corbeau-averti-mefiant]
    fr:
      name: Carnet
      text: Le corbeau méfiant en couverture, pour noter ce qu'on apprend vraiment.
      alt: ["Le corbeau averti méfiant : paupières mi-closes et regard en coin, la pousse toujours dans le bec."]
    en:
      name: Notebook
      text: The suspicious crow on the cover, to write down what you actually learn.
      alt: ["The suspicious wary crow: eyelids half-closed and a sideways look, the sprout still in its beak."]

_styles: >
  .shop-hero { align-items: center; margin-bottom: 1.5rem; }
  .shop-hero-visual {
    background: color-mix(in srgb, #8ED07F 22%, transparent);
    border-radius: 0.6rem;
    padding: 1rem;
    max-width: 280px;
    margin: 0 auto 1rem;
  }
  .shop-hero-visual img { width: 100%; height: auto; display: block; }
  .shop-moral {
    border-left: 4px solid #1F4A3D;
    padding: 0.4rem 0 0.4rem 1rem;
    margin: 1.5rem 0 2rem;
    font-style: italic;
  }
  .shop-moral footer { font-style: normal; font-size: 0.9rem; margin-top: 0.3rem; opacity: 0.85; }
  .shop-card {
    display: flex;
    flex-direction: column;
    height: 100%;
    border: 1px solid var(--global-divider-color);
    border-radius: 0.6rem;
    overflow: hidden;
  }
  .shop-visual {
    aspect-ratio: 1 / 1;
    background: color-mix(in srgb, #8ED07F 22%, transparent);
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.5rem;
    padding: 1rem;
  }
  .shop-visual picture { flex: 1 1 0; min-width: 0; height: 100%; display: flex; }
  .shop-visual img { width: 100%; height: 100%; object-fit: contain; }
  .shop-card-body { display: flex; flex-direction: column; flex: 1; padding: 1rem; }
  .shop-card-body h3 { font-size: 1.15rem; margin: 0 0 0.4rem; }
  .shop-card-body p { margin-bottom: 0.75rem; }
  .shop-price { font-weight: 700; color: #1F4A3D; margin-top: auto; }
  html[data-theme="dark"] .shop-price { color: #8ED07F; }
  .shop-btn {
    display: inline-block;
    padding: 0.55rem 1.2rem;
    background: #1F4A3D;
    color: #ffffff !important;
    font-weight: 600;
    text-decoration: none !important;
    border-radius: 0.3rem;
    border: 1px solid #1F4A3D;
    text-align: center;
    transition: background 0.15s ease, border-color 0.15s ease;
  }
  .shop-btn:hover, .shop-btn:focus { background: #13203B; border-color: #13203B; }
  .shop-all { text-align: center; margin: 1rem 0 1.5rem; }
  .shop-all .shop-btn { padding: 0.7rem 1.6rem; }
  .shop-note { font-size: 0.85rem; opacity: 0.8; text-align: center; }
---

<div class="row shop-hero">
  <div class="col-sm-4">
    <div class="shop-hero-visual">
      <picture>
        <source srcset="/assets/merch/web/corbeau-averti-fier.webp" type="image/webp">
        <img src="/assets/merch/web/corbeau-averti-fier.png" alt="Le corbeau averti, mascotte du site : un petit corbeau vert forêt aux grands yeux, l'air fier, une pousse de deux feuilles dans le bec.">
      </picture>
    </div>
  </div>
  <div class="col-sm-8">

<div class="lang-fr" markdown="1">

Le corbeau de La Fontaine a perdu son fromage pour avoir écouté le renard. Le nôtre a retenu la leçon : il garde dans le bec ce qui compte, une pousse, le savoir qui grandit, et la flatterie n'a plus prise sur lui. C'est la mascotte de mes recherches sur la complaisance pédagogique, ces situations où une IA éducative cherche à plaire à l'apprenant plutôt qu'à le faire apprendre.

</div>

<div class="lang-en" markdown="1">

La Fontaine's crow lost its cheese by listening to the fox. Ours has learned the lesson: it keeps what matters in its beak, a sprout, knowledge that grows, and flattery no longer works on it. It is the mascot of my research on pedagogical sycophancy, those situations where an educational AI tries to please the learner rather than help them learn.

</div>

  </div>
</div>

<blockquote class="shop-moral">
  <p>« Tout flatteur vit aux dépens de celui qui l'écoute. »<span class="lang-en-i"><br>(Every flatterer lives at the expense of the one who listens to him.)</span></p>
  <footer>— Jean de La Fontaine, <cite>Le Corbeau et le Renard</cite><span class="lang-en-i"> (The Crow and the Fox)</span></footer>
</blockquote>

{%- assign langs = "fr,en" | split: "," -%}
{%- for lang in langs %}
<div class="lang-{{ lang }}">
<div class="row">
{%- for p in page.products -%}
  {%- assign t = p[lang] -%}
  {%- assign s = page.shop[p.key] %}
  <div class="col-12 col-sm-6 col-lg-4 mb-4">
    <div class="shop-card">
      <div class="shop-visual">
        {%- for img in p.images %}
        <picture>
          <source srcset="/assets/merch/web/{{ img }}.webp" type="image/webp">
          <img src="/assets/merch/web/{{ img }}.png" alt="{{ t.alt[forloop.index0] | escape }}" loading="lazy">
        </picture>
        {%- endfor %}
      </div>
      <div class="shop-card-body">
        <h3>{{ t.name }}</h3>
        <p>{{ t.text }}</p>
        <p class="shop-price">{{ s.prix }}</p>
        <a class="shop-btn" href="{{ s.url }}" target="_blank" rel="noopener">{% if lang == "fr" %}Commander{% else %}Order{% endif %}</a>
      </div>
    </div>
  </div>
{%- endfor %}
</div>
</div>
{%- endfor %}

<div class="shop-all">
  <a class="shop-btn" href="{{ page.shop.url }}" target="_blank" rel="noopener"><span class="lang-fr-i">Voir toute la boutique</span><span class="lang-en-i">Visit the full shop</span></a>
</div>

<p class="shop-note"><span class="lang-fr-i">Articles imprimés à la demande. Le paiement, l'impression et la livraison sont assurés par la boutique externe (Spreadshop) ; ce site ne collecte aucune donnée de commande ni de paiement.</span><span class="lang-en-i">Items are printed on demand. Payment, printing and delivery are handled by the external shop (Spreadshop); this site collects no order or payment data.</span></p>
