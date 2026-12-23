#!/usr/bin/env python3
"""
Re-score fame contextually per category and redesign fame labels/CSS.

Fame is now CATEGORY-SPECIFIC: a brand's fame score reflects how top-of-mind
it is for men shopping IN THAT SPECIFIC CATEGORY, not its global recognition.

New labels (clearer gradient):
  5 = "Go-To"       — first brands that come to mind (solid accent, prominent)
  4 = "Popular"      — widely known in this category (solid muted)
  3 = "Familiar"     — recognized but not top-of-mind (outline badge)
  2 = "Under the Radar" — lesser-known, worth discovering (very subtle)
  1 = "Niche"        — specialist/obscure (dashed, kept as-is)
"""

import json, re, sys

with open('prism.html', 'r') as f:
    html = f.read()

m = re.search(r'<script id="guides" type="application/json">(.*?)</script>', html, re.DOTALL)
if not m:
    print("ERROR: Could not find guides JSON")
    sys.exit(1)

guides = json.loads(m.group(1))
gmap = {g['id']: g for g in guides}

# ============================================================
# CONTEXT-SPECIFIC FAME OVERRIDES
# Key = guide_id, value = dict of brand_name -> new_fame
# Only brands that CHANGE from current are listed.
# Logic: "When a man thinks about shopping for [category],
#         which brands come to mind first?"
# ============================================================

overrides = {}

# ── CLOTHING ──
# Nike/Adidas/Puma/UA/Champion are athletic brands — they sell clothing
# but nobody goes to Nike "for clothes." They should be 4, not 5.
# North Face and Patagonia in clothing? Even lower — they're outdoor brands.
# Coach in clothing tier 3? Nobody thinks Coach for clothing (bags brand). Fame 2.
# Salomon in clothing? Shoe brand. Fame 1.
# Lululemon is athleisure — fame 4 for general clothing.
# Converse, Crocs, Skechers are shoe brands in the clothing list — fame 1-2.
overrides['clothing'] = {
    # Tier 1 — athletic brands: known generally but NOT for clothing
    'Nike': 3,          # shoe/athletic brand, not a clothing destination
    'Adidas': 3,        # same — nobody goes to Adidas for shirts
    'Puma': 2,          # even less relevant for clothing
    'Under Armour': 2,  # gym gear, not clothing
    'Champion': 3,      # Reverse Weave hoodie gives it some clothing cred
    'Columbia': 2,      # outdoor brand, not a clothing brand
    'Fabletics': 2,     # activewear niche
    'Converse': 1,      # shoe brand
    'Crocs': 1,         # shoe brand
    'Skechers': 1,      # shoe brand
    'Vans': 2,          # primarily shoes, some clothing
    'Timberland': 2,    # boot brand

    # Tier 1 — genuinely top-of-mind for clothing
    'Zara': 5,
    'H&M': 5,
    'Uniqlo': 5,
    'Gap': 5,
    'Old Navy': 4,
    'Levi\'s': 5,       # denim is clothing
    'Carhartt': 4,
    'American Eagle': 4,
    'Abercrombie & Fitch': 4,

    # Tier 2
    'Calvin Klein': 5,
    'Ralph Lauren Polo': 5,  # was 3, should be 5 — iconic for clothing
    'Tommy Hilfiger': 5,
    'Hugo Boss': 4,
    'Lululemon': 3,     # was 5, athleisure — not general clothing
    'The North Face': 2, # outdoor brand
    'Arc\'teryx': 2,    # outdoor/tech brand
    'On Running': 2,    # shoe brand
    'Gymshark': 2,      # gym wear only
    'Patagonia': 2,     # outdoor brand
    'New Balance': 2,   # shoe brand
    'ASICS': 1,         # shoe brand
    'Hoka': 1,          # shoe brand
    'Dr. Martens': 1,   # shoe brand
    'Birkenstock': 1,   # shoe brand
    'UGG': 1,           # shoe brand
    'Thursday Boots': 1, # shoe brand
    'Cole Haan': 2,     # shoe brand
    'ECCO': 1,          # shoe brand
    'Lacoste': 4,       # polo shirts — genuine clothing brand
    'J.Crew': 5,        # was 4, very top-of-mind for men's clothing
    'Brooks Brothers': 4,
    'Banana Republic': 4,
    'Bonobos': 3,
    'Massimo Dutti': 3,
    'G-Star RAW': 3,
    'True Religion': 3,
    'Michael Kors': 2,  # more known for bags/accessories
    'Guess': 3,
    'Rains': 2,         # rain jackets niche
    'Diesel': 3,
    'Fjällräven': 2,    # outdoor/bags
    'Save the Duck': 2,

    # Tier 3 — these are THE brands for contemporary menswear
    'Theory': 4,        # was 3, very well-known contemporary brand
    'Reiss': 3,
    'COS': 3,
    'Club Monaco': 3,
    'AllSaints': 3,
    'Coach': 1,         # was 4!! — bags brand, NOT a clothing brand
    'Salomon': 1,       # was 4!! — shoe/outdoor brand, NOT clothing
    'Todd Snyder': 2,
    'APC': 3,
    'Emporio Armani': 4,
    'Schott NYC': 3,    # was 4, leather jackets are niche
    'Golden Goose': 1,  # shoe brand
    'Mackage': 2,       # outerwear
    'Moose Knuckles': 1, # outerwear
    'BAPE': 2,
    'Falconeri': 1,     # knitwear specialist
    'Vilebrequin': 1,   # swim brand

    # Tier 4
    'Stone Island': 3,
    'Moncler': 3,       # known but mainly for outerwear
    'Canada Goose': 2,  # outerwear brand, not clothing
    'Luca Faloni': 1,   # niche
    'Golden Goose': 1,

    # Tier 5 — designer brands: fame for CLOTHING specifically
    'Gucci': 5,
    'Louis Vuitton': 5,
    'Prada': 5,
    'Saint Laurent': 4,
    'Dior': 5,
    'Hermès': 4,        # more known for bags/scarves than clothing
    'Balenciaga': 4,
    'Versace': 5,
    'Dolce & Gabbana': 4,
    'Giorgio Armani': 5,
    'Burberry': 5,
    'Fendi': 4,
    'Tom Ford': 3,      # more fragrance/eyewear now
    'Brunello Cucinelli': 2,  # niche luxury
    'Loro Piana': 2,    # niche luxury
    'Zegna': 3,
    'Bottega Veneta': 3, # more known for bags
    'Bergdorf Goodman': 1, # it's a store, not a brand
    'Brioni': 2,
    'Ferragamo': 2,     # more shoes
    'Loewe': 2,         # more bags
    'Valentino': 3,
    'Givenchy': 3,
    'Off-White': 3,
    'Maison Margiela': 2,
    'Jil Sander': 2,
    'Alexander McQueen': 3,
    'Rick Owens': 2,
    'Fear of God': 2,
    'Thom Browne': 2,
    'Balmain': 3,
    'Amiri': 2,
    'Dries Van Noten': 2,
    'Comme des Garçons': 3,
    'Lanvin': 2,
    'Isaia': 2,
    'Kiton': 2,

    # Other fixes
    'Hollister': 4,
    'Urban Outfitters': 3,
    'Lucky Brand': 3,
    'Armani Exchange': 3,
    'Peter Manning': 1,
    'Mack Weldon': 1,
    'Cuts': 1,
}

