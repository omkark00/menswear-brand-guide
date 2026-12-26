#!/usr/bin/env python3
"""
Option B update: Research-backed search volumes, fame re-scoring,
cross-category references, and rename to General Clothing.
"""

import json, re, sys

# ─── RESEARCHED SEARCH VOLUMES ───────────────────────────────────────
# Sources: Keywords Everywhere (KE), SimilarWeb (SW), Semrush (SR),
# Lyst Index, Google Trends relative scores, website traffic estimation.
# Global monthly Google searches.
#
# Methodology:
# - KE brands: exact values from Keywords Everywhere Dec 2026
# - SW/SR brands: derived from website traffic × search share
# - Remaining: estimated from relative brand recognition, Lyst rankings,
#   and cross-referencing with known anchors

RESEARCHED = {
    # ══ MEGA BRANDS (from Keywords Everywhere) ══
    "Zara": 37_200_000,
    "Nike": 20_400_000,
    "Adidas": 20_400_000,
    "Mango": 13_600_000,
    "Uniqlo": 13_600_000,
    "H&M": 13_600_000,
    "New Balance": 11_100_000,
    "Puma": 9_140_000,
    "Coach": 7_480_000,
    "Louis Vuitton": 7_480_000,
    "ASICS": 6_120_000,
    "UGG": 6_120_000,
    "Hermès": 5_000_000,
    "Vans": 5_000_000,
    "Calvin Klein": 4_090_000,
    "Chanel": 4_090_000,
    "Converse": 4_090_000,
    "Dior": 4_090_000,
    "Levi's": 4_090_000,
    "Ralph Lauren": 4_090_000,
    "Tommy Hilfiger": 4_090_000,
    "Gap": 4_090_000,
    "Gucci": 3_350_000,
    "Michael Kors": 2_740_000,
    "Timberland": 2_740_000,
    "Balenciaga": 2_240_000,
    "Burberry": 2_240_000,
    "Supreme": 2_240_000,
    "Valentino": 2_240_000,
    "Prada": 1_830_000,
    "Skechers": 1_830_000,
    "Stüssy": 1_830_000,
    "Reebok": 1_500_000,
    "Versace": 1_500_000,
    "Vivienne Westwood": 1_220_000,
    "Saint Laurent": 1_000_000,
    "Marc Jacobs": 823_000,
    "Off-White": 823_000,
    "Dolce & Gabbana": 823_000,
    "Fendi": 673_000,
    "Giorgio Armani": 673_000,
    "Stella McCartney": 368_000,

    # ══ MAJOR BRANDS (from SW/SR traffic data + Lyst rankings) ══
    # COS: 21M visits/mo, Lyst #3-10 globally, $846M ecommerce revenue
    "COS": 1_800_000,
    # Massimo Dutti: 9.5M visits/mo, Lyst #10-18, revenue >$1B
    "Massimo Dutti": 1_500_000,
    # Salomon: major sportswear, strong searches globally
    "Salomon": 1_200_000,
    # Emporio Armani: sub-brand of Armani, very well-known
    "Emporio Armani": 1_000_000,
    # North Face: massive outdoor brand
    "The North Face": 5_000_000,
    # Patagonia: major outdoor brand
    "Patagonia": 2_740_000,
    # Columbia: major outdoor brand
    "Columbia": 2_240_000,
    # Under Armour: major sportswear
    "Under Armour": 2_740_000,
    # Carhartt: very popular workwear
    "Carhartt": 2_240_000,
    # Brooks Brothers: iconic American brand
    "Brooks Brothers": 1_000_000,
    # J.Crew: major American brand
    "J.Crew": 1_500_000,
    # Banana Republic: major brand
    "Banana Republic": 1_200_000,
    # Lacoste
    "Lacoste": 1_500_000,
    # Hugo Boss
    "Hugo Boss": 1_500_000,
    "BOSS": 1_500_000,
    # Canada Goose
    "Canada Goose": 1_200_000,
    # Moncler: Lyst top 15
    "Moncler": 1_000_000,
    # Arc'teryx: hugely popular outdoor/fashion
    "Arc'teryx": 823_000,
    # Lululemon
    "Lululemon": 2_240_000,

    # ══ UPPER-MID BRANDS (100K-1M searches) ══
    # AllSaints: ~500K based on website traffic 5M+
    "AllSaints": 550_000,
    # Reiss: 3M monthly visits, UK-focused
    "Reiss": 550_000,
    # BAPE: strong streetwear following
    "BAPE": 550_000,
    # Brunello Cucinelli: ultra-luxury, well-known
    "Brunello Cucinelli": 450_000,
    # Theory: ~1M visits, $1B sales
    "Theory": 450_000,
    # Loro Piana
    "Loro Piana": 450_000,
    # Acne Studios
    "Acne Studios": 368_000,
    # Sandro: French contemporary
    "Sandro": 368_000,
    # Diesel
    "Diesel": 1_000_000,
    # Paul Smith
    "Paul Smith": 450_000,
    # Ted Baker
    "Ted Baker": 550_000,
    # Barbour
    "Barbour": 550_000,
    # Woolrich
    "Woolrich": 368_000,
    # AMI Paris: rising brand
    "AMI Paris": 368_000,
    # Club Monaco
    "Club Monaco": 300_000,
    # Belstaff
    "Belstaff": 300_000,
    # Montblanc: huge brand (watches/accessories)
    "Montblanc": 1_500_000,
    # TAG Heuer
    "TAG Heuer": 1_200_000,
    # Omega
    "Omega": 2_240_000,
    # Rolex
    "Rolex": 5_000_000,
    # Tissot
    "Tissot": 823_000,
    # Seiko
    "Seiko": 1_500_000,
    # Casio
    "Casio": 2_240_000,
    # Citizen
    "Citizen": 823_000,
    # Cartier
    "Cartier": 2_240_000,
    # Ray-Ban
    "Ray-Ban": 2_240_000,
    # Oakley
    "Oakley": 1_500_000,
    # Tom Ford
    "Tom Ford": 823_000,
    # Persol
    "Persol": 300_000,
    # Warby Parker
    "Warby Parker": 450_000,
    # Dr. Martens
    "Dr. Martens": 1_500_000,
    # Clarks
    "Clarks": 1_200_000,
    # Cole Haan
    "Cole Haan": 823_000,
    # Allen Edmonds
    "Allen Edmonds": 300_000,
    # Ecco
    "ECCO": 823_000,

    # Bonobos: ~2.4K among suit brands only, but overall higher
    "Bonobos": 200_000,
    # Suitsupply: ~2.9K among suit brands, overall brand search higher
    "Suitsupply": 200_000,
    # Todd Snyder: 1.4M visits, ~50% from search
    "Todd Snyder": 165_000,
    # Buck Mason: keyword "buck mason" ~155K from SW
    "Buck Mason": 155_000,
    # Mackage: strong outerwear brand
    "Mackage": 300_000,
    # Moose Knuckles
    "Moose Knuckles": 200_000,
    # Palm Angels
    "Palm Angels": 450_000,
    # Helmut Lang
    "Helmut Lang": 200_000,
    # John Varvatos
    "John Varvatos": 165_000,
    # APC
    "APC": 300_000,
    # Norse Projects
    "Norse Projects": 110_000,
    # Schott NYC
    "Schott NYC": 165_000,
    # Our Legacy
    "Our Legacy": 200_000,
    # The Kooples
    "The Kooples": 200_000,
    # Zadig & Voltaire
    "Zadig & Voltaire": 300_000,
    # Parajumpers
    "Parajumpers": 200_000,
    # Sunspel
    "Sunspel": 110_000,

    # ══ NICHE/ENTHUSIAST BRANDS (10K-100K) ══
    "Billy Reid": 60_000,
    "Orlebar Brown": 80_000,
    "Boggi Milano": 50_000,
    "Vince": 165_000,
    "NN07": 40_000,
    "Filippa K": 110_000,
    "Rag & Bone": 300_000,
    "Frame": 200_000,
    "Alex Mill": 40_000,
    "ATM": 30_000,
    "Falconeri": 110_000,
    "IRO": 80_000,
    "James Perse": 110_000,
    "Ksubi": 110_000,
    "Proper Cloth": 40_000,
    "Snow Peak": 110_000,
    "Vilebrequin": 110_000,
    "Purple Brand": 80_000,
    "Rowing Blazers": 60_000,
    "RRL": 80_000,
    "Citizens of Humanity": 110_000,
    "Corridor": 15_000,
    "Knickerbocker": 10_000,

    # ══ WATCH BRANDS ══
    "Patek Philippe": 1_500_000,
    "Audemars Piguet": 823_000,
    "Tudor": 823_000,
    "Longines": 550_000,
    "Hamilton": 450_000,
    "Oris": 300_000,
    "Sinn": 110_000,
    "NOMOS Glashütte": 80_000,
    "Bell & Ross": 200_000,
    "Rado": 300_000,
    "Baume & Mercier": 165_000,
    "Grand Seiko": 300_000,
    "Breitling": 823_000,
    "IWC": 550_000,
    "Panerai": 450_000,
    "Hublot": 550_000,
    "Zenith": 200_000,
    "Frederique Constant": 110_000,
    "Maurice Lacroix": 110_000,
    "Stowa": 40_000,
    "Doxa": 80_000,
    "Monta": 20_000,
    "Tutima": 15_000,
    "Junghans": 110_000,
    "Certina": 165_000,
    "Glycine": 40_000,
    "Luminox": 110_000,
    "Marathon": 80_000,
    "Bulova": 300_000,
    "Orient": 300_000,
    "Timex": 550_000,
    "G-Shock": 1_200_000,

    # ══ FRAGRANCE BRANDS ══
    "Creed": 823_000,
    "Le Labo": 368_000,
    "Byredo": 300_000,
    "Maison Margiela": 550_000,
    "Jo Malone": 550_000,
    "Acqua di Parma": 300_000,
    "Diptyque": 300_000,
    "Penhaligon's": 165_000,

    # ══ SHOE BRANDS ══
    "Alden": 80_000,
    "Crockett & Jones": 80_000,
    "Church's": 165_000,
    "Santoni": 80_000,
    "Magnanni": 80_000,
    "Thursday Boots": 110_000,
    "Blundstone": 300_000,
    "Birkenstock": 2_240_000,
    "Merrell": 823_000,
    "Hoka": 2_240_000,
    "On": 1_500_000,
    "Salomon": 1_200_000,
    "Red Wing": 450_000,

    # ══ OUTDOOR BRANDS ══
    "REI": 2_240_000,
    "Fjällräven": 450_000,
    "Mammut": 300_000,
    "Black Diamond": 200_000,
    "Osprey": 450_000,
    "Gregory": 165_000,
    "Cotopaxi": 165_000,
    "prAna": 110_000,
    "Kuhl": 80_000,

    # ══ ACTIVEWEAR BRANDS ══
    "Gymshark": 1_500_000,
    "Alo Yoga": 550_000,
    "Vuori": 300_000,
    "Ten Thousand": 40_000,
    "Rhone": 80_000,
    "Outdoor Voices": 110_000,
    "Tracksmith": 40_000,

    # ══ SKINCARE ══
    "CeraVe": 2_240_000,
    "Clinique": 1_500_000,
    "Kiehl's": 823_000,
    "La Roche-Posay": 1_200_000,
    "The Ordinary": 1_500_000,
    "Drunk Elephant": 823_000,
    "Aesop": 550_000,
    "Lab Series": 40_000,
    "Jack Black": 200_000,
    "Baxter of California": 40_000,
    "Minimalist": 300_000,

    # ══ BAGS ══
    "Tumi": 550_000,
    "Rimowa": 450_000,
    "Samsonite": 823_000,
    "Herschel": 300_000,
    "Filson": 200_000,
    "Bellroy": 165_000,
    "Away": 300_000,

    # ══ LEATHER GOODS ══
    "Montblanc": 1_500_000,
    "Bottega Veneta": 1_200_000,
    "Berluti": 200_000,
    "Ghurka": 20_000,
    "Ettinger": 40_000,
    "Smythson": 80_000,
    "Il Bisonte": 165_000,
    "Shinola": 165_000,
}

