#!/usr/bin/env python3
"""
update_v6.py — Apply changes:
1. Fame system → 3 levels: Headliner (3), Contender (2), They Make This Too (1)
2. Dept store pyramid colors/shape → match main pyramid (use --t1 through --t5 vars)
3. Dept store button animation when opening
4. Rewrite dept store description with researched facts
5. Rename "Clothing" → "All Clothing" on the first button, make it bigger
6. Re-score all fame values from 5-level to 3-level
"""

import re

with open("prism.html", "r", encoding="utf-8") as f:
    html = f.read()

# ═══════════════════════════════════════════════════════
# 1. Fame CSS — replace 5-level with 3-level
# ═══════════════════════════════════════════════════════
old_fame_css = """.fame{font-size:.55rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:1px 5px;border-radius:4px;margin-left:auto;white-space:nowrap;flex-shrink:0;}
.fame-5{background:#C45D3E;color:#fff;font-size:.6rem;padding:2px 7px;}
.fame-4{background:#1A1816;color:#fff;}
.fame-3{background:transparent;color:var(--fg2);border:1.5px solid var(--fg3);}
.fame-2{background:transparent;color:var(--fg3);font-size:.5rem;font-weight:400;letter-spacing:.03em;}
.fame-1{background:transparent;color:var(--fg3);border:1px dashed var(--fg3);font-size:.5rem;font-weight:400;}"""

new_fame_css = """.fame{font-size:.55rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:1px 5px;border-radius:4px;margin-left:auto;white-space:nowrap;flex-shrink:0;}
.fame-3{background:var(--accent);color:#fff;font-size:.6rem;padding:2px 7px;}
.fame-2{background:transparent;color:var(--fg2);border:1.5px solid var(--fg3);}
.fame-1{background:transparent;color:var(--fg3);font-size:.5rem;font-weight:400;letter-spacing:.03em;font-style:italic;text-transform:none;}"""

html = html.replace(old_fame_css, new_fame_css)

# ═══════════════════════════════════════════════════════
# 2. Fame badge function — 3 levels
# ═══════════════════════════════════════════════════════
old_fame_fn = '''function fameBadge(f){
  var labels = {5:"Headliner",4:"Spotlight",3:"In the Mix",2:"Sleeper",1:"Cameo"};
  return '<span class="fame fame-' + f + '">' + (labels[f]||"") + '</span>';
}'''

new_fame_fn = '''function fameBadge(f){
  var labels = {3:"Headliner",2:"Contender",1:"They make this too"};
  return '<span class="fame fame-' + f + '">' + (labels[f]||"") + '</span>';
}'''

html = html.replace(old_fame_fn, new_fame_fn)

# ═══════════════════════════════════════════════════════
# 3. Re-score fame from 5-level to 3-level in ALL brand data
#    5 → 3 (Headliner)
#    4 → 3 (Headliner)
#    3 → 2 (Contender)
#    2 → 1 (They make this too)
#    1 → 1 (They make this too)
# ═══════════════════════════════════════════════════════
# Fame values appear as "fame": N in the JSON data
def remap_fame(match):
    old_val = int(match.group(1))
    if old_val >= 4:
        new_val = 3
    elif old_val == 3:
        new_val = 2
    else:
        new_val = 1
    return f'"fame": {new_val}'

html = re.sub(r'"fame":\s*(\d)', remap_fame, html)

# Also update the default fame in tileHTML and detail panel (b.fame||2 → b.fame||2 stays fine since 2 = Contender)

# ═══════════════════════════════════════════════════════
# 4. Dept store pyramid — use same color variables as main pyramid
# ═══════════════════════════════════════════════════════
# Change dept pyramid bar colors to match main pyramid (--t1 through --t5)
old_dept_colors = """.dept-pyr-bar.dp5{background:#8B6AAF;width:38%;--inset:12%;}
.dept-pyr-bar.dp4{background:#C49A5C;width:52%;--inset:8%;}
.dept-pyr-bar.dp3{background:#7B9EA8;width:67%;--inset:5%;}
.dept-pyr-bar.dp2{background:#A69B8C;width:82%;--inset:3%;}
.dept-pyr-bar.dp1{background:var(--fg3);width:98%;--inset:1%;}"""

new_dept_colors = """.dept-pyr-bar.dp5{background:var(--t5);width:30%;--inset:12%;}
.dept-pyr-bar.dp4{background:var(--t4);width:44%;--inset:8%;}
.dept-pyr-bar.dp3{background:var(--t3);width:60%;--inset:5%;}
.dept-pyr-bar.dp2{background:var(--t2);width:80%;--inset:3%;}
.dept-pyr-bar.dp1{background:var(--t1);width:100%;--inset:1%;}"""

html = html.replace(old_dept_colors, new_dept_colors)

# Also update mobile dept widths
old_mobile_dept = """  .dept-pyr-bar.dp5{width:52%;}
  .dept-pyr-bar.dp4{width:64%;}
  .dept-pyr-bar.dp3{width:77%;}
  .dept-pyr-bar.dp2{width:90%;}"""