# ── WATCHES ──
# When men think watches: Rolex, Apple Watch, Casio, Fossil, Seiko
overrides['watches'] = {
    'Casio': 5,
    'G-Shock': 5,
    'Apple Watch': 5,
    'Fossil': 4,
    'Seiko 5': 4,
    'Timex': 4,
    'Garmin': 4,       # was 2 — very well-known for smartwatches
    'Invicta': 3,      # was 4 — infamous more than famous
    'Citizen Quartz': 4, # was 3
    'Swatch': 4,       # was 2 — very well-known
    'Bulova': 3,       # was 4
    'TAG Heuer': 5,
    'Omega': 5,
    'Rolex': 5,
    'Cartier': 5,
    'Hamilton': 3,     # was 4
    'Tissot': 4,
    'Hublot': 4,       # was 3 — well-known luxury
    'Breitling': 4,    # was 3
    'Grand Seiko': 2,  # niche enthusiast
    'Patek Philippe': 4, # was 2 — famous name even if most can't afford
    'Audemars Piguet': 3, # was 2 — Royal Oak is iconic
    'Richard Mille': 3,  # was 2 — celebrity association
    'Tudor': 4,        # was 3 — growing fast
    'Movado': 3,
    'Mondaine': 2,     # was 3
    'Daniel Wellington': 4, # was 3 — huge social media presence
    'MVMT': 3,
    'Nixon': 2,        # was 3
    'Skagen': 2,       # was 3
    'Piaget': 2,       # was 3
}

