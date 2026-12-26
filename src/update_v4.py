#!/usr/bin/env python3
"""
1. Dept store pyramid: same hide/show transition as main pyramid
2. Make both pyramids more pointy/triangular (trapezoid bars)
3. Add Outdoor & Adventure category
"""
import json, re

html = open("prism.html").read()

# ═══════════════════════════════════════════════════
# 1. DEPT STORE ANIMATION — match main brand pyramid
# ═══════════════════════════════════════════════════

# Move tile animation CSS out of desktop-only media query
# Currently deptTileIn is inside @media(min-width:769px)
# Move it to work on all screens

# The tile animation and dt-tap are in desktop block:
old_desktop_tile = """.dept-tile{cursor:pointer;opacity:0;transform:translateY(16px);animation:deptTileIn .4s ease forwards;}
@keyframes deptTileIn{to{opacity:1;transform:translateY(0);}}
.dt-tap{
  font-size:.72rem;color:var(--accent);font-weight:600;
  margin-top:.5rem;letter-spacing:.02em;
  opacity:.7;transition:opacity .2s;
}
.dept-tile:hover .dt-tap,.dept-tile:active .dt-tap{opacity:1;}"""

html = html.replace(old_desktop_tile, """.dept-tile:hover .dt-tap,.dept-tile:active .dt-tap{opacity:1;}""")

# Add animation CSS globally (before the dept-pyr section)
tile_anim_css = """.dept-tile{cursor:pointer;opacity:0;transform:translateY(16px);animation:deptTileIn .4s ease forwards;}
@keyframes deptTileIn{to{opacity:1;transform:translateY(0);}}
.dt-tap{
  font-size:.72rem;color:var(--accent);font-weight:600;
  margin-top:.5rem;letter-spacing:.02em;
  opacity:.7;transition:opacity .2s;
}
"""
html = html.replace("/* Dept section switcher */", tile_anim_css + "/* Dept section switcher */")
print("Moved dept tile animation to global CSS")

# Add dept pyramid hide/show transition (same as main pyramid)
old_dept_pyr_css = """.dept-pyr{
  display:flex;flex-direction:column;align-items:center;gap:0;
  max-width:550px;margin:1rem auto 1.5rem;
}"""
new_dept_pyr_css = """.dept-pyr{
  display:flex;flex-direction:column;align-items:center;gap:0;
  max-width:550px;margin:1rem auto 1.5rem;
  transition:opacity .5s ease,transform .5s ease;
}
.dept-pyr.hidden{
  opacity:0;transform:translateY(-20px) scale(.96);
  pointer-events:none;position:absolute;width:100%;
}"""
html = html.replace(old_dept_pyr_css, new_dept_pyr_css)
print("Added dept pyramid hide/show transition")

# Update showDeptTier to hide pyramid with transition
html = html.replace(
    '  $("dept-pyr").style.display = "none";\n  $("dept-sections").style.display = "none";\n  $("dept-burst-title")',
    '  $("dept-pyr").classList.add("hidden");\n  $("dept-sections").style.display = "none";\n  $("dept-burst-title")'
)
# Same in showDeptSection
html = html.replace(
    '  $("dept-pyr").style.display = "none";\n  /* Highlight active section button */',
    '  $("dept-pyr").classList.add("hidden");\n  /* Highlight active section button */'
)
print("Updated showDeptTier/Section to use transition")

# Update deptBurstBack to show pyramid with transition
old_back = '$("dept-pyr").style.display = "";'
new_back = '$("dept-pyr").classList.remove("hidden");'
html = html.replace(old_back, new_back)
print("Updated deptBurstBack to use transition")

# ═══════════════════════════════════════════════════
# 2. MAKE PYRAMIDS MORE POINTY (TRAPEZOID BARS)
# ═══════════════════════════════════════════════════

# Main pyramid: use clip-path to create trapezoid shape on each bar
# Top tier (5) is narrow, bottom tier (1) is wide
# Using clip-path: polygon() to taper the sides

old_bar_css = """.bar{
  position:relative;display:flex;align-items:center;
  justify-content:center;
  padding:.85rem 1.2rem;border-radius:var(--radius);
  border:none;cursor:pointer;
  font-family:'Outfit',sans-serif;
  color:#fff;
  transition:transform .22s cubic-bezier(.34,1.56,.64,1),
             box-shadow .22s ease,filter .22s ease;
  overflow:hidden;
  min-height:56px;
  flex-direction:column;gap:.15rem;text-align:center;
}"""

new_bar_css = """.bar{
  position:relative;display:flex;align-items:center;
  justify-content:center;
  padding:.85rem 1.2rem;border-radius:0;
  border:none;cursor:pointer;
  font-family:'Outfit',sans-serif;
  color:#fff;
  transition:transform .22s cubic-bezier(.34,1.56,.64,1),
             box-shadow .22s ease,filter .22s ease;
  overflow:hidden;
  min-height:56px;
  flex-direction:column;gap:.15rem;text-align:center;
  clip-path:polygon(var(--inset) 0%, calc(100% - var(--inset)) 0%, 100% 100%, 0% 100%);
}"""
html = html.replace(old_bar_css, new_bar_css)

# Add --inset variable per tier (more inset = more tapered at top)
html = html.replace(".t5{background:var(--t5);width:26%;}", ".t5{background:var(--t5);width:30%;--inset:12%;}")
html = html.replace(".t4{background:var(--t4);width:40%;}", ".t4{background:var(--t4);width:44%;--inset:8%;}")
html = html.replace(".t3{background:var(--t3);width:58%;}", ".t3{background:var(--t3);width:60%;--inset:5%;}")
html = html.replace(".t2{background:var(--t2);width:78%;}", ".t2{background:var(--t2);width:80%;--inset:3%;}")
html = html.replace(".t1{background:var(--t1);width:100%;}", ".t1{background:var(--t1);width:100%;--inset:1%;}")
print("Made main pyramid more pointy with clip-path trapezoids")

# Reduce gap between bars to 2px for tighter pyramid look
html = html.replace(
    "display:flex;flex-direction:column;align-items:center;gap:6px;",
    "display:flex;flex-direction:column;align-items:center;gap:2px;"
)
print("Tightened pyramid bar spacing")

