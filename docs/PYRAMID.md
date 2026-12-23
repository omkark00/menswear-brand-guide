# Pyramid explorer

`src/pyramid.html` is the interactive pyramid. The page opens in the light theme. Click a rectangular tier and the brands pop in.

Each brand chip keeps the country flag and brand name on the left. The logo sits on the right and keeps its own shape, so wide wordmarks are not squeezed into a square. Opening a brand uses the same arrangement.

Logo files live in `src/assets/logos/`. Flag images live in `src/assets/flags/`. `data/brand-assets.json` maps each brand name to its logo file and each country name to its flag code. The page reads those local files, so the flags stay visible on Windows, where flag emoji often render as letters.

Most logos come from Wikidata, the brand site, or a public logo service. A few brands have no usable public logo; those chips show the brand name as a wordmark instead of a photo or another company's mark.

The five tiers stay specific to clothing, watches, fragrances, and shoes. Search inside a tier hides brands that do not match.
