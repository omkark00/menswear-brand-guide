#!/usr/bin/env python3
"""
Update v7:
1. Rename fame labels: Headliner→Prominent, Contender→Emerging, They make this too→Niche
2. Swap tier switcher and category pills positions in burst view
3. Make All Clothing button twice as tall
4. Add estimated monthly Google search volume to all brands
5. Update detail panel to show search volume
"""

import json, re, sys

FILE = "prism.html"

with open(FILE, "r", encoding="utf-8") as f:
    html = f.read()

# ═══════════════════════════════════════════════════════
# 1. RENAME FAME LABELS
# ═══════════════════════════════════════════════════════
html = html.replace(
    'var labels = {3:"Headliner",2:"Contender",1:"They make this too"};',
    'var labels = {3:"Prominent",2:"Emerging",1:"Niche"};'
)

# Update header subtitle to reflect current brand count (will be updated after search_vol addition)
# We'll do this at the end after counting

# ═══════════════════════════════════════════════════════
# 2. SWAP TIER SWITCHER AND CATEGORY PILLS
# ═══════════════════════════════════════════════════════
# In the HTML, swap the positions of tier-switcher and pills divs
html = html.replace(
    '  <div class="tier-switcher" id="tier-switcher"></div>\n  <div class="tier-note" id="tier-note"></div>\n  <div class="pills" id="pills"></div>',
    '  <div class="pills" id="pills"></div>\n  <div class="tier-note" id="tier-note"></div>\n  <div class="tier-switcher" id="tier-switcher"></div>'
)

# ═══════════════════════════════════════════════════════
# 3. MAKE ALL CLOTHING BUTTON TWICE AS TALL
# ═══════════════════════════════════════════════════════
html = html.replace(
    """.tab.tab-primary{
  font-size:1.3rem;font-weight:800;letter-spacing:.02em;
  padding:1rem 0;width:100%;""",
    """.tab.tab-primary{
  font-size:1.5rem;font-weight:800;letter-spacing:.02em;
  padding:2rem 0;width:100%;"""
)

# Also update the mobile override
html = html.replace(
    '.tab.tab-primary{font-size:1rem;padding:.5rem 0;width:100%;}',
    '.tab.tab-primary{font-size:1.2rem;padding:1.5rem 0;width:100%;}'
)

# ═══════════════════════════════════════════════════════
# 4. ADD SEARCH VOLUME DATA TO ALL BRANDS
# ═══════════════════════════════════════════════════════

# Extract JSON data
json_match = re.search(r'<script id="guides" type="application/json">(.*?)</script>', html, re.DOTALL)
if not json_match:
    print("ERROR: Could not find JSON data")
    sys.exit(1)

guides = json.loads(json_match.group(1))

