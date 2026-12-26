#!/usr/bin/env python3
"""
Three changes:
1. Add Burton to winter wear guide
2. Redesign dept store detail panel — remove flags, cleaner layout
3. Add distribution channel pills to brand detail panel
"""
import json, re

html = open("prism.html", "r").read()

# ── 1. Add Burton to winter wear ──
json_match = re.search(r'(<script id="guides" type="application/json">)(.*?)(</script>)', html, re.DOTALL)
guides = json.loads(json_match.group(2))

burton = {
    "name": "Burton",
    "tier": 3,
    "cat": "outerwear",
    "desc": "The brand that built snowboarding from a garage hobby into a global sport. Burton's outerwear blends technical Gore-Tex protection with rider-driven style \u2014 tested on the mountain, not in a lab.",
    "known": "Invented modern snowboarding gear",
    "pop": "Gore-Tex shells, insulated jackets, layering systems like other premium outdoor brands",
    "pod": "Founded by Jake Burton Carpenter, the godfather of snowboarding \u2014 no other brand has that origin story or grassroots credibility in the sport",
    "audience": "Snowboarders and winter sports enthusiasts 18\u201340 who want gear with authentic rider heritage",
    "star": False,
    "country": "\U0001f1fa\U0001f1f8 US",
    "dist": "Own stores \u00b7 Own website \u00b7 REI \u00b7 Backcountry \u00b7 Zumiez \u00b7 Multi-retailer",
    "tags": ["winter-specialist"],
    "fame": 4,
    "price_anchor": "AK Gore-Tex Cyclic Jacket \u00b7 $500",
    "who_wears": "Dedicated snowboarders and mountain town locals who live the culture year-round",
    "entry_point": "Covert insulated jacket"
}

for g in guides:
    if g["id"] == "winter":
        if not any(b["name"] == "Burton" for b in g["brands"]):
            g["brands"].append(burton)
            print(f"Added Burton to winter guide. Total winter brands: {len(g['brands'])}")
        break

new_json = json.dumps(guides, ensure_ascii=False)
html = html[:json_match.start(2)] + new_json + html[json_match.end(2):]

# ── 2. Remove flags from dept store tiles and detail panel ──
html = html.replace(
    "'<div class=\"dt-name\">' + deptFlag(s.flag) + ' ' + esc(s.name) + '</div>'",
    "'<div class=\"dt-name\">' + esc(s.name) + '</div>'"
)
html = html.replace(
    "var html = '<div class=\"brand-name\">' + deptFlag(s.flag) + ' ' + esc(s.name) + '</div>';",
    "var html = '<div class=\"brand-name\">' + esc(s.name) + '</div>';"
)
html = html.replace(
    ".dept-tile .dt-name .flag-emoji img.emoji{height:1em;width:1em;margin:0;vertical-align:-0.1em;}\n",
    ""
)
print("Removed flags from dept stores")

# ── 2b. Redesign dept store detail panel CSS ──
# Remove old dept detail CSS from inside desktop media query
old_css_block = """.dept-detail-section{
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

html = html.replace(old_css_block, "")
html = html.replace("  .dept-brands-grid{grid-template-columns:1fr 1fr;}\n", "")
html = html.replace("  .dept-detail-section{padding:1.2rem 1.5rem;}\n", "")

new_dept_css = """/* Dept store detail panel (all screens) */
.dept-detail-section{
  margin:1.6rem 0;padding:0;
}
.dept-detail-label{
  font-size:.7rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.08em;color:var(--accent);
  margin-bottom:.5rem;
  padding-bottom:.4rem;
  border-bottom:1.5px solid var(--line);
}
.dept-detail-value{
  font-size:.88rem;color:var(--fg);line-height:1.75;
  padding-top:.3rem;
}
.dept-meta-row{
  display:grid;grid-template-columns:1fr 1fr;gap:1.2rem;
  margin:1.6rem 0;
}
.dept-meta-cell .label{
  font-size:.68rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;color:var(--fg3);margin-bottom:.3rem;
}
.dept-meta-cell .value{
  font-size:.86rem;color:var(--fg);line-height:1.6;
}
.dept-brands-grid{
  display:grid;grid-template-columns:1fr;gap:1rem;
  margin-top:.6rem;
}
.dept-brand-cat{
  padding:0;border-bottom:1px solid var(--line);padding-bottom:.8rem;
}
.dept-brand-cat:last-child{border-bottom:none;padding-bottom:0;}
.dept-brand-cat-label{
  font-size:.68rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;color:var(--fg3);margin-bottom:.3rem;
}
.dept-brand-cat-val{
  font-size:.86rem;color:var(--fg);line-height:1.6;
}
@media(max-width:500px){.dept-meta-row{grid-template-columns:1fr;gap:.8rem;}}
@media(min-width:769px){
  .dept-brands-grid{grid-template-columns:1fr 1fr;}
  .dept-meta-row{gap:1.5rem;}
}

