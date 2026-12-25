#!/usr/bin/env python3
"""Fix dept store issues:
1. Flags: replace unicode surrogates with actual emoji chars in DEPT_DATA
2. Detail panel: fix cramped layout with proper spacing
3. Pyramid tier bars: make them pop like brand tiles
"""
import re

with open("prism.html") as f:
    html = f.read()

# ============================================================
# 1. FIX FLAGS: Replace JS unicode surrogates with actual emoji
#    The \ud83c\uddfa\ud83c\uddf8 sequences in JS source might not 
#    parse correctly in all contexts. Use actual emoji chars instead.
# ============================================================

# Map of all flag surrogates used in DEPT_DATA to actual emoji
flag_map = {
    '\\ud83c\\uddfa\\ud83c\\uddf8': '🇺🇸',  # US
    '\\ud83c\\uddec\\ud83c\\udde7': '🇬🇧',  # GB
    '\\ud83c\\uddeb\\ud83c\\uddf7': '🇫🇷',  # FR
    '\\ud83c\\udde9\\ud83c\\uddea': '🇩🇪',  # DE
    '\\ud83c\\uddee\\ud83c\\uddf9': '🇮🇹',  # IT
    '\\ud83c\\uddef\\ud83c\\uddf5': '🇯🇵',  # JP
    '\\ud83c\\udde8\\ud83c\\udde6': '🇨🇦',  # CA
    '\\ud83c\\udded\\ud83c\\uddf0': '🇭🇰',  # HK
    '\\ud83c\\uddf2\\ud83c\\uddfd': '🇲🇽',  # MX
}

# Find the DEPT_DATA block
dept_start = html.index("var DEPT_DATA = {")
dept_end = html.index("};\n", dept_start + 100)
# Find the actual end (after sections closing)
# Need to find the right closing }; for DEPT_DATA
# Count braces to find correct end
depth = 0
in_dept = False
dept_end_pos = dept_start
for i in range(dept_start, len(html)):
    if html[i] == '{':
        depth += 1
        in_dept = True
    elif html[i] == '}':
        depth -= 1
        if in_dept and depth == 0:
            dept_end_pos = i + 1
            # Skip the semicolon
            if i + 1 < len(html) and html[i+1] == ';':
                dept_end_pos = i + 2
            break

dept_block = html[dept_start:dept_end_pos]

# Replace flag surrogates with actual emoji in DEPT_DATA only
for surrogate, emoji in flag_map.items():
    dept_block = dept_block.replace('"' + surrogate + '"', '"' + emoji + '"')

html = html[:dept_start] + dept_block + html[dept_end_pos:]

print(f"Replaced flag surrogates in DEPT_DATA")

# ============================================================
# 2. FIX DETAIL PANEL: Better spacing and formatting
# ============================================================

# Fix the dept detail panel CSS - more spacing, less cramped
old_detail_css = """.dept-detail-section{
  margin:1rem 0;padding:1rem;border-radius:12px;
  background:var(--bg);
}
.dept-detail-label{
  font-size:.75rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;color:var(--accent);margin-bottom:.4rem;
}
.dept-detail-value{
  font-size:.88rem;color:var(--fg);line-height:1.6;
}
.dept-brands-grid{
  display:grid;grid-template-columns:1fr;gap:.6rem;
  margin-top:1.2rem;
}
.dept-brand-cat{
  padding:.7rem .9rem;border-radius:10px;background:var(--bg);
}
.dept-brand-cat-label{
  font-size:.7rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.05em;color:var(--fg3);margin-bottom:.3rem;
}
.dept-brand-cat-val{
  font-size:.82rem;color:var(--fg);line-height:1.5;
}"""

new_detail_css = """.dept-detail-section{
  margin:1.2rem 0;padding:1.2rem 1rem;border-radius:14px;
  background:var(--bg);
}
.dept-detail-label{
  font-size:.72rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;color:var(--accent);margin-bottom:.6rem;
}
.dept-detail-value{
  font-size:.88rem;color:var(--fg);line-height:1.7;
}
.dept-brands-grid{
  display:grid;grid-template-columns:1fr;gap:.7rem;
  margin-top:1.4rem;
}
.dept-brand-cat{
  padding:.8rem 1rem;border-radius:12px;background:var(--bg);
}
.dept-brand-cat-label{
  font-size:.7rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.05em;color:var(--fg3);margin-bottom:.4rem;
}
.dept-brand-cat-val{
  font-size:.84rem;color:var(--fg);line-height:1.6;
}"""

html = html.replace(old_detail_css, new_detail_css)

# Also fix the brand detail panel spacing (meta-grid items)
old_meta_item = ".panel .meta-item{padding:.7rem .9rem;border-radius:10px;background:var(--bg);}"
new_meta_item = ".panel .meta-item{padding:.8rem 1rem;border-radius:12px;background:var(--bg);}"
html = html.replace(old_meta_item, new_meta_item)