# ── FRAGRANCES ──
# When men think fragrances: Dior Sauvage, Bleu de Chanel, Acqua di Gio
overrides['fragrances'] = {
    'Adidas': 3,       # was 5 — cheap body spray, not what you think of
    'Old Spice': 5,    # genuinely top-of-mind
    'Axe / Lynx': 5,   # everyone knows Axe
    'Dior': 5,         # Sauvage is THE men's fragrance
    'Chanel': 5,       # Bleu de Chanel
    'Giorgio Armani': 5, # Acqua di Gio
    'Versace': 5,      # Dylan Blue, Eros
    'Calvin Klein': 5,  # CK One
    'Hugo Boss': 4,
    'Paco Rabanne': 4,  # was 3 — 1 Million is very popular
    'Ralph Lauren': 4,  # was 5 — known but not top-of-mind for fragrance
    'Tommy Hilfiger': 3, # was 5 — not really known for fragrances
    'Dolce & Gabbana': 5, # Light Blue
    'Burberry': 3,     # was 5 — not top-of-mind for fragrance
    'Prada': 4,        # was 5 — Luna Rossa growing
    'Gucci': 4,        # was 5 — Guilty
    'Coach': 2,        # was 4 — not known for fragrances
    'Kenneth Cole': 2,  # was 4
    'Guess': 2,        # was 4
    'Lacoste': 2,      # was 4
    'Jovan': 2,        # was 4 — dated brand
    'Stetson': 1,      # was 4 — very dated
    'Nautica Voyage': 3, # was 4 — budget classic
    'Brut': 2,         # was 4 — very dated
    'Jean Paul Gaultier': 4, # was 3 — Le Male is iconic
    'Issey Miyake': 3,
    'Tom Ford (Signature)': 4, # was 3 — very well-known
    'Tom Ford Private Blend': 3,
    'Creed': 4,        # was 3 — Aventus is famous
    'Le Labo': 3,      # Santal 33
    'Maison Francis Kurkdjian': 3, # Baccarat Rouge
    'Cartier': 3,      # was 5 — not top-of-mind for fragrance
    'Hermès': 3,       # was 5 — not top-of-mind for fragrance
    'Bvlgari': 3,      # was 2
    'Carolina Herrera': 3,
    'Louis Vuitton': 3, # was 5 — not known for fragrances
    'Yves Saint Laurent': 4, # was 3 — Y, La Nuit
    'Valentino': 3,    # was 4
    'Givenchy': 3,     # was 4
    'Acqua di Parma': 3,
    'Jo Malone': 3,
    'Byredo': 2,       # was 1 — growing
    'Aesop': 2,        # was 1 — growing
    'Parfums de Marly': 3,
    'Diptyque': 2,     # was 3
    'Penhaligon\'s': 2, # was 3
    'Kilian': 2,       # was 3
    'Floris London': 1, # was 3
    'Roja Parfums': 1,  # was 3
    'Xerjoff': 1,       # was 3
    'Amouage': 2,       # was 3
    'Clive Christian': 1, # was 3
    'Frederic Malle': 2, # was 3
    'Nishane': 1,       # was 3
    'Tiziana Terenzi': 1, # was 3
    'Bond No. 9': 2,    # was 3
    'Trudon': 1,        # was 2
    'Memo Paris': 1,    # was 3
    'Serge Lutens': 1,  # was 3
    'Maison Margiela REPLICA': 3,
    'Initio': 2,        # was 3
    'Azzaro': 3,
    'Davidoff': 3,      # was 2 — Cool Water is classic
    'Playboy': 1,       # was 2
    'STR8': 1,          # was 2
    'English Leather': 1, # was 2
    'Perry Ellis': 2,
    'John Varvatos': 2, # was 3
    'Montblanc': 3,     # was 2 — Explorer/Legend growing
}

# ── SHOES ──
# When men think shoes: Nike, Adidas, New Balance, Converse, Vans
overrides['shoes'] = {
    'Converse': 5,
    'Vans': 5,
    'Nike (Entry)': 5,  # was 4
    'Adidas (Entry)': 5, # was 4
    'Skechers': 4,      # was 5 — well-known but not aspirational
    'Puma': 4,          # was 5
    'Crocs': 4,         # was 5 — well-known but niche
    'New Balance': 5,
    'Timberland': 5,
    'Dr. Martens': 4,
    'Cole Haan': 3,     # was 4
    'Clarks': 4,
    'Birkenstock': 4,
    'HOKA': 4,
    'ON Running': 3,    # was 4
    'Reebok': 3,        # was 2
    'FILA': 2,
    'Hush Puppies': 2,  # was 3
    'Steve Madden': 3,
    'Aldo': 3,          # was 4
    'ECCO': 3,          # was 4
    'Allbirds': 3,
    'Veja': 2,          # was 3
    'Nike (Premium)': 3, # was 2
    'Golden Goose': 3,  # was 4 — growing but still niche
    'Red Wing': 3,
    'Blundstone': 3,
    'Thursday Boots': 2,
    'Gucci': 4,         # was 5 — known for shoes but not #1
    'Prada': 4,         # was 5
    'Common Projects': 2, # was 3
    'Allen Edmonds': 3,  # was 2
    'Magnanni': 2,      # was 3
    'Koio': 1,          # was 3
    'RM Williams': 2,   # was 3
    'Grenson': 2,       # was 3
    'Salvatore Ferragamo': 3,
    'Santoni': 2,       # was 3
    'Bottega Veneta': 3, # was 4
    'Tod\'s': 2,        # was 3
    'Christian Louboutin': 3,
    'Church\'s': 2,
    'Crockett & Jones': 2,
    'John Lobb (RTW)': 1, # was 2
}