# Dept pyramid: same treatment
old_dept_bar = """.dept-pyr-bar{
  display:flex;align-items:center;justify-content:center;gap:.4rem;
  padding:.75rem 1rem;border:none;cursor:pointer;
  font-family:'Outfit',sans-serif;font-weight:600;font-size:.85rem;
  color:#fff;transition:all .25s;text-align:center;
  border-radius:4px;margin-bottom:3px;
}"""
new_dept_bar = """.dept-pyr-bar{
  display:flex;align-items:center;justify-content:center;gap:.4rem;
  padding:.75rem 1rem;border:none;cursor:pointer;
  font-family:'Outfit',sans-serif;font-weight:600;font-size:.85rem;
  color:#fff;transition:all .25s;text-align:center;
  border-radius:0;margin-bottom:2px;
  clip-path:polygon(var(--inset) 0%, calc(100% - var(--inset)) 0%, 100% 100%, 0% 100%);
}"""
html = html.replace(old_dept_bar, new_dept_bar)

html = html.replace(".dept-pyr-bar.dp5{background:#8B6AAF;width:35%;}", ".dept-pyr-bar.dp5{background:#8B6AAF;width:38%;--inset:12%;}")
html = html.replace(".dept-pyr-bar.dp4{background:#C49A5C;width:50%;}", ".dept-pyr-bar.dp4{background:#C49A5C;width:52%;--inset:8%;}")
html = html.replace(".dept-pyr-bar.dp3{background:#7B9EA8;width:65%;}", ".dept-pyr-bar.dp3{background:#7B9EA8;width:67%;--inset:5%;}")
html = html.replace(".dept-pyr-bar.dp2{background:#A69B8C;width:80%;}", ".dept-pyr-bar.dp2{background:#A69B8C;width:82%;--inset:3%;}")
html = html.replace(".dept-pyr-bar.dp1{background:var(--fg3);width:95%;}", ".dept-pyr-bar.dp1{background:var(--fg3);width:98%;--inset:1%;}")
print("Made dept pyramid more pointy")

# Mobile adjustments for dept pyramid
html = html.replace(".dept-pyr-bar.dp5{width:50%;}", ".dept-pyr-bar.dp5{width:52%;}")
html = html.replace(".dept-pyr-bar.dp4{width:62%;}", ".dept-pyr-bar.dp4{width:64%;}")
html = html.replace(".dept-pyr-bar.dp3{width:75%;}", ".dept-pyr-bar.dp3{width:77%;}")
html = html.replace(".dept-pyr-bar.dp2{width:88%;}", ".dept-pyr-bar.dp2{width:90%;}")

# Fix mobile main pyramid widths
html = html.replace("  .t1{width:100%!important;}.t2{width:80%!important;}", "  .t1{width:100%!important;}.t2{width:82%!important;}")
html = html.replace("  .t3{width:62%!important;}.t4{width:46%!important;}", "  .t3{width:64%!important;}.t4{width:48%!important;}")
html = html.replace("  .t5{width:32%!important;}", "  .t5{width:34%!important;}")

# Small mobile
html = html.replace("  .t5{width:36%!important;}", "  .t5{width:38%!important;}")
print("Updated mobile pyramid widths")

# ═══════════════════════════════════════════════════
# 3. ADD OUTDOOR & ADVENTURE CATEGORY
# ═══════════════════════════════════════════════════

json_match = re.search(r'(<script id="guides" type="application/json">)(.*?)(</script>)', html, re.DOTALL)
guides = json.loads(json_match.group(2))

