# Brand Hierarchy Pyramid

An interactive guide to **1,129 men's brand profiles** (714 unique brands) across **12 categories** and five positioning tiers — with honest descriptions, brand positioning analysis, pricing intelligence, and distribution data.

**[Live Site](https://omkark00.github.io/menswear-brand-guide/prism.html)** | **[Claude Artifact](https://claude.ai/artifact/CFaGeVon9Un5ZvSRMRGxHf)**

## What It Is

A single-page brand intelligence tool that maps where men's brands sit relative to their competitors using Kevin Keller's brand positioning framework (Points of Parity / Points of Differentiation) from Dartmouth's Tuck School of Business.

Each brand profile includes tier placement, category, description, what it's known for, target audience, country of origin, distribution channels, fame/recognition level, price anchor, who actually wears it, and best entry point product.

## Categories

| Category | Brands | Subcategories |
|----------|--------|---------------|
| Clothing | 249 | Minimalist, Heritage & Prep, Street & Tech, Tailored, Athletic, General |
| Watches | 77 | Dive, Sport, Tool, Luxury, Contemporary, Independent |
| Fragrances | 69 | Fresh, Woody, Spicy, Citrus, Niche, General |
| Shoes | 60 | Dress, Casual, Sneaker, Boot, Outdoor, General |
| Eyewear | 63 | Independent, Fashion House, Heritage, Digital, Performance, General |
| Winter Wear | 319 | Knitwear, Outerwear, Accessories, Boots, Travel, Base Layers |
| Knitwear | 186 | Italian Premium, Shetland/British, Ultra-Luxury, Pacific Cashmere, Cotton/Tropical, Heritage Rugged, Nordic/Wool, Contemporary Designer, Mass/Accessible, Direct/Luxury |
| Bags & Luggage | 25 | Briefcase, Rucksack, Duffle, Luggage, General |
| Skincare | 22 | Clinical, Simple, Budget, General |
| Haircare | 13 | Styling, Wash, General |
| Underwear | 27 | Underwear, Vests, General |
| Socks | 19 | Dress, Athletic, General |

## Tier System

| Tier | Positioning | What You're Paying For |
|------|------------|----------------------|
| 1 | Mass Market / Fast Fashion | Pure utility — price and availability |
| 2 | Solid Everyday Brands | Brand identity enters the equation |
| 3 | Contemporary / Elevated | Craft threshold — design vision and material quality |
| 4 | Premium Contemporary | Connoisseur territory — whisper-quiet marketing |
| 5 | Designer / Luxury | Stealth wealth, status signaling, or artistic expression |

Tiers represent market positioning, not product quality. A specialist at Tier 2 may deliver better product quality in its category than a luxury fashion house at Tier 5.

## Per-Brand Data

Each of the 1,129 brand-category entries includes:

- **Tier** (1-5) with category-specific price ranges
- **Subcategory** within its guide
- **Description** — honest, no-marketing-speak assessment
- **Known For** — one-line brand identity
- **Points of Parity** — table-stakes attributes for competing in its category
- **Points of Differentiation** — unique competitive advantages
- **Target Audience** — age range and psychographic profile
- **Country of Origin** with flag emoji
- **Distribution** — where to buy (own stores, Nordstrom, Saks, etc.)
- **Fame Score** (1-5) — how top-of-mind the brand is within its specific category
- **Brand Tags** — curated positioning adjectives
- **Price Anchor** — signature product and typical price
- **Who Wears This** — real-world consumer profile
- **Best Entry Point** — recommended first purchase

## File Structure

```
menswear-brand-guide/
├── .github/workflows/deploy.yml    # GitHub Pages deployment
├── src/
│   ├── prism.html                  # The main application (~1MB, self-contained)
│   ├── index.html                  # Original clothing-only page
│   ├── watches.html                # Standalone watch guide
│   ├── fragrances.html             # Standalone fragrance guide
│   ├── shoes.html                  # Standalone shoe guide
│   ├── pyramid.html                # Grok's pyramid visualization
│   ├── floor.html                  # Grok's burst visualization
│   └── assets/                     # Flag PNGs, brand logos
├── EVOLUTION.md                    # Development history and context
└── README.md
```

The main page is `src/prism.html` — a single self-contained HTML file with embedded JSON data, CSS, and JavaScript. No build step, no dependencies, no framework.

## Deployment

Hosted on GitHub Pages via GitHub Actions. The workflow deploys the `src/` folder. The live site updates automatically on push to `main`.

## Stack

- Vanilla HTML / CSS / JS (no framework)
- Google Fonts: Bricolage Grotesque + Outfit
- Python 3 for data build scripts
- GitHub Pages for hosting

## Development History

This project evolved iteratively across many sessions:

1. Started as a 245-brand clothing guide
2. Added watches, fragrances, shoes, eyewear as standalone pages
3. Combined into a unified pyramid visualization (prism.html)
4. Expanded to 12 categories with 1,129 brand entries
5. Added fame scoring, brand tags, pricing intelligence, and consumer profiles

See `EVOLUTION.md` for the full development context.

## License

Personal project. Not for commercial use.
