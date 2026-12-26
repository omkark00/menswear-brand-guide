# Page Evolution — Men's Brand Hierarchy

This document explains how the interactive brand explorer pages evolved, so any AI agent picking up this project has full context.

---

## Three Page Versions

### 1. `pyramid.html` — The Original Pyramid (by Grok)

The first interactive page. Grok built a traditional pyramid visualization with brand logos and country flags rendered as PNG assets. Clicking a tier shows the brands inside it. This was the initial proof of concept — functional but visually straightforward.

**Key characteristics:**
- Brand logos as PNG images in `assets/logos/`
- Country flags as PNG images in `assets/flags/`
- Simple tier-click interaction
- Light theme

### 2. `floor.html` — The Burst/Floor Page (by Grok)

Grok's second iteration, taking a different visual approach. Instead of a vertical pyramid, brands "explode" outward from a central point when a tier is selected. A flatter, more horizontal layout.

**Key characteristics:**
- Burst/explosion animation when selecting a tier
- Different layout philosophy from the pyramid
- Light theme

### 3. `pyramid.html` — Brand Hierarchy Pyramid (by Claude)

The current primary page and the most feature-rich version. Originally called "Brand Pyramid," renamed to "Brand Hierarchy Pyramid." This page combines the pyramid structure with an animated burst interaction, category filtering, full-text search, and a detailed slide-up panel for each brand.

**Key characteristics:**
- Warm editorial design with Bricolage Grotesque + Outfit fonts
- Pyramid bars show tier name, price range, and brand count
- Clicking a tier triggers an animated burst — brands fly out from the pyramid center with rotation
- Category pills filter within a tier (e.g., Minimalist, Heritage & Prep, Street & Tech)
- Full-text search across brand name, description, country, known-for, PoP, PoD
- Slide-up iOS-style detail panel with: description, known for, country, distribution, target audience, Points of Parity, Points of Difference
- Emoji flags (no PNG assets)
- Star picks (★) for editor's-choice brands
- Fully responsive for mobile (iPhone-optimized)
- Tab navigation across 6 categories: Clothing (245), Watches (77), Fragrances (69), Shoes (60), Eyewear (63), Winter Wear (85) — 599 brands total

**Design tokens (CSS custom properties):**
```
--bg:#FAFAF8  --bg2:#F0EDE8  --card:#FFFFFF
--fg:#1A1816  --fg2:#5C564E  --fg3:#9C958A
--line:#E5E0D8  --accent:#C45D3E
--t1:#A69B8C  --t2:#7B9EA8  --t3:#C49A5C  --t4:#8B6AAF  --t5:#C45D3E
```

**Brand data format** (JSON embedded in a `<script id="guides">` tag):
```json
{
  "id": "clothing",
  "label": "Clothing",
  "cats": [{"id": "m", "name": "Minimalist"}, ...],
  "tiers": [{"n": 1, "name": "Mass Market / Fast Fashion", "price": "$15–$60", "note": "..."}, ...],
  "brands": [{
    "name": "Zara",
    "tier": 1,
    "cat": "g",
    "desc": "...",
    "known": "...",
    "pop": "Points of Parity text",
    "pod": "Points of Difference text",
    "audience": "Target audience description",
    "star": false,
    "country": "🇪🇸 Spain",
    "dist": "Own stores · Own website"
  }, ...]
}
```

---

## Other Pages in the Repo

- `home.html` / `index.html` — Claude's original clothing-only interactive page (predecessor to pyramid.html)
- `watches.html`, `fragrances.html`, `shoes.html` — Claude's standalone category pages (now consolidated into pyramid.html tabs)
- `guide.html` — Grok's reading-first guide for all brands
- `unified.html` — Grok's unified explorer for all brands

---

## Evolution Timeline

1. Claude built the initial clothing brand guide as a single interactive HTML page
2. Grok built `pyramid.html` — a pyramid with brand logos and flags
3. Grok built `floor.html` — an alternative burst/explosion layout
4. Claude built standalone pages for watches, fragrances, and shoes
5. Claude built `pyramid.html` (originally "Brand Pyramid") — combining the best ideas: pyramid + burst animation + search + detail panel + warm editorial design
6. Added emoji flags (replacing PNG assets) and mobile responsiveness
7. Consolidated watches, fragrances, and shoes into pyramid.html as tabs
8. Added men's eyewear (63 brands) as a fifth tab
9. Added men's winter wear (85 brands) as a sixth tab
10. Renamed to "Brand Hierarchy Pyramid"
11. Total: 599 brands across 6 categories, 5 tiers each

---

## Design Philosophy

The page is built around Kevin Keller's brand positioning framework (Points of Parity / Points of Differentiation). Every brand includes:
- **Points of Parity (PoP):** What this brand shares with its direct competitors
- **Points of Differentiation (PoD):** What makes this brand uniquely valuable vs. competitors
- **Target Audience:** Who the brand is positioned for
- **Distribution:** Where you can buy it

The 5-tier structure reflects increasing levels of brand value:
1. **Mass Market** — Pure utility, price-driven
2. **Solid Everyday** — Utility + brand identity
3. **Contemporary** — The craft threshold, best value-to-quality
4. **Premium Contemporary** — Connoisseur territory, whisper marketing
5. **Designer / Luxury** — Stealth wealth, status signaling, or artistic expression

---

## Upcoming Plans

- Seasonal sections beyond winter (Spring/Summer, Fall)
- Strategic intro paragraph explaining the brand positioning lens
- Tier-switching navigation within the burst view (switch tiers without going back to pyramid)
- Home/reset button