# ── EYEWEAR ──
# When men think eyewear: Ray-Ban, Oakley, Warby Parker
overrides['eyewear'] = {
    'Ray-Ban': 5,
    'Oakley': 5,
    'Warby Parker': 5,  # was 4 — very top-of-mind
    'Prada': 4,         # was 5
    'Gucci': 4,         # was 5
    'Saint Laurent': 3, # was 5
    'Versace': 3,       # was 5
    'Dior': 3,          # was 5
    'Burberry': 3,      # was 5
    'Persol': 4,
    'Maui Jim': 4,
    'Hugo Boss': 3,     # was 4
    'Oliver Peoples': 3, # was 2 — growing
    'Cartier': 4,       # was 5
    'Tom Ford': 3,      # was 2
    'Thom Browne': 2,   # was 4 — niche
    'Bottega Veneta': 2, # was 4
    'Gentle Monster': 3,
    'Carrera': 3,       # was 2
    'Zenni Optical': 3, # was 2 — well-known online
    'EyeBuyDirect': 2,
    'Montblanc': 2,
    'Cazal': 2,
    'Mr. Leight': 2,    # was 3
    'Moscot': 2,        # was 1
    'Lindberg': 2,      # was 1
    'ic! berlin': 1,
    'Barton Perreira': 1,
    'Matsuda': 1,
    'Chrome Hearts': 2,
}

