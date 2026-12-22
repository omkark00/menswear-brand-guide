# Men's Brand Explorer — Full Project Context

## What This Project Is

An interactive web application that maps **451 men's brands** across four categories — clothing, watches, fragrances, and shoes — organized into five tiers from mass market to ultra-luxury. Each brand includes Kevin Keller's brand positioning framework (Points of Parity, Points of Differentiation, Target Audience), star picks, country of origin with flag emoji, and distribution channels.

The project was built by Omkar Kshirsagar as a personal reference tool, inspired by his brand management coursework at Dartmouth (Kevin Keller's course). The goal is an **Information is Beautiful**-style interactive exploration — not a boring reference site.

---

## Repository Structure

```
menswear-brand-guide/
├── README.md                     # Project overview
├── .github/workflows/deploy.yml  # GitHub Pages deployment (deploys src/ folder)
├── docs/
│   ├── HANDOFF.md                # AI agent handoff brief (design system, data format)
│   └── CONTEXT.md                # This file — full conversation context
├── data/
│   └── brands.json               # Extracted clothing brand data (245 brands)
├── scripts/
│   ├── build_brands.py           # Original clothing page builder
│   ├── build_soho.py             # Added SoHo brands
│   ├── build_dept_stores.py      # Added department store brands
│   ├── build_country_dist.py     # Added country + distribution data
│   ├── fix_indices.py            # Fixed data array index alignment
│   ├── extract_brands_to_json.py # Extracts brand data to JSON
│   ├── gen_watches.py            # Generates watches.html (77 brands)
│   ├── gen_fragrances.py         # Generates fragrances.html (69 brands)
│   └── gen_shoes.py              # Generates shoes.html (60 brands)
└── src/
    ├── home.html                 # Landing page linking all 4 explorers
    ├── index.html                # Clothing brands (245 brands)
    ├── watches.html              # Watch brands (77 brands)
    ├── fragrances.html           # Fragrance brands (69 brands)
    └── shoes.html                # Shoe brands (60 brands)
```

---

## Design System (Consistent Across All 4 Pages)

### Fonts
- **Headings**: Bricolage Grotesque (Google Fonts) — weights 400-800
- **Body**: Outfit (Google Fonts) — weights 300-600

### Color Tokens (Dark Theme — Default)
```css
:root {
  --bg: #0B1120;      /* Page background */
  --bg2: #111A2E;     /* Secondary background */
  --card: #172033;    /* Card background */
  --card-h: #1D2840;  /* Card hover */
  --fg: #E8ECF2;      /* Primary text */
  --fg2: #94A3B8;     /* Secondary text */
  --fg3: #64748B;     /* Tertiary text */
  --line: #1E293B;    /* Borders */
}
```

### Category Colors (6 per page, mapped to domain-specific categories)
```css
--m: #60A5FA;  /* Blue — category 1 */
--h: #FBBF24;  /* Gold — category 2 */
--s: #34D399;  /* Green — category 3 */
--t: #A78BFA;  /* Purple — category 4 */
--a: #F472B6;  /* Pink — category 5 */
--g: #94A3B8;  /* Gray — general/multi-category */
```

### Tier Colors
```css
--t1: #64748B;  /* Tier 1 — entry/mass market */
--t2: #3B82F6;  /* Tier 2 — mid-range/enthusiast */
--t3: #F59E0B;  /* Tier 3 — premium/mid-luxury */
--t4: #8B5CF6;  /* Tier 4 — luxury */
--t5: #EC4899;  /* Tier 5 — ultra-luxury/designer */
```

### Light Theme
Full light mode support via `prefers-color-scheme: light` and `data-theme="light"` attribute. All colors swap — backgrounds go light, text goes dark, category colors shift to slightly deeper variants.

### Theme Toggle
Sun/moon button in top-right corner cycles between dark/light/system.

---

## Page Architecture (Same Across All 4 Pages)

### Front View — Pyramid
- **Rectangular bars** of varying widths (narrowest at top = Tier 5, widest at bottom = Tier 1)
- **NOT triangular** — user explicitly rejected a triangular pyramid design
- Each tier bar shows: tier number, tier name, price range, brand count
- Click a tier → animates to tier detail view
- **Global search** on front page — type to filter, results show as pills with tier badge colors

### Tier Detail View
- Category filter pills at top (6 categories per page)
- Brand nodes as animated cards with pop-in CSS animation (staggered delays)
- Each brand node shows: name, star indicator (★), country flag emoji
- Click a brand → opens detail overlay

### Brand Detail Overlay
- Full-width sliding overlay from right
- Shows: brand name, tier badge, category badge, country flag
- **Known For**: one-line signature
- **Description**: 2-3 sentences, honest/no-nonsense voice from a marketing student perspective
- **Points of Parity**: what this brand shares with competitors
- **Points of Differentiation**: what makes it unique
- **Target Audience**: who buys this brand
- **Star Pick**: specific product recommendation (for starred brands)
- **Where to Buy**: distribution channels

### Star System
- ★ marks editor's pick brands (best value or most notable in their tier)
- Star legend shown on front page: "★ = Editor's pick — best value or standout in its tier"

---

## Data Format (JavaScript Array)

Each brand is a JavaScript array element with 11 fields:
```javascript
// [name, tier, category, description, knownFor, POP, POD, targetAudience, star, country, distribution]
const B = [
  ["Omega", 4, "l", "Swiss luxury watchmaker...", "Seamaster, Speedmaster Moonwatch",
   "Swiss automatic movements, COSC certification, 100m+ water resistance",
   "NASA heritage, Master Chronometer certification, co-axial escapement",
   "Successful professionals 30-55 who want horological prestige without Rolex ubiquity",
   1, "🇨🇭", "Omega boutiques · authorized dealers · Watches of Switzerland"],
  // ...
];
```

Field indices:
- 0: name (string)
- 1: tier (1-5, integer)
- 2: category (single letter, maps to category system)
- 3: description (2-3 sentences)
- 4: knownFor (signature products/style)
- 5: POP — Points of Parity (what they share with competitors)
- 6: POD — Points of Differentiation (what's unique)
- 7: targetAudience (who buys this)
- 8: star (0 or 1 — editor's pick)
- 9: country (flag emoji string)
- 10: distribution (where to buy, · separated)

**CRITICAL**: All brands MUST have all 11 fields. Non-star brands have `0` at index 8. Missing fields cause index misalignment bugs (this was a major bug that was fixed).

---

## Category Systems Per Page

### Clothing (index.html) — 245 brands
Categories: `e`=Essentials & Basics, `c`=Contemporary & Smart Casual, `s`=Streetwear & Active, `t`=Tailoring & Suiting, `o`=Outerwear & Technical, `g`=General/Multi

Tiers: Mass Market ($15-$80) → Mid-Range ($80-$250) → Premium ($200-$600) → Luxury ($500-$2K) → Designer ($1K-$10K+)

### Watches (watches.html) — 77 brands
Categories: `d`=Dress & Classic, `s`=Sport & Diver, `t`=Tool & Field, `l`=Luxury Sport, `c`=Casual & Fashion, `i`=Independent

Tiers: Entry ($20-$200) → Enthusiast ($200-$1K) → Mid-Luxury ($1K-$5K) → Luxury ($5K-$20K) → Ultra-Luxury ($20K+)

### Fragrances (fragrances.html) — 69 brands
Categories: `f`=Fresh & Aquatic, `w`=Woody & Earthy, `s`=Spicy & Oriental, `c`=Citrus & Aromatic, `n`=Niche & Artisanal, `g`=General

Tiers: Mass Market ($5-$30) → Designer Accessible ($30-$80) → Designer Premium ($80-$200) → Niche ($150-$400) → Ultra-Niche ($300-$1K+)

### Shoes (shoes.html) — 60 brands
Categories: `d`=Dress & Formal, `c`=Casual & Lifestyle, `s`=Sneaker, `b`=Boot, `o`=Outdoor & Athletic, `g`=General

Tiers: Budget ($30-$100) → Mid-Range ($80-$250) → Premium ($200-$500) → Luxury ($500-$1.5K) → Ultra-Luxury/Bespoke ($1K+)

---

## Key Design Decisions & Things NOT To Do

1. **NO triangular/clip-path pyramid** — user explicitly rejected this. Keep rectangular bars of varying widths.
2. **NO external images/logos** — CSP blocks external image hosts. Don't attempt to add brand logos.
3. **Search should HIDE non-matching brands** — not dim/fade them. `el.style.display = 'none'` not opacity.
4. **Descriptions should be honest, no-nonsense** — written from a marketing student's analytical perspective, not marketing copy. 2-3 sentences.
5. **Keep the pop-in animation** — brands pop in with staggered CSS animation delays when a tier is opened.
6. **Global search on front/pyramid page** — results show as pills with tier-colored badges.
7. **Star legend must be visible** on the front page.

---

## GitHub Pages Deployment

- **Workflow**: `.github/workflows/deploy.yml` deploys the `src/` folder
- **Source**: GitHub Actions (not "Deploy from branch")
- **URL**: `https://omkark00.github.io/menswear-brand-guide/`
- Pages:
  - `/home.html` — Landing page
  - `/index.html` — Clothing
  - `/watches.html` — Watches
  - `/fragrances.html` — Fragrances
  - `/shoes.html` — Shoes

---

## Claude Artifact URLs (For Reference)

These are the interactive pages published as Claude artifacts:
- **Clothing**: https://claude.ai/artifact/5qTmMr1GTdDrjn6kCbJyqi
- **Watches**: https://claude.ai/artifact/HVEBfaciE5JSVkvLmBANG2
- **Fragrances**: https://claude.ai/artifact/72g3tKLTENas8XYy9MsE1D
- **Shoes**: https://claude.ai/artifact/M13QH1857cUscY2xDMSgki

---

## What Needs Improvement

1. **GitHub Pages deployment** — The workflow needs `enablement: true` in the configure-pages step (already fixed in latest commit). Verify it deploys successfully.
2. **Landing page** — `home.html` is a simple card layout linking to all 4 pages. Could be enhanced with preview thumbnails, brand count stats, or a unified search across all categories.
3. **Cross-page navigation** — Each page is standalone. Add a nav bar or back-to-home link so users can move between categories.
4. **Mobile responsiveness** — Pages are responsive but could be further optimized for small screens.
5. **More brands** — The user wants exhaustive lists. Potential additions:
   - Watches: microbrands (Halios, Zelos, Dan Henry, Monta, Farer, Norqain)
   - Fragrances: newer niche houses (Goldfield & Banks, Electimuss, Thameen, BDK Parfums)
   - Shoes: more European makers (Magnanni, Sutor Mantellassi, Testoni)
   - Clothing: athletic/performance brands, more Asian brands
6. **Unified search** — Search across all 4 categories from the landing page
7. **Brand comparison** — Side-by-side comparison of brands within a tier
