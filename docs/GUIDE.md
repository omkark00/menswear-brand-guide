# Grok brand guide

`src/guide.html` is a separate reading-first explorer. It does not replace Claude's pages (`home.html`, `index.html`, `watches.html`, `fragrances.html`, `shoes.html`) or the earlier atlas at `src/unified.html`.

Live URL after deploy: https://omkark00.github.io/menswear-brand-guide/guide.html

## What it keeps

- All 451 brands and all 11 fields: name, tier, category, description, known for, points of parity, points of differentiation, target audience, star, country, distribution.
- The five-tier structure. Tier names and prices stay specific to each guide, because the ladders are not interchangeable.
- GitHub Pages deployment from `src/`.

## What it changes

The list shows the known-for line and the opening of the honest description, so a brand can be judged without opening it. A tier ladder filters the list. Search matches name, known-for, description, country, category, and the positioning fields, and non-matching rows are removed from the list. Two brands can be compared side by side.

## Data

`data/all-brands.json` is the same dataset embedded in `src/guide.html`, with named fields. The HTML pages remain the source for the original guides. Category codes in those pages are:

- Clothing: `m` Minimalist, `h` Heritage & Prep, `s` Street & Tech, `t` Tailored, `a` Athletic, `g` General
- Watches: `d` Dress & Classic, `s` Sport & Diver, `t` Tool & Field, `l` Luxury Sport, `c` Casual & Fashion, `i` Independent
- Fragrances: `f` Fresh & Aquatic, `w` Woody & Earthy, `s` Spicy & Oriental, `c` Citrus & Aromatic, `n` Niche & Artisanal, `g` General
- Shoes: `d` Dress & Formal, `c` Casual & Lifestyle, `s` Sneaker, `b` Boot, `o` Outdoor & Athletic, `g` General

GitHub Pages publishes only `src/`, so `guide.html` carries its own copy of the data.