# ── WINTER ──
# When men think winter outerwear: North Face, Canada Goose, Patagonia, Columbia
# Brands like Theory, Coach, Levi's etc. are NOT winter brands
overrides['winter'] = {
    # Top-of-mind winter brands
    'The North Face': 5,  # tier 2 ow
    'Canada Goose': 5,    # tier 4 ow — THE winter brand
    'Patagonia': 5,       # tier 2
    'Columbia': 5,        # tier 1 bt — was 4
    'Arc\'teryx': 5,      # tier 3 — was 4
    'Moncler': 5,         # tier 5 — was 4, THE luxury winter brand
    'Uniqlo': 4,          # Heattech makes it relevant for winter

    # Popular winter brands
    'Eddie Bauer': 4,
    'L.L.Bean': 4,
    'Helly Hansen': 4,
    'REI Co-op': 4,
    'Woolrich': 3,        # was 4
    'Barbour': 4,
    'Timberland': 4,      # was 5 for bt — boots yes
    'Sorel': 4,           # was 3 — well-known for winter boots
    'Schott NYC': 3,      # was 4

    # NOT top-of-mind for winter — these are clothing/fashion brands
    'H&M': 3,             # was 5 — has winter stuff but not known for it
    'Old Navy': 3,        # was 5
    'Calvin Klein': 2,    # was 5 — not a winter brand
    'Tommy Hilfiger': 2,  # was 5
    'Nike': 2,            # was 5 — not a winter brand
    'Adidas': 2,          # was 5 — not a winter brand
    'Under Armour': 2,    # was 5
    'Puma': 2,            # was 5
    'Lululemon': 2,       # was 5 — athleisure, not winter
    'New Balance': 1,     # was 5 — shoe brand
    'Levi\'s': 2,         # was 5 — denim, not winter
    'Champion': 2,        # was 5
    'Gap': 3,             # was 5
    'Zara': 3,            # was 5
    'Polo Ralph Lauren': 3, # was 5
    'BOSS': 3,            # was 4
    'Banana Republic': 2, # was 4
    'Jack Wolfskin': 3,   # was 4 — popular in Europe
    'Massimo Dutti': 2,   # was 4
    'Lands\' End': 3,     # was 4
    'Superdry': 2,        # was 4 — not really winter
    'Kenneth Cole': 2,    # was 4
    'DKNY': 2,            # was 4
    'Guess': 2,           # was 4
    'Express': 2,         # was 4
    'Michael Kors': 2,    # was 4 — bags brand
    'Coach': 2,           # was 4 — bags brand
    'Lacoste': 2,         # was 4
    'Cole Haan': 2,       # was 4 — shoe brand
    'Rains': 3,           # was 4 — rain gear specialist
    'Diesel': 2,          # was 4
    'Emporio Armani': 2,  # was 4
    'Armani Exchange': 2, # was 4
    'G-Star RAW': 2,      # was 4
    'Fjällräven': 4,      # outdoor brand, good for winter
    'Salomon': 3,         # was 4 — outdoor but more shoes
    'Mango Man': 2,       # was 4
    'ASOS': 2,            # was 4
    'American Eagle': 2,  # was 4
    'Vineyard Vines': 2,  # was 4 — summer brand
    'Ben Sherman': 2,     # was 4
    'Target Goodfellow': 2, # was 4
    'Gymshark': 1,        # was 4 — gym brand
    'Fabletics': 1,       # was 4 — gym brand
    'Hollister': 2,       # was 4
    'Aéropostale': 2,     # was 4
    'Forever 21': 2,      # was 4
    'Primark': 2,         # was 4
    'Shein': 2,           # was 4
    'Urban Outfitters': 2, # was 4
    'Lucky Brand': 2,     # was 4
    'Wrangler': 1,        # was 4
    'Kirkland Signature': 2, # was 4
    'Ted Baker': 2,       # was 3
    'AllSaints': 3,
    'Alpha Industries': 4, # MA-1 bomber is iconic for winter
    'Stone Island': 4,
    'Nautica': 2,         # was 4
    'Dockers': 2,         # was 4 — not winter

    # Properly rated winter specialists
    'Mountain Hardwear': 3,
    'Marmot': 3,
    'Outdoor Research': 3,
    'Mammut': 3,          # was 2
    'Montbell': 3,        # was 2
    'Norrøna': 2,
    'Rab': 3,             # was 2
    'Moose Knuckles': 3,
    'Parajumpers': 3,
    'Mackage': 4,         # was 3 — well-known for winter coats
    'Nobis': 2,
    'Save the Duck': 2,   # was 3

    # Luxury brands — not known FOR winter
    'Prada': 3,           # was 5
    'Gucci': 3,           # was 5
    'Saint Laurent': 3,   # was 5
    'Dior': 3,            # was 5
    'Louis Vuitton': 3,   # was 5
    'Fendi': 3,           # was 5
    'Giorgio Armani': 3,  # was 5
    'Balenciaga': 3,      # was 5
    'Versace': 3,         # was 5
    'Dolce & Gabbana': 3, # was 5
    'Burberry': 4,        # was 5 — trench coat IS Burberry
    'Bottega Veneta': 2,  # was 4
    'Givenchy': 2,        # was 4
    'Celine': 2,          # was 4
    'Loewe': 2,           # was 4
    'Thom Browne': 2,     # was 4
    'Alexander McQueen': 2, # was 4
    'Balmain': 2,         # was 4
    'Maison Margiela': 2, # was 4
    'Off-White': 2,       # was 4
    'Rick Owens': 2,      # was 4
    'Valentino': 2,       # was 4
    'Comme des Garçons': 2, # was 4

    # Other fashion brands rated too high for winter
    'Stüssy': 2,         # was 3
    'Kith': 2,
    'Fear of God Essentials': 2, # was 3
    'BAPE': 2,            # was 3
    'Aimé Leon Dore': 1,  # was 2
    'Noah': 1,            # was 2
    'Psycho Bunny': 1,    # was 3
    'Robert Graham': 1,   # was 3
    'Scotch & Soda': 1,   # was 3
    'J.Press': 2,         # was 3
    'Paul Smith': 2,      # was 3
    'A.P.C.': 2,          # was 3
    'Sandro': 2,          # was 3
    'AMI Paris': 2,       # was 3
    'Acne Studios': 2,    # was 3
    'Theory': 2,          # was 3
    'Reiss': 2,           # was 3
    'Club Monaco': 2,     # was 3
    'Todd Snyder': 1,     # was 2
    'Vince': 1,           # was 2
    'NN07': 1,            # was 2
    'Norse Projects': 2,
    'Our Legacy': 1,      # was 3
    'The Kooples': 2,     # was 3
    'Zadig & Voltaire': 2, # was 3
    'John Varvatos': 1,   # was 3
    'J.Crew': 3,          # was 4
    'COS': 2,             # was 3
    'Abercrombie & Fitch': 2, # was 4
    'Suitsupply': 2,      # was 3
    'Charles Tyrwhitt': 1, # was 3
    'Brooks Brothers': 2, # was 4
    'Madewell': 1,        # was 3
    'Frank and Oak': 1,   # was 3
    'Indochino': 1,       # was 3

    # UGG for boots
    'UGG': 3,             # was 4
    'Blundstone': 3,

    # Herno, Belstaff are legit winter
    'Herno': 3,
    'Belstaff': 3,

    # Danner, Red Wing for winter boots
    'Danner': 2,
    'Red Wing Heritage': 2,

    # Ralph Lauren Purple Label etc
    'Ralph Lauren Purple Label': 2, # was 3
    'Brioni': 1,         # was 3
    'Kiton': 1,          # was 3
    'Dunhill': 1,        # was 3
    'Isaia': 1,          # was 3
    'Canali': 2,         # was 3
    'Corneliani': 1,     # was 2
    'Boglioli': 1,       # was 2
    'Boggi Milano': 1,   # was 2

    'Marc New York': 2,
    'MUJI': 1,           # was 2

    # Smartwool, Icebreaker for base layers
    'Smartwool': 4,      # was 3 — very well-known for winter base layers
    'Icebreaker': 3,
    'Darn Tough': 3,

    # Japanese/scandinavian technical
    'Goldwin': 1,        # was 2
    'Descente Allterrain': 2,
    'TATRAS': 2,         # was 3
    'Peuterey': 2,       # was 3
    'Fusalp': 1,         # was 2
    'Bogner': 2,         # was 3 — ski brand

    # Properly niche
    'Bonobos': 1,        # was 3
    'Pendleton': 2,      # was 3
    'Buck Mason': 1,     # was 2
    'Flint and Tinder': 1, # was 2
    'Taylor Stitch': 1,  # was 2
    'Billy Reid': 1,     # was 2
    'Faherty': 1,        # was 2
    'Outerknown': 1,     # was 2
    'Vuori': 1,          # was 2
    'Rhone': 1,          # was 2

    # Fashion brands that just happen to sell coats
    'Jacquemus': 1,      # was 3
    'Wales Bonner': 1,   # was 3
    'Casablanca': 1,     # was 3
    'Bode': 1,           # was 2
    'James Perse': 1,    # was 2
    'Palm Angels': 2,    # was 3
    'Y-3': 1,            # was 3
    'Rhude': 1,          # was 3
    'R13': 1,            # was 3
    'Isabel Marant': 1,  # was 3
    'Fear of God': 2,    # was 3
    'Amiri': 1,          # was 3
    'Helmut Lang': 1,    # was 3
    'Lemaire': 1,        # was 3
    'Sacai': 1,          # was 3
    'Dries Van Noten': 1, # was 3
    'Lanvin': 1,         # was 3
    'Ferragamo': 1,      # was 3
    'Jil Sander': 1,     # was 3
    'Etro': 1,           # was 2
    'J.Lindeberg': 2,
    'Tiger of Sweden': 1, # was 2
    'Hackett London': 1, # was 2
    'Lardini': 1,        # was 2
    'IRO': 1,            # was 2
    'Filippa K': 1,      # was 2
    'Barena Venezia': 1,
    'Margaret Howell': 1,
    'Peter Millar': 1,   # was 2
    'Rowing Blazers': 1, # was 2
    'Alex Mill': 1,      # was 2
    'Rodd & Gunn': 1,    # was 2
    'Spier & Mackay': 1, # was 2
    'Johnnie-O': 1,      # was 2 — coastal casual, not winter
    'Reigning Champ': 1, # was 2
    'Falconeri': 1,      # was 2
    'Snow Peak': 1,      # was 2
    'Kith': 1,           # was 2
    'Iron Heart': 1,     # was 2
}