old_meta_label = ".panel .meta-item .label{font-size:.68rem;font-weight:600;text-transform:uppercase;letter-spacing:.06em;color:var(--fg3);}"
new_meta_label = ".panel .meta-item .label{font-size:.7rem;font-weight:600;text-transform:uppercase;letter-spacing:.06em;color:var(--fg3);margin-bottom:.3rem;}"
html = html.replace(old_meta_label, new_meta_label)

old_meta_value = ".panel .meta-item .value{font-size:.82rem;color:var(--fg);line-height:1.45;}"
new_meta_value = ".panel .meta-item .value{font-size:.84rem;color:var(--fg);line-height:1.55;}"
html = html.replace(old_meta_value, new_meta_value)

# Fix meta-grid gap
old_meta_grid = ".panel .meta-grid{display:grid;grid-template-columns:1fr 1fr;gap:.8rem;}"
new_meta_grid = ".panel .meta-grid{display:grid;grid-template-columns:1fr 1fr;gap:.9rem;}"
html = html.replace(old_meta_grid, new_meta_grid)

# Fix desc spacing in panel
old_desc = ".panel .desc{"
# Need to find the full line
desc_idx = html.index(".panel .desc{")
desc_end = html.index("}", desc_idx) + 1
old_desc_full = html[desc_idx:desc_end]
new_desc_full = ".panel .desc{font-size:.92rem;color:var(--fg2);line-height:1.65;margin:1rem 0 1.2rem;}"
html = html.replace(old_desc_full, new_desc_full)

# Fix brand-tier line spacing
old_tier = ".panel .brand-tier{"
tier_idx = html.index(old_tier)
tier_end = html.index("}", tier_idx) + 1
old_tier_full = html[tier_idx:tier_end]
new_tier_full = ".panel .brand-tier{font-size:.78rem;color:var(--fg3);margin:.4rem 0 .2rem;letter-spacing:.02em;}"
html = html.replace(old_tier_full, new_tier_full)

# Add spacing to the detail panel's brand-name  
old_brand_name = ".panel .brand-name{font-family:'Bricolage Grotesque',serif;font-size:1.6rem;font-weight:700;display:flex;align-items:center;gap:.5rem;}"
new_brand_name = ".panel .brand-name{font-family:'Bricolage Grotesque',serif;font-size:1.6rem;font-weight:700;display:flex;align-items:center;gap:.5rem;margin-bottom:.2rem;}"
html = html.replace(old_brand_name, new_brand_name)

# Fix new-fields (price_anchor, who_wears, entry_point) CSS if exists
nf_css = """/* New fields styling */
.new-fields{display:flex;flex-direction:column;gap:.6rem;margin:1rem 0;}
.nf-item{display:flex;align-items:flex-start;gap:.6rem;padding:.6rem .8rem;border-radius:10px;background:var(--bg);}
.nf-icon{font-size:1.1rem;line-height:1.3;}
.nf-label{font-size:.68rem;font-weight:600;text-transform:uppercase;letter-spacing:.06em;color:var(--fg3);}
.nf-val{font-size:.82rem;color:var(--fg);line-height:1.45;}"""

nf_css_new = """/* New fields styling */
.new-fields{display:flex;flex-direction:column;gap:.7rem;margin:1.2rem 0;}
.nf-item{display:flex;align-items:flex-start;gap:.7rem;padding:.8rem 1rem;border-radius:12px;background:var(--bg);}
.nf-icon{font-size:1.1rem;line-height:1.3;}
.nf-label{font-size:.7rem;font-weight:600;text-transform:uppercase;letter-spacing:.06em;color:var(--fg3);margin-bottom:.2rem;}
.nf-val{font-size:.84rem;color:var(--fg);line-height:1.55;}"""

if nf_css in html:
    html = html.replace(nf_css, nf_css_new)
    print("Fixed new-fields CSS spacing")

# ============================================================
# 3. FIX PYRAMID TIERS: Make them pop up with animation like brand tiles
# ============================================================

# Add animation CSS for dept tiles
old_dept_tile_css = ".dept-tile{cursor:pointer;}"
new_dept_tile_css = """.dept-tile{cursor:pointer;opacity:0;transform:translateY(16px);animation:deptTileIn .4s ease forwards;}
@keyframes deptTileIn{to{opacity:1;transform:translateY(0);}}"""
html = html.replace(old_dept_tile_css, new_dept_tile_css)

# Add staggered animation delay via JS in showDeptTier and showDeptSection
# After setting innerHTML, add animation delays
old_scroll_tier = """  $("dept-burst").classList.add("open");
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}

function showDeptSection"""