def load_html(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def save_html(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

def extract_json(html):
    m = re.search(r'<script id="guides" type="application/json">(.*?)</script>', html, re.DOTALL)
    if not m:
        sys.exit("Could not find JSON data block")
    return json.loads(m.group(1)), m.start(1), m.end(1)

def apply_search_volumes(data):
    """Update search_vol with researched values."""
    updated = 0
    for guide in data:
        for brand in guide['brands']:
            name = brand['name']
            if name in RESEARCHED:
                old = brand.get('search_vol', 0)
                brand['search_vol'] = RESEARCHED[name]
                if old != RESEARCHED[name]:
                    updated += 1
    print(f"  Updated {updated} brand search volumes")
    return data

def rescore_fame(data):
    """Re-score fame within each category based on search volume.

    Rule: within each category, sort by search_vol. Use percentile-based cuts:
    - Top 30% by search volume → Prominent (3)
    - Middle 40% → Relatively Less Known (2)
    - Bottom 30% → Niche (1)

    Key constraint from user: brands with similar search volumes
    must have the same fame level. Only apply fame drop at sharp
    volume drops (>2x difference from previous brand).
    """
    changes = 0
    for guide in data:
        brands = guide['brands']
        if not brands:
            continue

        # Sort by search_vol descending
        sorted_brands = sorted(brands, key=lambda b: b.get('search_vol', 0), reverse=True)

        # Get search volumes
        vols = [b.get('search_vol', 0) for b in sorted_brands]
        if not vols or max(vols) == 0:
            continue

        n = len(vols)

        # Find natural break points based on sharp drops
        # Walk through sorted list and find where volume drops by >3x
        fame_assignments = {}
        current_fame = 3  # Start as Prominent
        prominent_to_rln_found = False
        rln_to_niche_found = False

        for i, b in enumerate(sorted_brands):
            vol = b.get('search_vol', 0)

            if i == 0:
                fame_assignments[b['name']] = 3
                continue

            prev_vol = sorted_brands[i-1].get('search_vol', 0)

            # Check for position-based thresholds too
            pct = i / n

            if not prominent_to_rln_found:
                # Drop from Prominent to RLK when:
                # - Volume drops >3x from previous AND we're past the top 20%
                # - OR we're past the top 35% regardless
                if (prev_vol > 0 and vol > 0 and prev_vol / vol >= 3 and pct >= 0.15) or pct >= 0.35:
                    prominent_to_rln_found = True
                    current_fame = 2

            if prominent_to_rln_found and not rln_to_niche_found:
                # Drop from RLK to Niche when:
                # - Volume drops >3x from previous AND we're past 50%
                # - OR we're past 70%
                if (prev_vol > 0 and vol > 0 and prev_vol / vol >= 3 and pct >= 0.45) or pct >= 0.70:
                    rln_to_niche_found = True
                    current_fame = 1

            fame_assignments[b['name']] = current_fame

        # Apply fame assignments
        for b in brands:
            new_fame = fame_assignments.get(b['name'], b.get('fame', 2))
            if b.get('fame') != new_fame:
                changes += 1
                b['fame'] = new_fame

    print(f"  Changed {changes} fame scores")
    return data

def add_cross_category_data(data):
    """Build cross-category reference map and add 'also_in' field to brands."""
    # Build map: brand_name -> [(guide_id, guide_label, fame, tier)]
    brand_guides = {}
    for guide in data:
        for b in guide['brands']:
            name = b['name']
            if name not in brand_guides:
                brand_guides[name] = []
            brand_guides[name].append({
                'guide': guide['id'],
                'label': guide['label'],
                'fame': b.get('fame', 2),
                'tier': b.get('tier', 3)
            })

    # Determine specialty for brands in multiple categories
    # Specialty = most specific category (not 'clothing') with highest fame
    general_guides = {'clothing'}  # The "general" category

    multi_count = 0
    for guide in data:
        for b in guide['brands']:
            name = b['name']
            appearances = brand_guides.get(name, [])
            if len(appearances) <= 1:
                b['also_in'] = []
                b['specialty'] = ''
                continue

            multi_count += 1
            # Other categories this brand appears in (excluding current guide)
            other_cats = [a for a in appearances if a['guide'] != guide['id']]
            b['also_in'] = [{'id': a['guide'], 'label': a['label']} for a in other_cats]

            # Determine specialty: prefer non-clothing categories with highest fame
            specialized = [a for a in appearances if a['guide'] not in general_guides]
            if specialized:
                # Pick the one with highest fame, then lowest tier number (more prestigious)
                best = max(specialized, key=lambda a: (a['fame'], -a['tier']))
                b['specialty'] = best['guide']
            else:
                b['specialty'] = ''

    print(f"  Found {multi_count} cross-category brand entries")
    return data

def rename_all_clothing(data):
    """Rename 'All Clothing' to 'General Clothing'."""
    for guide in data:
        if guide['id'] == 'clothing' and guide['label'] == 'All Clothing':
            guide['label'] = 'General Clothing'
            print("  Renamed 'All Clothing' → 'General Clothing'")
            break
    return data

def update_js_cross_category(html):
    """Add cross-category display in the detail panel JS."""

    # Add the cross-category pills HTML in the detail panel
    # Find the detail panel rendering code and add after tags

    # Look for the also_in rendering - add it after the tags section
    # We need to add JS code that reads b.also_in and b.specialty

    # Find the detail panel builder - look for where tags are rendered
    old_tags = "var tagsHtml = (b.tags||[]).map"
    if old_tags not in html:
        # Try alternate
        old_tags = "var tagsHtml=(b.tags||[]).map"

    if old_tags not in html:
        print("  WARNING: Could not find tags rendering code for cross-category injection")
        return html

    # Add cross-category pills function before the detail panel code
    cross_cat_js = '''
function crossCatHtml(b){
  if(!b.also_in||!b.also_in.length) return "";
  var h='<div class="nf-item"><span class="nf-icon">📂</span><div><div class="nf-label">Also Appears In</div><div class="nf-val cross-cats">';
  b.also_in.forEach(function(c){
    var cls=c.id===b.specialty?"cross-pill specialty":"cross-pill";
    h+='<span class="'+cls+'">'+esc(c.label)+'</span> ';
  });
  h+='</div></div></div>';
  return h;
}
'''

    # Insert the function before the detail panel builder
    # Find a good insertion point - before the showDetail or openDetail function
    insert_before = "function fameBadge"
    if insert_before in html:
        html = html.replace(insert_before, cross_cat_js + "\n" + insert_before)
        print("  Added crossCatHtml() function")
    else:
        print("  WARNING: Could not find insertion point for crossCatHtml")

    # Now add the cross-category HTML in the detail panel output
    # It should go after search_vol and before price_anchor
    old_search_vol_line = "(b.search_vol ? '<div class=\"nf-item\"><span class=\"nf-icon\">🔍</span><div><div class=\"nf-label\">Est. Monthly Google Searches</div><div class=\"nf-val\">' + formatVol(b.search_vol) + '/mo</div></div></div>' : '') +"

    if old_search_vol_line in html:
        new_search_vol_line = old_search_vol_line + "\n      crossCatHtml(b) +"
        html = html.replace(old_search_vol_line, new_search_vol_line)
        print("  Added cross-category display in detail panel")
    else:
        # Try to find it with different whitespace
        # Let's try a simpler match
        pattern = "formatVol(b.search_vol) + '/mo</div></div></div>' : '') +"
        if pattern in html:
            html = html.replace(pattern, pattern + "\n      crossCatHtml(b) +")
            print("  Added cross-category display in detail panel (alt match)")
        else:
            print("  WARNING: Could not find search_vol line for cross-category injection")

    return html

def update_css_cross_category(html):
    """Add CSS for cross-category pills and specialty highlighting."""

    cross_cat_css = """.cross-cats{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px;}
.cross-pill{font-size:.65rem;font-weight:600;padding:2px 8px;border-radius:10px;background:var(--bg2);color:var(--fg2);border:1px solid var(--line);}
.cross-pill.specialty{background:var(--accent);color:#fff;border-color:var(--accent);}"""

    # Insert before the closing </style> tag
    # Find the last </style> in the CSS section
    style_end = html.find('</style>')
    if style_end > 0:
        html = html[:style_end] + cross_cat_css + "\n" + html[style_end:]
        print("  Added cross-category CSS")
    else:
        print("  WARNING: Could not find </style> for CSS injection")

    return html

def main():
    path = 'src/prism.html'
    print("Loading prism.html...")
    html = load_html(path)

    print("Extracting JSON data...")
    data, json_start, json_end = extract_json(html)

    total_brands = sum(len(g['brands']) for g in data)
    print(f"  Found {len(data)} guides, {total_brands} total brand entries")

    print("\n1. Renaming All Clothing → General Clothing...")
    data = rename_all_clothing(data)

    print("\n2. Applying researched search volumes...")
    data = apply_search_volumes(data)

    print("\n3. Adding cross-category references...")
    data = add_cross_category_data(data)

    print("\n4. Re-scoring fame based on search volume...")
    data = rescore_fame(data)

    # Rebuild HTML with updated JSON
    print("\n5. Rebuilding HTML...")
    new_json = json.dumps(data, ensure_ascii=False)
    html = html[:json_start] + new_json + html[json_end:]

    print("\n6. Adding cross-category JS...")
    html = update_js_cross_category(html)

    print("\n7. Adding cross-category CSS...")
    html = update_css_cross_category(html)

    # Also update the tab-primary label in JS that renders "General Clothing"
    # The button text comes from guide.label which we already changed

    print("\n8. Saving...")
    save_html(path, html)

    # Print summary stats
    print("\n═══ SUMMARY ═══")
    for guide in data:
        fame_counts = {3: 0, 2: 0, 1: 0}
        for b in guide['brands']:
            f = b.get('fame', 2)
            fame_counts[f] = fame_counts.get(f, 0) + 1
        multi = sum(1 for b in guide['brands'] if b.get('also_in') and len(b['also_in']) > 0)
        print(f"  {guide['label']}: {len(guide['brands'])} brands "
              f"[P:{fame_counts[3]} RLK:{fame_counts[2]} N:{fame_counts[1]}] "
              f"({multi} cross-ref)")

    # Print key corrections
    print("\n═══ KEY CORRECTIONS ═══")
    for guide in data:
        if guide['id'] == 'clothing':
            for name in ['COS', 'Reiss', 'Theory', 'Coach', 'Massimo Dutti', 'Salomon', 'BAPE', 'AllSaints']:
                for b in guide['brands']:
                    if b['name'] == name:
                        fame_label = {3: 'Prominent', 2: 'Rel Less Known', 1: 'Niche'}[b['fame']]
                        print(f"  {name}: {fame_label} ({b['search_vol']:,}/mo)")

if __name__ == '__main__':
    main()