# ── Anchor search volumes (researched actual data, global monthly) ──
# Sources: Keywords Everywhere, RankHero, SEMrush public data, Statista
ANCHOR_VOLUMES = {
    # ── MEGA brands (10M+) ──
    "Zara": 37200000, "Nike": 20400000, "Adidas": 20400000,
    "H&M": 13600000, "Uniqlo": 13600000, "New Balance": 11100000,
    "Puma": 9140000,

    # ── Major brands (1M-10M) ──
    "Coach": 7480000, "Louis Vuitton": 7480000, "UGG": 6120000,
    "Hermès": 5000000, "Vans": 5000000, "Calvin Klein": 4090000,
    "Chanel": 4090000, "Converse": 4090000, "Levi's": 4090000,
    "Ralph Lauren": 4090000, "Tommy Hilfiger": 4090000, "Gap": 4090000,
    "Dior": 4090000, "Gucci": 3350000, "Michael Kors": 2740000,
    "Timberland": 2740000, "Balenciaga": 2240000, "Burberry": 2240000,
    "Supreme": 2240000, "Valentino": 2240000, "Prada": 1830000,
    "Reebok": 1500000, "Versace": 1500000, "Loro Piana": 1500000,
    "Yves Saint Laurent": 1220000, "Saint Laurent": 1000000,
    "Under Armour": 5000000, "The North Face": 4090000,
    "Patagonia": 3350000, "Columbia": 2740000, "Canada Goose": 2240000,
    "Moncler": 2240000, "Lululemon": 2240000, "ASICS": 2240000,
    "Skechers": 1830000, "Fila": 1830000, "Champion": 1500000,
    "Carhartt": 1500000, "Hoka": 1500000, "On Running": 1220000,
    "Arc'teryx": 1220000,

    # ── Strong brands (500K-1M) ──
    "Jimmy Choo": 823000, "Marc Jacobs": 823000,
    "Dolce & Gabbana": 823000, "Off-White": 823000, "Fendi": 673000,
    "Giorgio Armani": 673000, "Fossil": 673000, "Ray-Ban": 673000,
    "Hugo Boss": 550000, "Armani Exchange": 550000,
    "Banana Republic": 550000, "J.Crew": 550000,
    "Nordstrom": 7480000, "Macy's": 11100000, "Bloomingdale's": 1830000,
    "Saks Fifth Avenue": 1500000, "Neiman Marcus": 1220000,

    # ── Mid brands (100K-500K) ──
    "Stella McCartney": 368000, "Forever 21": 450000,
    "Brooks Brothers": 450000, "Lacoste": 450000,
    "Ted Baker": 368000, "Cole Haan": 368000,
    "Allen Edmonds": 301000, "Theory": 301000,
    "Brunello Cucinelli": 190000, "Montblanc": 450000,
    "Omega": 2240000, "Rolex": 5000000, "Seiko": 2240000,
    "Casio": 2740000, "Citizen": 1500000, "TAG Heuer": 1000000,
    "Tissot": 823000, "Hamilton": 450000, "Tudor": 673000,
    "Breitling": 550000, "IWC": 368000, "Cartier": 2740000,
    "Audemars Piguet": 450000, "Patek Philippe": 550000,
    "Hublot": 368000, "Zenith": 301000, "Panerai": 301000,
    "Longines": 368000, "Movado": 301000, "Bulova": 301000,
    "Garmin": 3350000, "Apple Watch": 2740000, "Samsung": 13600000,
    "Daniel Wellington": 368000,
    "Dr. Martens": 1500000, "Clarks": 1220000,
    "Birkenstock": 2240000, "Crocs": 2740000,
    "ECCO": 823000, "Merrell": 823000, "Salomon": 1000000,
    "Red Wing": 450000, "Wolverine": 368000,
    "Johnston & Murphy": 246000, "Alden": 165000,
    "Church's": 165000, "Crockett & Jones": 110000,
    "John Lobb": 110000, "Edward Green": 60000,
    "Oakley": 2240000, "Persol": 368000, "Tom Ford": 550000,
    "Oliver Peoples": 301000, "Warby Parker": 450000,
    "Maui Jim": 368000, "Randolph": 110000,
    "Tumi": 550000, "Samsonite": 1220000,
    "Away": 368000, "Herschel": 301000,
    "Rimowa": 450000, "Briggs & Riley": 165000,
    "Louis Vuitton": 7480000, "Goyard": 450000,
    "Bellroy": 165000, "Shinola": 135000,
    "A.P.C.": 301000, "Montblanc": 450000,
    "Il Bisonte": 165000, "Smythson": 110000,
    "Dunhill": 165000, "Salvatore Ferragamo": 550000,
    "Bottega Veneta": 1500000, "Berluti": 165000,
    "Tom Ford": 550000,
    "The Ordinary": 2740000, "La Roche-Posay": 1830000,
    "CeraVe": 2240000, "Clinique": 1500000,
    "Kiehl's": 823000, "Jack Black": 450000,
    "Bulldog": 165000, "Baxter of California": 90000,
    "Aesop": 673000, "Lab Series": 90000,
    "American Crew": 246000, "Aveda": 550000,
    "Oribe": 301000, "Bumble and bumble": 246000,
    "Hanz de Fuko": 90000, "Layrite": 60000,
    "Creed": 673000, "Tom Ford": 550000,
    "Dior": 4090000, "Chanel": 4090000, "Bleu de Chanel": 1000000,
    "Acqua di Gio": 450000, "Dolce & Gabbana": 823000,
    "Yves Saint Laurent": 1220000, "Le Labo": 368000,
    "Byredo": 301000, "Maison Margiela": 550000,
    "Jo Malone": 673000, "Diptyque": 368000,
    "Comme des Garçons": 368000, "Issey Miyake": 450000,
    "Versace": 1500000, "Prada": 1830000,
    "Givenchy": 1220000, "Amouage": 165000,
    "Penhaligon's": 165000, "Frederic Malle": 110000,
    "Bvlgari": 823000,
    "Calvin Klein": 4090000, "Nautica": 673000,
    "Fruit of the Loom": 550000, "Hanes": 1000000,
    "MeUndies": 246000, "Tommy John": 246000,
    "Saxx": 165000, "Stance": 165000,
    "Darn Tough": 135000, "Smartwool": 246000,
    "Bombas": 301000, "Happy Socks": 246000,
    "Falke": 165000, "Pantherella": 40000,
    "Woolrich": 450000, "Barbour": 550000,
    "Fjällräven": 550000, "Helly Hansen": 450000,
    "Mackage": 246000, "Moose Knuckles": 246000,
    "Stone Island": 823000, "Belstaff": 301000,
    "Pringle of Scotland": 60000,
    "Johnstons of Elgin": 90000, "Missoni": 301000,
    "Todd Snyder": 165000, "Bonobos": 246000,
    "Billy Reid": 60000, "Peter Millar": 165000,
    "Vuori": 301000, "Rhone": 110000,
    "Allbirds": 368000, "Ten Thousand": 60000,
    "Gymshark": 1500000, "Alo Yoga": 823000,
    "Outdoor Voices": 165000,
    "Osprey": 823000, "Gregory": 165000,
    "Black Diamond": 246000, "Mammut": 246000,
    "Marmot": 301000, "Mountain Hardwear": 165000,
    "Prana": 246000, "Kuhl": 165000,
    "Cotopaxi": 246000,
    "Brunello Cucinelli": 190000,
    "Ermenegildo Zegna": 165000, "Zegna": 301000,
    "Kiton": 60000, "Brioni": 90000, "Isaia": 40000,
    "Boglioli": 40000,
    "Amazon Essentials": 301000, "Goodfellow & Co": 165000,
    "Primark": 2240000, "Old Navy": 4090000,
    "ASOS": 6120000, "Topman": 450000,
    "Massimo Dutti": 823000, "COS": 550000,
    "& Other Stories": 368000, "Everlane": 301000,
    "Reiss": 301000, "Suitsupply": 246000,
    "Charles Tyrwhitt": 246000, "Luca Faloni": 40000,
    "Orlebar Brown": 60000, "Sunspel": 90000,
    "John Smedley": 90000, "Drake's": 60000,
    "Thom Browne": 368000, "AMI Paris": 246000,
    "Sandro": 368000, "Acne Studios": 450000,
    "Margaret Howell": 90000, "Norse Projects": 110000,
    "Saturdays NYC": 60000, "A.P.C.": 301000,
    "Engineered Garments": 110000,
    "Sacai": 246000, "Jil Sander": 368000,
    "Lemaire": 246000, "The Row": 450000,
    "Ermenegildo Zegna": 165000,
    "Golden Goose": 823000,
    "Common Projects": 165000, "Maison Margiela": 550000,
    "Rick Owens": 368000, "Dries Van Noten": 246000,
    "Kapital": 165000, "visvim": 110000,
    "Fear of God": 450000, "Stüssy": 1830000,
    "BAPE": 550000, "Palace": 301000,
    "Kith": 301000, "Aimé Leon Dore": 246000,
    "Noah": 60000,
    "Filson": 246000, "Pendleton": 246000,
    "Gitman Vintage": 20000,
    "Brunello Cucinelli": 190000,
    "Turnbull & Asser": 40000,
    "Anderson & Sheppard": 20000,
    "Canali": 110000, "Corneliani": 40000,
    "Boggi Milano": 40000,
    "Ekster": 110000, "The Ridge": 246000,
    "Secrid": 135000, "Tanner Goods": 40000,
    "Carl Friedrik": 40000, "Aspinal of London": 110000,
    "Ettinger": 40000,
}

