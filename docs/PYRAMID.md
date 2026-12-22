# Pyramid explorer

`src/pyramid.html` is the interactive pyramid. Open a guide, click a rectangular tier, and the brands pop in. Each brand shows its logo and country flag.

Live URL after deploy: https://omkark00.github.io/menswear-brand-guide/pyramid.html

Logos load from Tomba's public logo endpoint, using the domain in `data/brand-domains.json`. If that image fails, the page tries the site favicon, then a letter mark. Flags come from the country field already stored on each brand.

The five tiers stay specific to clothing, watches, fragrances, and shoes. Search inside a tier hides brands that do not match.