new_mobile_dept = """  .dept-pyr-bar.dp5{width:40%;}
  .dept-pyr-bar.dp4{width:55%;}
  .dept-pyr-bar.dp3{width:70%;}
  .dept-pyr-bar.dp2{width:85%;}"""

html = html.replace(old_mobile_dept, new_mobile_dept)

# ═══════════════════════════════════════════════════════
# 5. Dept store description — rewrite with researched facts
# ═══════════════════════════════════════════════════════
old_desc = """    <p class="dept-intro">Department stores are one of the most important distribution channels for menswear. They carry 70&ndash;80% of major brands at each tier under one roof, making them the best place to compare and discover. This hierarchy shows how they stack up.</p>"""

new_desc = """    <p class="dept-intro">Department stores account for roughly 7% of U.S. apparel sales &mdash; down from 14% in the 1990s &mdash; but they remain the single best place to compare brands across price tiers under one roof. Menswear floors are dominated by a handful of names: Ralph Lauren, Hugo Boss, and Tommy Hilfiger drive much of the category, and casualwear now makes up nearly three-quarters of department store menswear sales. This hierarchy maps where each retailer sits and what they carry.</p>"""

html = html.replace(old_desc, new_desc)

# ═══════════════════════════════════════════════════════
# 6. Rename Clothing → All Clothing in JSON data label
# ═══════════════════════════════════════════════════════
html = html.replace('"label": "Clothing"', '"label": "All Clothing"')

# ═══════════════════════════════════════════════════════
# 7. Make the clothing button bigger/chunkier
# ═══════════════════════════════════════════════════════
old_tab_primary = """.tab.tab-primary{
  font-size:1.15rem;font-weight:700;letter-spacing:.02em;
  padding:.6rem 0;width:100%;
  display:block;text-align:center;
}"""

new_tab_primary = """.tab.tab-primary{
  font-size:1.3rem;font-weight:800;letter-spacing:.02em;
  padding:1rem 0;width:100%;
  display:block;text-align:center;
  background:var(--fg);color:var(--bg);
  border-radius:var(--radius);
  box-shadow:var(--shadow);
}"""

html = html.replace(old_tab_primary, new_tab_primary)

# ═══════════════════════════════════════════════════════
# 8. Add animation to dept page opening
# ═══════════════════════════════════════════════════════
old_open_dept = """function openDeptPage(){
  /* Hide main content */
  document.querySelector("header").style.display = "none";
  $("tabs").style.display = "none";
  document.querySelector(".pyramid-section").style.display = "none";
  if($("burst").classList.contains("open")){
    $("burst").classList.remove("open");
    $("pyramid").classList.remove("hidden");
  }
  $("burst").style.display = "none";
  document.querySelector(".search-wrap").style.display = "none";
  document.querySelector(".footer-note").style.display = "none";
  /* Show dept page */
  $("dept-page").classList.add("open");
  deptView = "";
  renderDeptPyr();
  renderDeptSections();
  $("dept-burst").classList.remove("open");
  window.scrollTo({top:0, behavior:"smooth"});
}"""

new_open_dept = """function openDeptPage(){
  /* Fade out main content */
  var mainEls = [document.querySelector("header"), $("tabs"), document.querySelector(".pyramid-section"), document.querySelector(".search-wrap"), document.querySelector(".footer-note")];
  if($("burst").classList.contains("open")){
    $("burst").classList.remove("open");
    $("pyramid").classList.remove("hidden");
  }
  mainEls.forEach(function(el){ if(el) { el.style.transition = "opacity .35s ease, transform .35s ease"; el.style.opacity = "0"; el.style.transform = "translateY(-12px)"; } });
  setTimeout(function(){
    mainEls.forEach(function(el){ if(el) el.style.display = "none"; });
    $("burst").style.display = "none";
    /* Show dept page with entrance animation */
    $("dept-page").classList.add("open");
    deptView = "";
    renderDeptPyr();
    renderDeptSections();
    $("dept-burst").classList.remove("open");
    /* Animate dept page entrance */
    var dp = $("dept-page");
    dp.style.opacity = "0";
    dp.style.transform = "translateY(20px)";
    dp.style.transition = "none";
    requestAnimationFrame(function(){
      requestAnimationFrame(function(){
        dp.style.transition = "opacity .45s ease, transform .45s ease";
        dp.style.opacity = "1";
        dp.style.transform = "none";
      });
    });
    /* Animate pyramid bars staggered */
    var bars = Array.from($("dept-pyr").querySelectorAll(".dept-pyr-bar"));
    bars.forEach(function(bar, i){
      bar.style.transition = "none";
      bar.style.opacity = "0";
      bar.style.transform = "translateY(20px) scaleX(.7)";
      requestAnimationFrame(function(){
        requestAnimationFrame(function(){
          var delay = 150 + i * 80;
          bar.style.transition = "opacity .5s ease " + delay + "ms, transform .5s cubic-bezier(.16,1,.3,1) " + delay + "ms";
          bar.style.opacity = "1";
          bar.style.transform = "none";
        });
      });
    });
    window.scrollTo({top:0, behavior:"smooth"});
  }, 350);
}"""