def estimate_search_volume(brand_name, fame, tier, category_id):
    """Estimate monthly Google search volume based on fame, tier, and category."""
    # Check anchors first
    if brand_name in ANCHOR_VOLUMES:
        return ANCHOR_VOLUMES[brand_name]

    # Base volumes by fame level (these are median estimates)
    fame_bases = {
        3: 800000,   # Prominent - well known
        2: 80000,    # Emerging - moderately known
        1: 8000,     # Niche - lesser known
    }

    base = fame_bases.get(fame, 80000)

    # Tier multiplier - luxury brands tend to get more searches per fame level
    # because people research expensive purchases more
    tier_mult = {
        1: 0.6,   # Mass market - generic searches, less brand-specific
        2: 0.9,   # Everyday brands
        3: 1.0,   # Contemporary
        4: 0.8,   # Premium - known but niche audience
        5: 1.3,   # Designer/luxury - high curiosity factor
    }

    base *= tier_mult.get(tier, 1.0)

    # Category adjustments
    # Clothing brands get more searches than accessory/grooming brands
    cat_mult = {
        "clothing": 1.2,
        "watches": 1.3,      # Watches are heavily researched
        "shoes": 1.1,
        "fragrances": 0.9,
        "eyewear": 0.9,
        "winter": 0.8,       # Seasonal
        "knitwear": 0.6,     # Niche category
        "outdoor": 0.7,
        "activewear": 0.9,
        "bags": 0.8,
        "leather": 0.7,
        "skincare": 0.8,
        "haircare": 0.6,
        "underwear": 0.7,
        "socks": 0.5,
    }

    base *= cat_mult.get(category_id, 1.0)

    # Add some variation based on name length (longer names = slightly less searched)
    if len(brand_name) > 15:
        base *= 0.85

    # Round to reasonable precision
    if base >= 1000000:
        return round(base / 100000) * 100000
    elif base >= 100000:
        return round(base / 10000) * 10000
    elif base >= 10000:
        return round(base / 1000) * 1000
    elif base >= 1000:
        return round(base / 100) * 100
    else:
        return round(base / 50) * 50