# ── BAGS ──
# When men think bags: Louis Vuitton, North Face backpack, Samsonite
overrides['bags'] = {
    'Louis Vuitton': 5,
    'Gucci': 5,
    'Coach': 5,         # was 4 — Coach IS known for bags
    'Samsonite': 4,     # was 3
    'JanSport': 4,      # was 3 — iconic backpack
    'Herschel Supply': 4, # was 3
    'Fjällräven': 4,    # Kånken is iconic
    'North Face': 4,    # was 3
    'Patagonia': 3,     # was 4
    'Tumi': 4,          # was 3 — well-known for travel
    'Away': 4,          # was 3 — very well-known DTC luggage
    'Rimowa': 3,        # was 2
    'Filson': 3,
    'Goyard': 2,        # ultra-niche luxury
    'Montblanc': 3,     # was 2
    'Osprey': 3,        # was 2
    'Bellroy': 2,
    'Peak Design': 2,
    'Aer': 2,
    'Côte&Ciel': 1,     # was 2
    'Globe-Trotter': 1, # was 2
    'Troubadour': 1,    # was 2
    'Mystery Ranch': 1, # was 2
    'Briggs & Riley': 2,
    'Amazon Basics': 2,
}

# ── SKINCARE ──
# When men think skincare: CeraVe, Cetaphil, Dove
overrides['skincare'] = {
    'CeraVe': 5,        # was 4 — #1 men's skincare
    'Cetaphil': 5,       # was 4
    'Dove Men+Care': 5,  # was 4
    'Nivea': 4,          # was 2 — very well-known
    'Harry\'s': 3,
    'Duke Cannon': 3,    # was 4
    'The Ordinary': 4,   # was 2 — huge now
    'Bulldog': 3,        # was 4
    'Kiehl\'s': 4,       # was 3
    'Clinique': 3,
    'Jack Black': 3,
    'Paula\'s Choice': 3,
    'SkinCeuticals': 2,
    'Drunk Elephant': 3,
    'Lab Series': 2,
    'Lumin': 1,          # was 2
    'Brickell': 1,       # was 2
    'La Mer': 2,         # was 3 — niche luxury
    'Aesop': 2,          # was 1
    'Tom Ford': 1,       # was 2
}

