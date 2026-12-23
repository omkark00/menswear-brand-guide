# Pyramid explorer

`src/pyramid.html` is the interactive pyramid. The page opens in the light theme. Click a rectangular tier and the brands pop in.

Each brand chip shows the country flag and brand name. Logo files stay in `src/assets/logos/` for a later update, but this page does not render them.

Flag images live in `src/assets/flags/`. `data/brand-assets.json` maps each country name to its flag code. The page reads those local files, so the flags stay visible on Windows, where flag emoji often render as letters.

The five tiers stay specific to clothing, watches, fragrances, and shoes. Search inside a tier hides brands that do not match.

`src/floor.html` is a separate light-theme experiment. The pyramid stays faded in the background. Clicking a tier explodes the brands outward as tiles. Closing reverses that motion and returns to the pyramid.