"""

html = html.replace(
    "@media(min-width:769px){\n.dept-tile{cursor:pointer;",
    new_dept_css + "@media(min-width:769px){\n.dept-tile{cursor:pointer;"
)
print("Redesigned dept detail CSS")

# ── 2c. Rewrite openDeptDetail function ──
fn_start = html.index("function openDeptDetail(s){")
fn_search = html[fn_start:]
fn_end_match = re.search(r'function openDeptDetail\(s\)\{.*?document\.body\.style\.overflow\s*=\s*"hidden";\s*\}', fn_search, re.DOTALL)
old_fn = fn_search[:fn_end_match.end()]

new_fn = '''function openDeptDetail(s){
  var html = '<div class="brand-name">' + esc(s.name) + '</div>';
  html += '<div class="brand-tier">' + esc(s.known) + '</div>';
  html += '<div class="desc">' + esc(s.desc) + '</div>';

  /* Quick facts */
  if(s.founded || s.target){
    html += '<div class="dept-meta-row">';
    if(s.founded) html += '<div class="dept-meta-cell"><div class="label">Founded</div><div class="value">' + esc(s.founded) + (s.parent ? ' \\u00b7 ' + esc(s.parent) : '') + '</div></div>';
    if(s.target) html += '<div class="dept-meta-cell"><div class="label">Target Customer</div><div class="value">' + esc(s.target) + '</div></div>';
    html += '</div>';
  }
  var loc = s.locations || s.city || "";
  if(loc){
    html += '<div class="dept-meta-row"><div class="dept-meta-cell"><div class="label">Locations</div><div class="value">' + esc(loc) + '</div></div></div>';
  }

  if(s.positioning){
    html += '<div class="dept-detail-section"><div class="dept-detail-label">Brand Positioning</div><div class="dept-detail-value">' + esc(s.positioning) + '</div></div>';
  }
  if(s.story){
    html += '<div class="dept-detail-section"><div class="dept-detail-label">The Story</div><div class="dept-detail-value">' + esc(s.story) + '</div></div>';
  }

  var cats = [];
  if(s.menswear) cats.push({label: "Men\\u2019s Clothing", val: s.menswear});
  if(s.watches) cats.push({label: "Watches", val: s.watches});
  if(s.fragrances) cats.push({label: "Fragrances", val: s.fragrances});
  if(s.shoes) cats.push({label: "Shoes", val: s.shoes});
  if(s.brands) cats.push({label: "Key Brands", val: s.brands});

  if(cats.length > 0){
    html += '<div class="dept-detail-section"><div class="dept-detail-label">What They Carry</div></div>';
    html += '<div class="dept-brands-grid">';
    cats.forEach(function(c){
      html += '<div class="dept-brand-cat"><div class="dept-brand-cat-label">' + c.label + '</div><div class="dept-brand-cat-val">' + esc(c.val) + '</div></div>';
    });
    html += '</div>';
  }

  $("panel-content").innerHTML = html;
  $("overlay").classList.add("open");
  document.body.style.overflow = "hidden";
}'''

html = html[:fn_start] + new_fn + html[fn_start + len(old_fn):]
print("Rewrote openDeptDetail()")

# ── 3. Add distribution channel pills to brand detail panel ──
dist_pills_css = """/* Distribution channel pills */
.dist-pills{display:flex;flex-wrap:wrap;gap:.4rem;margin-top:1.2rem;padding-top:1rem;border-top:1px solid var(--line);}
.dist-pill{
  font-family:'Outfit',sans-serif;font-size:.72rem;font-weight:600;
  padding:.25rem .7rem;border-radius:99px;
  background:var(--bg2);color:var(--fg2);
  letter-spacing:.01em;white-space:nowrap;
}
.dist-pill.dp-dept{background:rgba(196,93,62,.08);color:var(--accent);}
.dist-pills-label{
  font-size:.68rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;color:var(--fg3);
  width:100%;margin-bottom:.1rem;
}
"""
html = html.replace("</style>\n\n<header>", dist_pills_css + "</style>\n\n<header>")

# Add distPills function before showDetail
dist_pills_fn = '''
/* Distribution channel pills */
function distPills(distStr){
  if(!distStr) return "";
  var parts = distStr.split(/\\s*\\u00b7\\s*/);
  if(parts.length === 0) return "";
  var deptNames = ["nordstrom","saks","neiman marcus","bloomingdale","macy",
    "bergdorf","barneys","selfridges","harrods","holt renfrew",
    "nordstrom rack","tj maxx","marshalls","ross","burlington",
    "century 21","dsw","off 5th","last call","rack"];
  var h = '<div class="dist-pills"><div class="dist-pills-label">Where to Find</div>';
  parts.forEach(function(p){
    p = p.trim();
    if(!p) return;
    var low = p.toLowerCase();
    var isDept = deptNames.some(function(d){ return low.indexOf(d) >= 0; });
    h += '<span class="dist-pill' + (isDept ? ' dp-dept' : '') + '">' + esc(p) + '</span>';
  });
  h += '</div>';
  return h;
}

'''

html = html.replace("function showDetail(b){", dist_pills_fn + "function showDetail(b){")

# Modify showDetail to add distPills at the end
old_end = """    '<div class="meta-item"><div class="label">Points of Parity</div><div class="value">' + esc(b.pop) + '</div></div>' +
      '<div class="meta-item"><div class="label">Points of Difference</div><div class="value">' + esc(b.pod) + '</div></div>' +
    '</div>';
  $("overlay").classList.add("open");
}"""

new_end = """    '<div class="meta-item"><div class="label">Points of Parity</div><div class="value">' + esc(b.pop) + '</div></div>' +
      '<div class="meta-item"><div class="label">Points of Difference</div><div class="value">' + esc(b.pod) + '</div></div>' +
    '</div>' +
    distPills(b.dist);
  $("overlay").classList.add("open");
}"""

html = html.replace(old_end, new_end)
print("Added distribution pills to brand detail panel")

# Also remove Distribution from the meta-grid (it's now shown as pills)
html = html.replace(
    """      '<div class="meta-item"><div class="label">Distribution</div><div class="value">' + esc(b.dist) + '</div></div>' +\n""",
    ""
)
print("Removed old Distribution meta-item (replaced by pills)")

# ── Validate ──
json_match2 = re.search(r'<script id="guides" type="application/json">(.*?)</script>', html, re.DOTALL)
try:
    g2 = json.loads(json_match2.group(1))
    total = sum(len(g["brands"]) for g in g2)
    print(f"JSON OK: {len(g2)} guides, {total} total brands")
except Exception as e:
    print(f"JSON ERROR: {e}")

if "function distPills(" in html:
    print("distPills: present")
if "function openDeptDetail(" in html:
    print("openDeptDetail: present")
if "deptFlag(s.flag)" not in html:
    print("Dept flags: removed from rendering")
if "distPills(b.dist)" in html:
    print("distPills called in showDetail: yes")

# Save
open("prism.html", "w").write(html)
print(f"Saved. File size: {len(html)//1024} KB")