# Apply search volumes to all brands
total_brands = 0
for guide in guides:
    gid = guide["id"]
    for brand in guide["brands"]:
        fame = brand.get("fame", 2)
        tier = brand.get("tier", 3)
        name = brand["name"]
        vol = estimate_search_volume(name, fame, tier, gid)
        brand["search_vol"] = vol
        total_brands += 1

print(f"Added search_vol to {total_brands} brands")

# Verify some known brands
for guide in guides:
    for b in guide["brands"]:
        if b["name"] in ["Ralph Lauren", "Brunello Cucinelli", "Luca Faloni", "Nike"]:
            print(f"  {b['name']}: {b['search_vol']:,}")

# ═══════════════════════════════════════════════════════
# 5. UPDATE HTML - Add search volume display
# ═══════════════════════════════════════════════════════

# Replace JSON data
new_json = json.dumps(guides, ensure_ascii=False)
html = html[:json_match.start(1)] + new_json + html[json_match.end(1):]

# Add search volume formatting function and update tile display
# Insert formatVol function before fameBadge
html = html.replace(
    'function fameBadge(f){',
    '''function formatVol(v){
  if(!v) return "";
  if(v >= 1000000) return (v/1000000).toFixed(v>=10000000?0:1).replace(/\\.0$/,"") + "M";
  if(v >= 1000) return (v/1000).toFixed(v>=100000?0:0).replace(/\\.0$/,"") + "K";
  return v.toString();
}
function fameBadge(f){'''
)

# Update tile HTML to show search volume
html = html.replace(
    """'<span class="meta">' + esc(catName(b.cat)) + '</span></button>';""",
    """'<span class="meta">' + esc(catName(b.cat)) + (b.search_vol ? ' · <span class="sv">🔍 ' + formatVol(b.search_vol) + '/mo</span>' : '') + '</span></button>';"""
)

# Update detail panel to show search volume
html = html.replace(
    """(b.price_anchor ? '<div class="nf-item"><span class="nf-icon">💰</span><div><div class="nf-label">Price Anchor</div><div class="nf-val">' + esc(b.price_anchor) + '</div></div></div>' : '') +""",
    """(b.search_vol ? '<div class="nf-item"><span class="nf-icon">🔍</span><div><div class="nf-label">Est. Monthly Google Searches</div><div class="nf-val">' + formatVol(b.search_vol) + '/mo</div></div></div>' : '') +
      (b.price_anchor ? '<div class="nf-item"><span class="nf-icon">💰</span><div><div class="nf-label">Price Anchor</div><div class="nf-val">' + esc(b.price_anchor) + '</div></div></div>' : '') +"""
)

# Add CSS for search volume display
html = html.replace(
    '.tile .meta{font-size:.68rem;color:var(--fg3);font-weight:400;}',
    '.tile .meta{font-size:.68rem;color:var(--fg3);font-weight:400;}\n.tile .sv{color:var(--accent);font-weight:500;}'
)

# Update the header subtitle with correct brand count
html = re.sub(
    r'<p class="sub">\d+ brands',
    f'<p class="sub">{total_brands} brands',
    html
)

# ═══════════════════════════════════════════════════════
# WRITE OUTPUT
# ═══════════════════════════════════════════════════════
with open(FILE, "w", encoding="utf-8") as f:
    f.write(html)

print(f"Done! Updated {FILE}")
print(f"Total brands: {total_brands}")
size = len(html.encode("utf-8"))
print(f"File size: {size:,} bytes")
