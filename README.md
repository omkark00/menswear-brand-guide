# Menswear Brand Explorer

An interactive guide to **245+ men's clothing brands** across five quality/price tiers — with honest descriptions, brand positioning analysis, country of origin, and distribution channels.

**[Live Demo](https://claude.ai/artifact/5qTmMr1GTdDrjn6kCbJyqi)** (requires Claude access)

## Quick Start

The app is a single self-contained HTML file. Open it in any browser:

```bash
open src/index.html
```

No build step, no dependencies, no framework required.

## What's Inside

| File | Purpose |
|------|---------|
| `src/index.html` | The complete interactive page (~180KB, single-file) |
| `data/brands.json` | All brand data as structured JSON (for integrations) |
| `docs/HANDOFF.md` | **Full project context** — read this first if continuing development |
| `scripts/` | Python build scripts used to assemble the data |

## Brand Data

Each of the 245 brands has:
- **Tier** (1–5): Mass Market → Designer/Luxury
- **Category**: Minimalist, Heritage, Street, Tailored, Athletic, General
- **Description**: Honest, no-marketing-speak assessment
- **Known for**: One-line identity
- **Points of Parity / Differentiation**: Kevin Keller's brand positioning framework
- **Target Audience**: Age + psychographic profile
- **Country of origin**: With flag emoji
- **Distribution**: Where to buy (own stores, Nordstrom, Saks, etc.)

## Tier System

| Tier | Name | Price Range | Brands |
|------|------|-------------|--------|
| 1 | Mass Market / Fast Fashion | $15–$60 | 42 |
| 2 | Solid Everyday | $40–$120 | 92 |
| 3 | Contemporary / Elevated | $100–$400 | 47 |
| 4 | Premium Contemporary | $250–$800 | 27 |
| 5 | Designer / Luxury | $500–$2,000+ | 37 |

## Working with the Data

Extract or regenerate the JSON from the HTML source:

```bash
cd scripts
python3 extract_brands_to_json.py
```

The JSON output (`data/brands.json`) is structured for easy consumption by any framework or tool.

## Continuing Development

Read `docs/HANDOFF.md` for the full context — origin story, design decisions, what was tried and rejected, and future directions. It's written as a comprehensive handoff brief for any developer or AI agent picking this up.

## Stack

- Vanilla HTML/CSS/JS (no framework)
- Google Fonts: Bricolage Grotesque + Outfit
- Python 3 for build scripts
- Dark-first with full light mode support

## License

Personal project. Not for commercial use.