html = html.replace(old_open_dept, new_open_dept)

# Also update closeDeptPage to reverse the animation
old_close_dept = """function closeDeptPage(){
  $("dept-page").classList.remove("open");
  document.querySelector("header").style.display = "";
  $("tabs").style.display = "";
  document.querySelector(".pyramid-section").style.display = "";
  $("burst").style.display = "";
  document.querySelector(".search-wrap").style.display = "";
  document.querySelector(".footer-note").style.display = "";
  window.scrollTo({top:0, behavior:"smooth"});
}"""

new_close_dept = """function closeDeptPage(){
  var dp = $("dept-page");
  dp.style.transition = "opacity .3s ease, transform .3s ease";
  dp.style.opacity = "0";
  dp.style.transform = "translateY(-12px)";
  setTimeout(function(){
    dp.classList.remove("open");
    dp.style.opacity = "";
    dp.style.transform = "";
    dp.style.transition = "";
    var mainEls = [document.querySelector("header"), $("tabs"), document.querySelector(".pyramid-section"), $("burst"), document.querySelector(".search-wrap"), document.querySelector(".footer-note")];
    mainEls.forEach(function(el){
      if(el){
        el.style.display = "";
        el.style.opacity = "0";
        el.style.transform = "translateY(12px)";
        el.style.transition = "none";
        requestAnimationFrame(function(){
          requestAnimationFrame(function(){
            el.style.transition = "opacity .4s ease, transform .4s ease";
            el.style.opacity = "1";
            el.style.transform = "none";
          });
        });
      }
    });
    window.scrollTo({top:0, behavior:"smooth"});
  }, 300);
}"""

html = html.replace(old_close_dept, new_close_dept)

# ═══════════════════════════════════════════════════════
# 9. Update dept tile tag colors to match new pyramid colors (use CSS vars)
# ═══════════════════════════════════════════════════════
# The dept tile tags use hardcoded colors — update to match
old_dtg = """.dept-tile .dt-tag.dtg5{background:rgba(139,106,175,.12);color:#8B6AAF;}
.dept-tile .dt-tag.dtg4{background:rgba(196,154,92,.12);color:#C49A5C;}
.dept-tile .dt-tag.dtg3{background:rgba(123,158,168,.12);color:#7B9EA8;}
.dept-tile .dt-tag.dtg2{background:rgba(166,155,140,.12);color:#A69B8C;}
.dept-tile .dt-tag.dtg1{background:rgba(156,149,138,.12);color:var(--fg3);}"""

new_dtg = """.dept-tile .dt-tag.dtg5{background:rgba(196,93,62,.12);color:var(--t5);}
.dept-tile .dt-tag.dtg4{background:rgba(139,106,175,.12);color:var(--t4);}
.dept-tile .dt-tag.dtg3{background:rgba(196,154,92,.12);color:var(--t3);}
.dept-tile .dt-tag.dtg2{background:rgba(123,158,168,.12);color:var(--t2);}
.dept-tile .dt-tag.dtg1{background:rgba(166,155,140,.12);color:var(--t1);}"""

html = html.replace(old_dtg, new_dtg)

# ═══════════════════════════════════════════════════════
# Write output
# ═══════════════════════════════════════════════════════
with open("prism.html", "w", encoding="utf-8") as f:
    f.write(html)

# Verification
# Count fame values
fame_counts = {}
for m in re.finditer(r'"fame":\s*(\d)', html):
    v = int(m.group(1))
    fame_counts[v] = fame_counts.get(v, 0) + 1

print("Fame value distribution after re-scoring:")
for k in sorted(fame_counts.keys()):
    labels = {3: "Headliner", 2: "Contender", 1: "They make this too"}
    print(f"  fame={k} ({labels.get(k,'?')}): {fame_counts[k]} brands")
print(f"  Total: {sum(fame_counts.values())} brands")

# Check key replacements
checks = [
    ("3-level fame CSS", ".fame-3{background:var(--accent)" in html),
    ("3-level fame function", '"Contender"' in html),
    ("Dept colors match main", "var(--t5)" in html and ".dept-pyr-bar.dp5{background:var(--t5)" in html),
    ("Dept description rewritten", "7% of U.S. apparel" in html),
    ("All Clothing label", '"All Clothing"' in html),
    ("Chunky button", "font-size:1.3rem;font-weight:800" in html),
    ("Dept open animation", "translateY(20px) scaleX(.7)" in html),
    ("Dept close animation", "dp.style.opacity" in html),
]
print("\nVerification:")
for name, ok in checks:
    print(f"  {'✓' if ok else '✗'} {name}")