outdoor_guide = {
    "id": "outdoor",
    "label": "Outdoor & Adventure",
    "cats": [
        {"id": "hk", "name": "Hiking & Trekking"},
        {"id": "cl", "name": "Climbing & Alpine"},
        {"id": "rn", "name": "Trail Running"},
        {"id": "cm", "name": "Camping & Backpacking"},
        {"id": "sf", "name": "Surf & Water"},
        {"id": "ls", "name": "Outdoor Lifestyle"},
        {"id": "g", "name": "General"}
    ],
    "tiers": [
        {"n":5,"name":"Technical Elite","price":"$400\u2013$1,200+","note":"Best-in-class technical gear for professionals and serious enthusiasts. Cutting-edge materials, alpine-tested construction."},
        {"n":4,"name":"Premium Performance","price":"$150\u2013$600","note":"High-quality gear that balances performance with everyday wearability. Strong brand identity beyond the trail."},
        {"n":3,"name":"Core Outdoor","price":"$80\u2013$300","note":"The backbone of the outdoor industry. Reliable, well-tested gear that handles most conditions competently."},
        {"n":2,"name":"Accessible Outdoor","price":"$40\u2013$150","note":"Gateway brands that make outdoor gear approachable. Good value for recreational users and weekend warriors."},
        {"n":1,"name":"Mass Outdoor","price":"$15\u2013$80","note":"Budget-friendly options from general retailers. Adequate for casual outdoor activities and light use."}
    ],
    "brands": [
        # Tier 5 — Technical Elite
        {"name":"Arc\u2019teryx","tier":5,"cat":"cl","desc":"The gold standard of technical outerwear. Arc\u2019teryx obsesses over construction details the way watchmakers obsess over movements \u2014 die-cut Gore-Tex, micro-seam taping, and patterns refined over decades of alpine testing.","known":"Gore-Tex Pro shells, Alpha SV","pop":"Premium Gore-Tex jackets, technical layering","pod":"Unmatched construction quality and fit precision \u2014 every panel is designed for movement in vertical terrain","audience":"Serious climbers, backcountry skiers, and gear-obsessed professionals 25\u201350","star":True,"country":"\U0001f1e8\U0001f1e6 Canada","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Backcountry \u00b7 Nordstrom","tags":["outdoor-specialist"],"fame":5,"price_anchor":"Alpha SV Jacket \u00b7 $800","who_wears":"Tech workers, serious mountaineers, urban minimalists who want the best","entry_point":"Atom LT insulated jacket"},
        {"name":"Mammut","tier":5,"cat":"cl","desc":"Swiss alpine heritage since 1862. Mammut combines 160 years of rope-making expertise with cutting-edge apparel \u2014 everything is tested in the Alps before it ships.","known":"Alpine climbing gear, Eiger Extreme line","pop":"Technical shells, climbing harnesses, mountaineering packs","pod":"Deepest alpine heritage of any outdoor brand \u2014 started as a rope company and still makes the best","audience":"European alpinists, technical climbers, ski mountaineers","star":False,"country":"\U0001f1e8\U0001f1ed Switzerland","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Backcountry","tags":["outdoor-specialist"],"fame":3,"price_anchor":"Nordwand Pro HS Jacket \u00b7 $750","who_wears":"European mountain guides, serious alpinists","entry_point":"Convey Tour HS hooded jacket"},
        {"name":"Norrøna","tier":5,"cat":"cl","desc":"Norwegian brand making uncompromising technical gear since 1929. Family-owned and fiercely independent \u2014 their trollveggen line is named after Europe\u2019s tallest vertical rock face.","known":"trollveggen line, Scandinavian alpine gear","pop":"Gore-Tex Pro shells, ski touring gear","pod":"Norwegian heritage and independence \u2014 never acquired, never diluted, still family-run after 90+ years","audience":"Scandinavian outdoor enthusiasts, backcountry skiers, alpine climbers","star":False,"country":"\U0001f1f3\U0001f1f4 Norway","dist":"Own website \u00b7 REI \u00b7 Backcountry","tags":["outdoor-specialist"],"fame":2,"price_anchor":"trollveggen Gore-Tex Pro Jacket \u00b7 $700","who_wears":"Nordic skiers and climbers who want the local alternative to Arc\u2019teryx","entry_point":"falketind Gore-Tex jacket"},
        {"name":"Veilance","tier":5,"cat":"ls","desc":"Arc\u2019teryx\u2019s urban line \u2014 technical fabrics and construction hidden inside minimalist silhouettes. The bridge between outdoor performance and architectural fashion.","known":"Technical urban outerwear","pop":"Gore-Tex shells, clean silhouettes","pod":"Only brand successfully merging Arc\u2019teryx-level construction with high-fashion minimalism","audience":"Design-conscious professionals 28\u201345 who want stealth performance","star":False,"country":"\U0001f1e8\U0001f1e6 Canada","dist":"Own stores \u00b7 Own website \u00b7 Ssense \u00b7 Mr Porter","tags":["outdoor-specialist"],"fame":3,"price_anchor":"Mionn IS Jacket \u00b7 $500","who_wears":"Architects, creatives, and tech workers who live in rainy cities","entry_point":"Isogon MX jacket"},
        {"name":"Klättermusen","tier":5,"cat":"cl","desc":"Swedish brand named after the Norse goddess of mountaineering. Obsessively sustainable \u2014 pioneers in recycled materials and circular design, without compromising technical performance.","known":"Sustainable alpine gear, Allgr\u00f6n recycled fabrics","pop":"Technical shells, insulated jackets","pod":"Most sustainability-focused technical brand \u2014 circular design is core philosophy, not marketing","audience":"Environmentally conscious alpinists and backcountry enthusiasts","star":False,"country":"\U0001f1f8\U0001f1ea Sweden","dist":"Own website \u00b7 Backcountry \u00b7 Select retailers","tags":["outdoor-specialist"],"fame":1,"price_anchor":"Asynja Jacket \u00b7 $600","who_wears":"Sustainability-minded climbers and Swedish outdoor purists","entry_point":"Einride jacket"},
        {"name":"Goldwin","tier":5,"cat":"g","desc":"Japanese precision meets outdoor performance. Originally a ski brand for Olympians, Goldwin now crafts technically sophisticated apparel with the restrained aesthetics Japan is known for.","known":"Japanese technical outerwear, ski heritage","pop":"Technical shells, insulated jackets, premium fleece","pod":"Japanese attention to detail and understated aesthetics in a technical package \u2014 quality rivals Arc\u2019teryx","audience":"Design-aware outdoor enthusiasts who appreciate Japanese craftsmanship","star":False,"country":"\U0001f1ef\U0001f1f5 Japan","dist":"Own stores \u00b7 Own website \u00b7 Mr Porter","tags":["outdoor-specialist"],"fame":2,"price_anchor":"GORE-TEX 3L Shell Jacket \u00b7 $650","who_wears":"Japanese outdoor purists, design-conscious skiers","entry_point":"Fleece jacket"},

        # Tier 4 — Premium Performance
        {"name":"Patagonia","tier":4,"cat":"g","desc":"The conscience of the outdoor industry. Patagonia builds genuinely excellent gear while running their company like an environmental nonprofit that happens to sell jackets.","known":"Environmental activism, Better Sweater, Nano Puff","pop":"Fleece, insulated jackets, shells","pod":"No other brand has built a business model around environmental activism this successfully \u2014 1% for the Planet founder","audience":"Environmentally conscious outdoor enthusiasts 22\u201355 who align purchases with values","star":True,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Backcountry \u00b7 Nordstrom","tags":["outdoor-specialist"],"fame":5,"price_anchor":"Nano Puff Jacket \u00b7 $260","who_wears":"Environmental professionals, Silicon Valley, outdoor families","entry_point":"Better Sweater fleece"},
        {"name":"The North Face","tier":4,"cat":"g","desc":"The most recognized outdoor brand on Earth. TNF bridges serious expedition gear (Summit Series) and mainstream streetwear \u2014 a Nuptse is as likely to appear in a rap video as on Everest.","known":"Nuptse jacket, Summit Series, Thermoball","pop":"Down jackets, fleece, backpacks","pod":"Only outdoor brand with equal credibility on Everest and on the street \u2014 Nuptse became a cultural icon","audience":"Everyone from serious mountaineers to college students 16\u201340","star":True,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Macy\u2019s \u00b7 Nordstrom \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":5,"price_anchor":"1996 Retro Nuptse \u00b7 $330","who_wears":"College students, urban streetwear fans, and actual mountaineers","entry_point":"Thermoball Eco jacket"},
        {"name":"Salomon","tier":4,"cat":"rn","desc":"French brand that dominates trail running and has crossed over into fashion. Salomon\u2019s trail shoes became a streetwear staple after high-fashion cosigns.","known":"XT-6 shoes, trail running dominance","pop":"Trail running shoes, hiking boots, ski gear","pod":"Trail-to-street crossover \u2014 the only outdoor shoe brand embraced by both ultrarunners and fashion editors","audience":"Trail runners, outdoor athletes, streetwear enthusiasts 20\u201340","star":False,"country":"\U0001f1eb\U0001f1f7 France","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Nordstrom \u00b7 Ssense","tags":["outdoor-specialist"],"fame":4,"price_anchor":"XT-6 \u00b7 $180","who_wears":"Ultrarunners, fashion-forward hikers, gorpcore enthusiasts","entry_point":"X Ultra 4 hiking shoe"},
        {"name":"Fjällräven","tier":4,"cat":"hk","desc":"Swedish outdoor heritage since 1960. Fjällräven invented the Kånken backpack and G-1000 fabric \u2014 their gear is designed for Nordic conditions and built to last decades, not seasons.","known":"Kånken backpack, G-1000 fabric, Vidda Pro trousers","pop":"Backpacks, hiking pants, outdoor jackets","pod":"Scandinavian design heritage and G-1000 \u2014 a waxable cotton-polyester fabric you maintain yourself for life","audience":"Scandinavian outdoor culture enthusiasts, hikers who value durability over flash","star":False,"country":"\U0001f1f8\U0001f1ea Sweden","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Backcountry","tags":["outdoor-specialist"],"fame":4,"price_anchor":"Keb Eco-Shell Jacket \u00b7 $500","who_wears":"Nordic hiking enthusiasts, students (Kånken), nature-first outdoorspeople","entry_point":"Kånken backpack"},
        {"name":"Hoka","tier":4,"cat":"rn","desc":"Oversized midsoles that changed running forever. What started as a niche trail shoe for downhill ultramarathons became the most disruptive force in running since Nike Air.","known":"Maximalist cushioning, Clifton, Bondi","pop":"Cushioned running shoes, trail running","pod":"Invented maximalist running \u2014 the chunky sole that every brand now copies started here","audience":"Runners, healthcare workers on their feet all day, trail runners 25\u201355","star":False,"country":"\U0001f1eb\U0001f1f7 France","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Running specialty stores \u00b7 Nordstrom","tags":["outdoor-specialist"],"fame":5,"price_anchor":"Bondi 8 \u00b7 $165","who_wears":"Nurses, distance runners, anyone who stands all day","entry_point":"Clifton 9"},
        {"name":"Snow Peak","tier":4,"cat":"cm","desc":"Japanese camping elevated to an art form. Snow Peak blends titanium engineering with wabi-sabi aesthetics \u2014 their products are as much about ritual and beauty as function.","known":"Titanium cookware, premium camping gear","pop":"Camping stoves, tents, outdoor apparel","pod":"Japanese design philosophy applied to camping \u2014 turns outdoor gear into objects you display at home","audience":"Design-conscious campers, Japanese outdoor culture enthusiasts","star":False,"country":"\U0001f1ef\U0001f1f5 Japan","dist":"Own stores \u00b7 Own website \u00b7 REI","tags":["outdoor-specialist"],"fame":3,"price_anchor":"Titanium Trek 900 \u00b7 $60","who_wears":"Design enthusiasts who camp, Japanese outdoor culture fans","entry_point":"Titanium single-wall mug"},
        {"name":"Outdoor Research","tier":4,"cat":"hk","desc":"Seattle-born brand focused on what works in the Pacific Northwest \u2014 rain, snow, and everything between. OR is the quiet workhorse that mountain guides trust when it matters.","known":"Foray/Aspire rain jackets, Research gloves","pop":"Rain shells, gloves, gaiters, sun protection","pod":"Practical mountain gear without the fashion markup \u2014 professional guides choose OR for its value-to-performance ratio","audience":"Pacific Northwest hikers, mountain guides, practical outdoor enthusiasts","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own website \u00b7 REI \u00b7 Backcountry","tags":["outdoor-specialist"],"fame":3,"price_anchor":"Foray Super Stretch Jacket \u00b7 $230","who_wears":"Mountain guides, PNW hikers, practical gear buyers","entry_point":"Ferrosi pants"},
        {"name":"Black Diamond","tier":4,"cat":"cl","desc":"Born from climbing culture \u2014 Black Diamond makes the gear that keeps people alive on rock and ice. Their headlamps and carabiners are industry standards.","known":"Climbing gear, headlamps, ski poles","pop":"Climbing hardware, headlamps, alpine equipment","pod":"Climber-owned credibility \u2014 started as Chouinard Equipment, the same roots as Patagonia","audience":"Climbers, backcountry skiers, mountaineers","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own website \u00b7 REI \u00b7 Backcountry","tags":["outdoor-specialist"],"fame":4,"price_anchor":"Recon Stretch Ski Shell \u00b7 $400","who_wears":"Rock climbers, ice climbers, backcountry enthusiasts","entry_point":"Spot headlamp"},
        {"name":"Marmot","tier":4,"cat":"hk","desc":"Founded by two UC Santa Cruz students who tested gear on Alaskan expeditions. Marmot sits in the sweet spot between premium and accessible \u2014 serious gear without the sticker shock.","known":"PreCip rain jacket, NanoPro waterproofing","pop":"Rain jackets, down jackets, sleeping bags","pod":"Best value in premium outdoor gear \u2014 technical performance at prices well below Arc\u2019teryx","audience":"Value-conscious hikers and backpackers 25\u201345","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own website \u00b7 REI \u00b7 Backcountry \u00b7 Macy\u2019s","tags":["outdoor-specialist"],"fame":4,"price_anchor":"PreCip Eco Jacket \u00b7 $120","who_wears":"Backpackers, college outdoor clubs, value-minded hikers","entry_point":"PreCip Eco rain jacket"},
        {"name":"Mountain Hardwear","tier":4,"cat":"cl","desc":"Columbia\u2019s premium alpine brand. Mountain Hardwear was founded by ex-Sierra Designs engineers and makes seriously technical gear for high-altitude pursuits.","known":"Ghost Whisperer down jacket","pop":"Ultralight down, alpine shells, tents","pod":"Ghost Whisperer is the gold standard of ultralight packable down \u2014 copied but never matched","audience":"Ultralight backpackers, alpine climbers, weight-obsessed hikers","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Backcountry","tags":["outdoor-specialist"],"fame":3,"price_anchor":"Ghost Whisperer/2 Jacket \u00b7 $325","who_wears":"Ultralight thru-hikers, alpine climbers, gram counters","entry_point":"Ghost Whisperer/2 jacket"},
        {"name":"Montbell","tier":4,"cat":"hk","desc":"Japan\u2019s largest outdoor brand, founded by an Eiger veteran. Montbell is the uniqlo of outdoor gear \u2014 excellent quality, innovative materials, and prices that undercut Western competitors.","known":"Superior Down, ultralight gear at great prices","pop":"Down jackets, rain gear, sleeping bags","pod":"Japanese engineering efficiency \u2014 comparable or better specs than Western brands at significantly lower prices","audience":"Value-conscious outdoor enthusiasts, ultralight hikers","star":False,"country":"\U0001f1ef\U0001f1f5 Japan","dist":"Own stores \u00b7 Own website \u00b7 REI","tags":["outdoor-specialist"],"fame":2,"price_anchor":"Superior Down Jacket \u00b7 $180","who_wears":"Thru-hikers, Japanese outdoor enthusiasts, smart value buyers","entry_point":"Plasma 1000 Down jacket"},
        {"name":"Burton","tier":4,"cat":"g","desc":"The brand that built snowboarding from a garage hobby into a global sport. Burton\u2019s outerwear blends technical Gore-Tex protection with rider-driven style.","known":"Invented modern snowboarding gear","pop":"Gore-Tex shells, insulated jackets, snowboard gear","pod":"Founded by Jake Burton Carpenter, the godfather of snowboarding \u2014 no other brand has that origin story","audience":"Snowboarders and winter sports enthusiasts 18\u201340","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Backcountry \u00b7 Zumiez","tags":["outdoor-specialist"],"fame":4,"price_anchor":"AK Gore-Tex Cyclic Jacket \u00b7 $500","who_wears":"Dedicated snowboarders and mountain town locals","entry_point":"Covert insulated jacket"},
        {"name":"Descente Allterrain","tier":4,"cat":"ls","desc":"High-performance Japanese outerwear with a focus on urban-outdoor crossover. Descente\u2019s Allterrain line uses Schematech construction \u2014 seamless technology that eliminates stitching entirely.","known":"Schematech seamless construction, Mizusawa Down","pop":"Technical down jackets, shells","pod":"Mizusawa Down is handmade in a single Japanese factory with zero-stitch construction \u2014 unmatched finish quality","audience":"Design-conscious professionals who want performance without looking outdoorsy","star":False,"country":"\U0001f1ef\U0001f1f5 Japan","dist":"Own stores \u00b7 Own website \u00b7 Mr Porter","tags":["outdoor-specialist"],"fame":2,"price_anchor":"Mizusawa Down Mountaineer \u00b7 $1,000","who_wears":"Japanese fashion enthusiasts, architects, design professionals","entry_point":"Allterrain stretch packable jacket"},

        # Tier 3 — Core Outdoor
        {"name":"Columbia","tier":3,"cat":"g","desc":"Portland\u2019s outdoor giant makes gear for every activity and every budget. Columbia may not win awards for innovation, but their Omni-Heat and Omni-Tech technologies deliver solid performance at accessible prices.","known":"Omni-Heat reflective lining, wide product range","pop":"Rain jackets, fleece, hiking boots","pod":"Broadest outdoor product range at accessible prices \u2014 from fishing to skiing, all under one roof","audience":"Recreational outdoor families, casual hikers, value shoppers 25\u201360","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Macy\u2019s \u00b7 Kohl\u2019s \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":5,"price_anchor":"Watertight II Rain Jacket \u00b7 $90","who_wears":"Suburban families, recreational hikers, budget-conscious outdoor shoppers","entry_point":"Steens Mountain fleece"},
        {"name":"Merrell","tier":3,"cat":"hk","desc":"The hiking shoe brand that made trail footwear comfortable. Merrell\u2019s Moab (Mother of All Boots) is the best-selling hiking shoe in America for a reason.","known":"Moab hiking shoe, Vibram soles","pop":"Hiking shoes and boots, trail running shoes","pod":"Moab is the most trusted name in entry-to-mid hiking footwear \u2014 it just works","audience":"Day hikers, casual trail walkers, outdoor beginners 30\u201360","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 DSW \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":4,"price_anchor":"Moab 3 Mid Waterproof \u00b7 $150","who_wears":"Weekend hikers, national park visitors, anyone needing a reliable trail shoe","entry_point":"Moab 3 hiking shoe"},
        {"name":"Helly Hansen","tier":3,"cat":"sf","desc":"Norwegian brand that invented modern waterproof technology in 1877. HH is the choice of professional sailors and offshore workers \u2014 real maritime heritage, not marketing.","known":"Helly Tech waterproofing, sailing gear","pop":"Rain jackets, sailing gear, ski apparel","pod":"Genuine maritime heritage \u2014 professional sailors and offshore crews depend on HH when conditions are worst","audience":"Sailors, Scandinavian outdoor enthusiasts, ski resort workers","star":False,"country":"\U0001f1f3\U0001f1f4 Norway","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":4,"price_anchor":"Odin 9 Worlds Infinity Shell \u00b7 $500","who_wears":"Professional sailors, Scandinavian outdoor culture, ski industry workers","entry_point":"Seven J rain jacket"},
        {"name":"Jack Wolfskin","tier":3,"cat":"hk","desc":"Germany\u2019s largest outdoor brand, ubiquitous across Europe but barely known in the US. Jack Wolfskin makes solid, well-priced gear for hiking and travel.","known":"Texapore waterproofing, European outdoor staple","pop":"Rain jackets, hiking apparel, fleece","pod":"Dominant in Germany the way TNF is in the US \u2014 the default outdoor brand for a continent of hikers","audience":"European hikers and travelers, families","star":False,"country":"\U0001f1e9\U0001f1ea Germany","dist":"Own stores \u00b7 Own website \u00b7 European multi-retailer","tags":["outdoor-specialist"],"fame":2,"price_anchor":"Troposphere Jacket \u00b7 $250","who_wears":"German and European hikers, travel enthusiasts","entry_point":"Stormy Point rain jacket"},
        {"name":"REI Co-op","tier":3,"cat":"g","desc":"The co-op\u2019s own-brand gear. REI Co-op products offer excellent value because the co-op doesn\u2019t need brand markup \u2014 tested against name brands at a fraction of the price.","known":"Best value outdoor gear, member dividends","pop":"Rain jackets, hiking pants, camping gear","pod":"Co-op model means no brand tax \u2014 gear is tested to compete with brands costing 2\u20133x more","audience":"Value-conscious REI members, outdoor beginners, practical hikers","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"REI stores \u00b7 REI website","tags":["outdoor-specialist"],"fame":4,"price_anchor":"Trailmade Rain Jacket \u00b7 $90","who_wears":"REI members, budget-conscious outdoor enthusiasts, beginners","entry_point":"Trailmade hiking pants"},
        {"name":"Danner","tier":3,"cat":"hk","desc":"Portland-made boots since 1932. Danner still handcrafts boots in Oregon using Vibram soles and Gore-Tex liners \u2014 genuine made-in-USA outdoor heritage.","known":"Trail 2650, Mountain Light, USA-made boots","pop":"Hiking boots, work boots, military footwear","pod":"One of the last premium boot brands still manufacturing in the US \u2014 recraftable, repairable, built to last","audience":"Hikers who value American craftsmanship, firefighters, hunters","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Nordstrom","tags":["outdoor-specialist"],"fame":3,"price_anchor":"Mountain Light Cascade \u00b7 $380","who_wears":"Pacific NW hikers, boot enthusiasts, heritage gear fans","entry_point":"Trail 2650 hiking shoe"},
        {"name":"Icebreaker","tier":3,"cat":"hk","desc":"New Zealand brand that pioneered merino wool as a performance fabric. Icebreaker proved that natural fibers could outperform synthetics \u2014 merino regulates temperature, resists odor, and feels incredible.","known":"Merino wool base layers and outdoor apparel","pop":"Base layers, merino t-shirts, hiking socks","pod":"Made merino wool mainstream in outdoor gear \u2014 proved natural fibers belong in technical apparel","audience":"Hikers who hate synthetic smell, merino enthusiasts, travelers","star":False,"country":"\U0001f1f3\U0001f1ff New Zealand","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 Backcountry","tags":["outdoor-specialist"],"fame":3,"price_anchor":"260 Tech LS Crewe \u00b7 $120","who_wears":"Thru-hikers, travelers, merino wool converts","entry_point":"200 Oasis base layer"},
        {"name":"Keen","tier":3,"cat":"hk","desc":"Portland brand that invented the protective toe sandal. Keen carved out a niche between Teva\u2019s casualness and Merrell\u2019s seriousness \u2014 outdoor shoes you can get wet.","known":"Newport sandal, toe protection design","pop":"Hiking sandals, waterproof hiking boots","pod":"Toe-protecting outdoor sandals \u2014 created an entirely new footwear category","audience":"River hikers, casual outdoor enthusiasts, teachers","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 REI \u00b7 DSW \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":4,"price_anchor":"Targhee III Waterproof \u00b7 $155","who_wears":"River and beach hikers, national park visitors, eco-conscious families","entry_point":"Newport H2 sandal"},
        {"name":"Prana","tier":3,"cat":"ls","desc":"Founded by climbers in Carlsbad, CA. Prana makes versatile outdoor-lifestyle clothing that transitions from crag to coffee shop \u2014 heavy on sustainable fabrics and yoga-inspired stretch.","known":"Stretch Zion pants, climbing-to-casual crossover","pop":"Climbing pants, yoga wear, outdoor lifestyle","pod":"Best climbing-to-casual crossover \u2014 Stretch Zion is the most versatile outdoor pant ever made","audience":"Climbers, yogis, active lifestyle enthusiasts 25\u201345","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own website \u00b7 REI \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":3,"price_anchor":"Stretch Zion Pant \u00b7 $89","who_wears":"Climbers, yoga practitioners, outdoor-casual crossover","entry_point":"Stretch Zion pant"},
        {"name":"Smartwool","tier":3,"cat":"hk","desc":"Colorado brand that made merino wool socks the standard for hiking. Smartwool proved that wool doesn\u2019t have to be itchy \u2014 and that good socks are the most important piece of outdoor gear.","known":"Merino wool hiking socks","pop":"Hiking socks, base layers, merino accessories","pod":"Made merino hiking socks mainstream \u2014 changed how America thinks about sock technology","audience":"Hikers, runners, anyone who learned that good socks matter","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own website \u00b7 REI \u00b7 Backcountry \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":4,"price_anchor":"Hike Classic Full Cushion Crew \u00b7 $24","who_wears":"Every serious hiker, trail runners, wool sock converts","entry_point":"Classic Hike crew socks"},
        {"name":"Oboz","tier":3,"cat":"hk","desc":"Bozeman, Montana brand making thoughtfully designed hiking footwear. Oboz plants a tree for every pair sold and builds boots that fit like they were made for your feet.","known":"BDry waterproofing, comfortable out-of-box fit","pop":"Hiking boots and shoes","pod":"Best out-of-box comfort in hiking footwear \u2014 no break-in period, plant a tree with every pair","audience":"Day hikers, national park visitors, comfort-first hikers","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own website \u00b7 REI \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":2,"price_anchor":"Bridger Mid Waterproof \u00b7 $175","who_wears":"Comfort-focused hikers, eco-conscious trail walkers","entry_point":"Sawtooth X hiking shoe"},
        {"name":"Mystery Ranch","tier":3,"cat":"cm","desc":"Bozeman-made packs trusted by US Special Forces and wildland firefighters. Mystery Ranch builds the most durable, most thoughtfully designed load-carrying packs on the market.","known":"3-ZIP design, military and fire packs","pop":"Backpacking packs, hunting packs, tactical packs","pod":"Only pack brand equally trusted by special operators and wildland firefighters \u2014 3-ZIP access is iconic","audience":"Serious backpackers, hunters, military/fire professionals","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own website \u00b7 REI \u00b7 Backcountry","tags":["outdoor-specialist"],"fame":3,"price_anchor":"Glacier Pack \u00b7 $340","who_wears":"Thru-hikers, hunters, wildland firefighters, military","entry_point":"Coulee 25 day pack"},
        {"name":"Osprey","tier":3,"cat":"cm","desc":"The backpack brand that built a cult following through obsessive fit engineering and an All Mighty Guarantee. Osprey packs are what experienced backpackers recommend to beginners.","known":"Atmos AG pack, Anti-Gravity suspension","pop":"Backpacking packs, daypacks, travel packs","pod":"Anti-Gravity suspension system and lifetime guarantee \u2014 best-fitting packs for most body types","audience":"Backpackers, travelers, outdoor enthusiasts 20\u201350","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own website \u00b7 REI \u00b7 Backcountry \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":5,"price_anchor":"Atmos AG 65 \u00b7 $310","who_wears":"Backpackers, travelers, outdoor enthusiasts","entry_point":"Daylite daypack"},
        {"name":"Cotopaxi","tier":3,"cat":"ls","desc":"Colorful, sustainable gear from a B Corp that funds poverty alleviation. Cotopaxi\u2019s Del D\u00eda line uses remnant fabrics \u2014 each piece is one-of-a-kind.","known":"Del D\u00eda remnant fabric bags, Fuego Down jacket","pop":"Colorful outerwear, daypacks, travel gear","pod":"Most fun outdoor brand \u2014 each Del D\u00eda piece is unique, and buying gear funds humanitarian aid","audience":"Young outdoor enthusiasts 18\u201335 who want color, sustainability, and social impact","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 REI","tags":["outdoor-specialist"],"fame":3,"price_anchor":"Fuego Down Jacket \u00b7 $220","who_wears":"Festival-going hikers, college outdoor clubs, social impact buyers","entry_point":"Del D\u00eda hip pack"},

        # Tier 2 — Accessible Outdoor
        {"name":"Eddie Bauer","tier":2,"cat":"g","desc":"America\u2019s original outdoor brand, founded in 1920. Eddie Bauer invented the quilted down jacket and outfitted the first American Everest expedition, though today it\u2019s more about accessible casual outdoor wear.","known":"First patented quilted down jacket, Everest heritage","pop":"Down jackets, flannel, casual outdoor wear","pod":"Invented the down jacket in 1936 \u2014 deepest American outdoor heritage, now repositioned for accessible comfort","audience":"Suburban outdoor enthusiasts, families, comfort-first shoppers 35\u201365","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":4,"price_anchor":"CirrusLite Down Jacket \u00b7 $100","who_wears":"Suburban families, casual outdoor enthusiasts, heritage fans","entry_point":"CirrusLite packable down jacket"},
        {"name":"L.L.Bean","tier":2,"cat":"g","desc":"Maine\u2019s beloved outdoor brand, famous for its lifetime guarantee and the Bean Boot. L.L.Bean is less about performance and more about the idea that outdoor gear should be dependable, plain-spoken, and last forever.","known":"Bean Boot, lifetime guarantee, Boat and Tote","pop":"Duck boots, flannel, outdoor basics","pod":"100% satisfaction guarantee and Bean Boot are American cultural icons \u2014 New England identity in a brand","audience":"New Englanders, preppy outdoor enthusiasts, families who value durability","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":5,"price_anchor":"Bean Boot \u00b7 $139","who_wears":"New Englanders, teachers, catalog shoppers, anyone who wants gear that lasts","entry_point":"Bean Boot"},
        {"name":"Timberland","tier":2,"cat":"ls","desc":"The yellow boot brand that crossed from worksite to streetwear. Timberland\u2019s 6-inch Premium boot is one of the most culturally significant shoes ever made.","known":"6-inch Premium boot, yellow boot icon","pop":"Work-inspired boots, outdoor casual wear","pod":"6-inch boot became a hip-hop and streetwear icon \u2014 bridges blue-collar work and urban fashion","audience":"Urban fashion enthusiasts, outdoor-casual crossover, streetwear fans","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 Nordstrom \u00b7 Macy\u2019s \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":5,"price_anchor":"6-Inch Premium Boot \u00b7 $198","who_wears":"Urban fashion fans, construction workers, hip-hop culture","entry_point":"6-Inch Premium boot"},
        {"name":"Carhartt","tier":2,"cat":"ls","desc":"Detroit workwear brand that became a fashion crossover through Carhartt WIP. The mainline makes indestructible work gear; WIP reinterprets it for streetwear.","known":"Chore coat, duck canvas, indestructible workwear","pop":"Work jackets, duck canvas pants, beanies","pod":"Genuine blue-collar credibility that fashion brands can\u2019t replicate \u2014 farmers and rappers wear the same jacket","audience":"Construction workers, streetwear enthusiasts, rural and urban crossover","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own stores \u00b7 Own website \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":5,"price_anchor":"Active Jacket \u00b7 $135","who_wears":"Construction workers, streetwear fans, farmers, skaters","entry_point":"Chore coat"},
        {"name":"Kuhl","tier":2,"cat":"hk","desc":"Salt Lake City brand making outdoor clothing that doesn\u2019t look like outdoor clothing. Kuhl\u2019s articulated fit and stretch fabrics make hiking pants that double as everyday pants.","known":"Renegade hiking pants, articulated fit","pop":"Hiking pants, outdoor casual shirts","pod":"Best-looking hiking pants \u2014 Renegade looks like casual wear but performs on the trail","audience":"Hikers who don\u2019t want to look like hikers, outdoor-casual crossover 30\u201355","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own website \u00b7 REI \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":3,"price_anchor":"Renegade Pant \u00b7 $89","who_wears":"Weekend hikers, travel enthusiasts, outdoor-casual crossover","entry_point":"Renegade hiking pant"},
        {"name":"Darn Tough","tier":2,"cat":"hk","desc":"Vermont-made socks with an unconditional lifetime guarantee. If your Darn Tough socks ever wear out, they replace them \u2014 no questions, no receipt needed.","known":"Lifetime guaranteed socks, Vermont-made merino","pop":"Hiking socks, running socks, everyday socks","pod":"Only sock brand with an unconditional lifetime guarantee \u2014 made in Vermont, guaranteed for life","audience":"Hikers, military, anyone tired of replacing socks","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Own website \u00b7 REI \u00b7 Backcountry \u00b7 Multi-retailer","tags":["outdoor-specialist"],"fame":4,"price_anchor":"Hiker Micro Crew Cushion \u00b7 $28","who_wears":"Thru-hikers, military, sock enthusiasts who do the math","entry_point":"Hiker Micro Crew socks"},

        # Tier 1 — Mass Outdoor
        {"name":"Wrangler ATG","tier":1,"cat":"hk","desc":"Wrangler\u2019s outdoor-focused line brings Western durability to hiking and trail wear. All Terrain Gear offers surprisingly capable outdoor clothing at big-box prices.","known":"Budget-friendly trail pants and shirts","pop":"Hiking pants, outdoor shirts","pod":"Walmart-available outdoor gear from a heritage denim brand \u2014 brings trail-ready fabrics to mass retail","audience":"Budget outdoor shoppers, Walmart customers looking for trail gear","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Walmart \u00b7 Own website \u00b7 Multi-retailer","tags":["not-outdoor-core"],"fame":2,"price_anchor":"ATG Reinforced Utility Pant \u00b7 $30","who_wears":"Budget hikers, Walmart shoppers, casual trail walkers","entry_point":"ATG trail pant"},
        {"name":"Swiss Tech","tier":1,"cat":"g","desc":"Walmart\u2019s in-house outdoor brand. Swiss Tech offers basic outdoor jackets and gear at the lowest possible price point \u2014 adequate for light outdoor use.","known":"Budget outdoor jackets at Walmart","pop":"Basic outdoor jackets, fleece, hats","pod":"Lowest price point for branded outdoor gear \u2014 Walmart exclusive","audience":"Budget shoppers, casual outdoor beginners","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Walmart","tags":["not-outdoor-core"],"fame":1,"price_anchor":"Softshell Jacket \u00b7 $25","who_wears":"Budget shoppers buying outdoor basics at Walmart","entry_point":"Fleece jacket"},
        {"name":"Ozark Trail","tier":1,"cat":"cm","desc":"Walmart\u2019s camping and outdoor house brand. Ozark Trail makes tents, coolers, and camping gear that\u2019s remarkably capable for the price \u2014 the gateway drug to outdoor recreation.","known":"Budget camping gear at Walmart","pop":"Tents, coolers, camping accessories","pod":"Most accessible entry point to camping \u2014 a family can gear up completely for under $200","audience":"First-time campers, families, budget outdoor beginners","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Walmart","tags":["not-outdoor-core"],"fame":3,"price_anchor":"6-Person Instant Tent \u00b7 $99","who_wears":"First-time camping families, budget outdoor enthusiasts","entry_point":"Camping starter kit"},
        {"name":"Magellan Outdoors","tier":1,"cat":"g","desc":"Academy Sports\u2019 outdoor house brand. Magellan makes affordable outdoor clothing and gear for Southern and Midwestern markets where Academy is the go-to sporting goods store.","known":"Budget outdoor clothing at Academy Sports","pop":"Fishing shirts, outdoor pants, budget rain gear","pod":"Academy Sports exclusive \u2014 serves the Southern outdoor market that REI doesn\u2019t reach","audience":"Southern and Midwestern outdoor shoppers, anglers, hunters","star":False,"country":"\U0001f1fa\U0001f1f8 US","dist":"Academy Sports","tags":["not-outdoor-core"],"fame":2,"price_anchor":"Laguna Madre Fishing Shirt \u00b7 $20","who_wears":"Academy Sports shoppers, Southern anglers, budget outdoor buyers","entry_point":"Fishing shirt"},
    ]
}

guides.append(outdoor_guide)

# Update JSON
new_json = json.dumps(guides, ensure_ascii=False)
html = html[:json_match.start(2)] + new_json + html[json_match.end(2):]
print(f"Added Outdoor & Adventure guide with {len(outdoor_guide['brands'])} brands")

# Add tab for outdoor in the Seasonal section
# Find where the tabs are grouped — look for 'winter' and 'knitwear' labels
# The tab rendering is done in JS, we need to add outdoor to the section groups

# Find the section definitions in JS
sec_match = re.search(r'var sections\s*=\s*\[(.*?)\];', html, re.DOTALL)
if sec_match:
    old_sections = sec_match.group(0)
    # Add outdoor to Seasonal section
    old_sections_text = sec_match.group(1)
    new_sections_text = old_sections_text.replace(
        '{"label":"Seasonal","ids":["winter","knitwear"]}',
        '{"label":"Seasonal","ids":["winter","knitwear","outdoor"]}'
    )
    html = html.replace(old_sections, 'var sections = [' + new_sections_text + '];')
    print("Added outdoor to Seasonal section tabs")

# Validate
json_match2 = re.search(r'<script id="guides" type="application/json">(.*?)</script>', html, re.DOTALL)
g2 = json.loads(json_match2.group(1))
total = sum(len(g["brands"]) for g in g2)
print(f"JSON OK: {len(g2)} guides, {total} total brands")

# Check for outdoor guide
outdoor = [g for g in g2 if g["id"] == "outdoor"]
if outdoor:
    print(f"Outdoor guide: {len(outdoor[0]['brands'])} brands")

open("prism.html", "w").write(html)
print(f"Saved. File size: {len(html)//1024} KB")