# ── HAIRCARE ──
# When men think haircare: American Crew, Suavecito
overrides['haircare'] = {
    'American Crew': 5,  # was 4 — #1 men's hair brand
    'Suavecito': 4,      # was 2 — very popular for pomade
    'Baxter of California': 3,
    'Hanz de Fuko': 3,   # was 2
    'Layrite': 3,        # was 2
    'Blind Barber': 2,   # was 3
    'Kevin Murphy': 3,   # was 2 — well-known salon brand
    'Redken': 3,         # was 2
    'Bumble and bumble': 3, # was 2
    'Aveda': 3,          # was 2
    'Oribe': 2,
}

# ── UNDERWEAR ──
# When men think underwear: Calvin Klein, Hanes, Fruit of the Loom
overrides['underwear'] = {
    'Calvin Klein': 5,
    'Hanes': 5,          # was 4
    'Fruit of the Loom': 5, # was 4
    'Tommy John': 4,     # was 3 — big advertising push
    'MeUndies': 3,       # was 4
    'Nike': 3,           # was 4
    'Polo Ralph Lauren': 4, # was 4
    'Under Armour': 3,   # was 4
    'Adidas': 3,         # was 4
    'Hugo Boss': 3,      # was 4
    'Saxx': 3,           # was 2 — growing
    'Pair of Thieves': 3, # was 3
    'Tommy Hilfiger': 4, # was 4
    'Kirkland Signature': 3, # was 3
    'Lacoste': 2,        # was 3
    'Mack Weldon': 2,    # was 3
    'Duluth Trading': 3, # was 2
    '2(X)IST': 2,        # was 3
    'Ethika': 2,         # was 3
    'Versace': 2,        # was 3
    'Emporio Armani': 2, # was 3
    'Comme des Garçons': 1, # was 2
    'Zimmerli': 1,       # was 2
    'Hanro': 1,          # was 2
    'Sunspel': 1,        # was 2
    'Derek Rose': 1,     # was 2
}

# ── SOCKS ──
# When men think socks: Nike, Hanes, Bombas
overrides['socks'] = {
    'Kirkland Signature': 4,
    'Bombas': 5,         # was 3 — massive advertising, top-of-mind
    'Nike': 5,           # was 5
    'Hanes': 5,          # was 5
    'Darn Tough': 4,     # was 3 — very well-known in outdoor
    'Smartwool': 4,      # was 3
    'Happy Socks': 4,    # was 3
    'Gold Toe': 4,       # was 3
    'Stance': 3,         # was 3
    'Falke': 2,
    'Pantherella': 1,    # was 2
    'Marcoliani': 1,     # was 2
    'Bresciani': 1,      # was 2
    'Tabio': 1,          # was 2
    'Corgi': 1,          # was 2
    'Dapper Classics': 1, # was 2
    'Sozzi Calze': 1,    # was 2
}

# ── KNITWEAR ──
# When men think knitwear: Uniqlo, J.Crew, Ralph Lauren, then specialists
overrides['knitwear'] = {
    # Top-of-mind for knitwear/sweaters
    'Uniqlo': 5,         # cashmere sweaters are famous
    'J.Crew': 4,         # was 3
    'Ralph Lauren': 3,   # was 2
    'Calvin Klein': 3,   # was 2
    'Abercrombie & Fitch': 3, # was 2
    'H&M': 3,           # was 2
    'Banana Republic': 3, # was 2
    'COS': 3,           # was 2
    'Lacoste': 3,        # was 2
    'Fred Perry': 3,     # was 2
    'Tommy Hilfiger': 3, # was 2
    'Brooks Brothers': 3, # was 2

    # Well-known knitwear specialists
    'Luca Faloni': 2,
    'Gran Sasso': 2,
    'Johnstons of Elgin': 2,
    'John Smedley': 2,
    'Dale of Norway': 3,  # was 2 — well-known for Nordic sweaters
    'Missoni': 4,        # was 3 — famous for knitwear

    # Luxury brands — known generally but not FOR knitwear
    'Brunello Cucinelli': 3, # was 2 — known for cashmere
    'Loro Piana': 3,     # was 2 — known for cashmere
    'Hermès': 2,         # was 1 — not known for knitwear
    'Gucci': 2,          # was 2
    'Prada': 2,          # was 2
    'Dior': 2,           # was 2
    'Saint Laurent': 2,  # was 2
    'Louis Vuitton': 2,  # was 2
    'Bottega Veneta': 2, # was 2
    'Versace': 2,        # was 2
    'Dolce & Gabbana': 2, # was 2
    'Fendi': 2,          # was 2
    'Balenciaga': 2,     # was 2
    'Thom Browne': 2,    # was 2

    # Popular mainstream
    'Gap': 3,            # was 2
    'Old Navy': 3,       # was 2
    'Zara': 3,           # was 2
    'Everlane': 3,       # was 2
    'Massimo Dutti': 2,
    'Hugo Boss': 3,      # was 2
    'Suitsupply': 2,

    # Premium contemporary — mid-fame for knitwear
    'Theory': 3,         # was 2 — merino sweaters known
    'Reiss': 2,
    'Vince': 3,          # was 2 — known for cashmere
    'Norse Projects': 2,
    'A.P.C.': 2,
    'AllSaints': 2,

    # DTC cashmere brands
    'Quince': 3,         # was 2 — well-known DTC cashmere
    'NAADAM': 2,
    'Falconeri': 2,

    # Heritage knitwear
    'Inis Meáin': 2,
    'S.N.S. Herning': 1,
    'Dehen 1920': 1,
    'Pendleton': 3,      # was 2 — well-known heritage

    # Various
    'Nike': 1,           # was 1 — not known for knitwear
    'Adidas': 1,         # was 1
    'Under Armour': 1,   # was 1
    'Champion': 2,       # was 2 — has some knitwear
    'Lululemon': 2,      # was 1
    'Columbia': 1,       # was 1
    'The North Face': 1, # was 1
    'Patagonia': 2,      # was 1 — Better Sweater is well-known
    'Carhartt': 2,       # was 2
}