new_scroll_tier = """  $("dept-burst").classList.add("open");
  /* Stagger tile animations */
  var allTiles = $("dept-tiles").querySelectorAll(".dept-tile");
  allTiles.forEach(function(tile, i){ tile.style.animationDelay = (i * 0.06) + "s"; });
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}

function showDeptSection"""

html = html.replace(old_scroll_tier, new_scroll_tier)

old_scroll_sec = """  $("dept-burst").classList.add("open");
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}

function deptBurstBack"""

new_scroll_sec = """  $("dept-burst").classList.add("open");
  /* Stagger tile animations */
  var allTiles = $("dept-tiles").querySelectorAll(".dept-tile");
  allTiles.forEach(function(tile, i){ tile.style.animationDelay = (i * 0.06) + "s"; });
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}

function deptBurstBack"""

html = html.replace(old_scroll_sec, new_scroll_sec)

# Also add smooth transition for the detail panel overlay
# Already has transitions but let's make sure body overflow is restored on close
old_close_detail = """function closeDetail(){
  $("overlay").classList.remove("open");
}"""

new_close_detail = """function closeDetail(){
  $("overlay").classList.remove("open");
  document.body.style.overflow = "";
}"""

html = html.replace(old_close_detail, new_close_detail)

# ============================================================
# 4. IMPROVE DEPT TILE LAYOUT: more visual separation, better mobile
# ============================================================

# Update dept tile CSS for better spacing
old_dept_tile_style = """.dept-tile .dt-desc{
  font-family:'Outfit',sans-serif;font-size:.82rem;color:var(--fg2);line-height:1.5;
}"""

new_dept_tile_style = """.dept-tile .dt-desc{
  font-family:'Outfit',sans-serif;font-size:.84rem;color:var(--fg2);line-height:1.55;margin-top:.3rem;
}"""

html = html.replace(old_dept_tile_style, new_dept_tile_style)

# Better dt-known styling
old_dt_known = """.dept-tile .dt-known{
  font-family:'Outfit',sans-serif;font-size:.78rem;color:var(--fg3);
  margin-top:.15rem;font-style:italic;
}"""

new_dt_known = """.dept-tile .dt-known{
  font-family:'Outfit',sans-serif;font-size:.78rem;color:var(--accent);
  font-weight:600;margin-top:.15rem;
}"""

html = html.replace(old_dt_known, new_dt_known)

# Fix dt-name size
old_dt_name = """.dept-tile .dt-name{
  font-family:'Bricolage Grotesque',sans-serif;font-size:.95rem;
  font-weight:700;color:var(--fg);display:flex;align-items:center;gap:.35rem;
}"""

new_dt_name = """.dept-tile .dt-name{
  font-family:'Bricolage Grotesque',sans-serif;font-size:1.05rem;
  font-weight:700;color:var(--fg);display:flex;align-items:center;gap:.4rem;
}"""

html = html.replace(old_dt_name, new_dt_name)

# Tile padding
old_tile_pad = ".dept-tile{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:1rem;cursor:default;transition:all .25s ease;}"
new_tile_pad = ".dept-tile{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:1.1rem 1.2rem;transition:all .25s ease;}"
html = html.replace(old_tile_pad, new_tile_pad)

# Fix dept-tiles grid gap
old_tiles_grid = ".dept-tiles{display:grid;grid-template-columns:1fr;gap:10px;}"
new_tiles_grid = ".dept-tiles{display:grid;grid-template-columns:1fr;gap:12px;}"
html = html.replace(old_tiles_grid, new_tiles_grid)

# ============================================================
# 5. VERIFY AND WRITE
# ============================================================

with open("prism.html", "w") as f:
    f.write(html)

# Verify
import json
m = re.search(r'<script id="guides" type="application/json">(.*?)</script>', html, re.DOTALL)
if m:
    try:
        data = json.loads(m.group(1))
        print(f"JSON OK: {len(data)} guides parsed")
    except json.JSONDecodeError as e:
        print(f"JSON ERROR: {e}")

# Check for actual emoji flags in DEPT_DATA
flag_count = 0
for emoji in ['🇺🇸', '🇬🇧', '🇫🇷', '🇩🇪', '🇮🇹', '🇯🇵', '🇨🇦', '🇭🇰', '🇲🇽']:
    dept_region = html[html.index("var DEPT_DATA"):html.index("var DEPT_DATA") + 50000]
    c = dept_region.count(emoji)
    if c > 0:
        flag_count += c
print(f"Actual emoji flags in DEPT_DATA: {flag_count}")

# Check no surrogates remain
surr = html[html.index("var DEPT_DATA"):html.index("var DEPT_DATA") + 50000].count("\\ud83c")
print(f"Remaining surrogates in DEPT_DATA: {surr}")

print(f"\nDone! File size: {len(html)//1024} KB")