# ============================================================
# APPLY OVERRIDES
# ============================================================

changes = 0
for g in guides:
    gid = g['id']
    if gid not in overrides:
        continue
    ov = overrides[gid]
    for b in g['brands']:
        if b['name'] in ov:
            old = b.get('fame', 2)
            new = ov[b['name']]
            if old != new:
                b['fame'] = new
                changes += 1

print(f"Applied {changes} fame score changes")

# Print new distribution
for g in guides:
    fames = {}
    for b in g['brands']:
        f = b.get('fame', 2)
        fames[f] = fames.get(f, 0) + 1
    print(f"  {g['id']}: {dict(sorted(fames.items()))}")

# ============================================================
# UPDATE HTML
# ============================================================

# Replace the JSON data
new_json = json.dumps(guides, ensure_ascii=False)
html = html[:m.start(1)] + new_json + html[m.end(1):]

# Update fame labels in JS
html = html.replace(
    'var labels = {5:"Iconic",4:"Mainstream",3:"Well-Known",2:"Established",1:"Niche"};',
    'var labels = {5:"Go-To",4:"Popular",3:"Familiar",2:"Under the Radar",1:"Niche"};'
)

# Update CSS for fame badges — make them much more visually distinct
old_css = """.fame{font-size:.55rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:1px 5px;border-radius:4px;margin-left:auto;white-space:nowrap;flex-shrink:0;}
.fame-5{background:#C45D3E;color:#fff;}
.fame-4{background:#7B9EA8;color:#fff;}
.fame-3{background:#C49A5C;color:#fff;}
.fame-2{background:var(--bg2);color:var(--fg3);border:1px solid var(--line);}
.fame-1{background:transparent;color:var(--fg3);border:1px dashed var(--fg3);}"""

new_css = """.fame{font-size:.55rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:1px 5px;border-radius:4px;margin-left:auto;white-space:nowrap;flex-shrink:0;}
.fame-5{background:#C45D3E;color:#fff;font-size:.6rem;padding:2px 7px;}
.fame-4{background:#1A1816;color:#fff;}
.fame-3{background:transparent;color:var(--fg2);border:1.5px solid var(--fg3);}
.fame-2{background:transparent;color:var(--fg3);font-size:.5rem;font-weight:400;letter-spacing:.03em;}
.fame-1{background:transparent;color:var(--fg3);border:1px dashed var(--fg3);font-size:.5rem;font-weight:400;}"""

html = html.replace(old_css, new_css)

# Update isNonCore to also check knitwear
html = html.replace(
    'function isNonCore(b){\n  return (b.tags||[]).indexOf("not-winter-core") >= 0;\n}',
    'function isNonCore(b){\n  var t = b.tags||[];\n  return t.indexOf("not-winter-core") >= 0 || t.indexOf("not-knitwear-core") >= 0;\n}'
)

with open('prism.html', 'w') as f:
    f.write(html)

print("\nDone! Updated prism.html with:")
print("  - Context-specific fame scores")
print("  - New labels: Go-To, Popular, Familiar, Under the Radar, Niche")
print("  - More distinct CSS for each fame level")
print("  - isNonCore now checks both winter and knitwear tags")
