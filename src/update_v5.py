#!/usr/bin/env python3
"""
update_v5.py — Four changes:
1. Fame labels → Spotlight metaphor (Headliner/Spotlight/In the Mix/Sleeper/Cameo)
2. Dept store animation → match main pyramid explode/implode animation
3. Add Activewear/Gym category
4. Add "outdoor" and "activewear" to the seasonal group
"""

import json, re

PATH = "prism.html"

with open(PATH, "r", encoding="utf-8") as f:
    html = f.read()

# ═══════════════════════════════════════════════════════════════
# 1. UPDATE FAME LABELS
# ═══════════════════════════════════════════════════════════════

# Update the fameBadge function
old_fame = 'var labels = {5:"Go-To",4:"Popular",3:"Familiar",2:"Under the Radar",1:"Niche"};'
new_fame = 'var labels = {5:"Headliner",4:"Spotlight",3:"In the Mix",2:"Sleeper",1:"Cameo"};'
assert old_fame in html, "Cannot find old fame labels"
html = html.replace(old_fame, new_fame)
print("✓ Fame labels updated to Spotlight metaphor")

# ═══════════════════════════════════════════════════════════════
# 2. FIX DEPT STORE ANIMATION (match main pyramid)
# ═══════════════════════════════════════════════════════════════

# Replace showDeptTier to use explode-style animation
old_showDeptTier = '''function showDeptTier(tierNum){
  var t = DEPT_DATA.tiers.find(function(x){ return x.tier === tierNum; });
  if(!t) return;
  deptView = "tier-" + tierNum;
  $("dept-pyr").classList.add("hidden");
  $("dept-sections").style.display = "none";
  $("dept-burst-title").textContent = "Tier " + t.tier + " \\u2014 " + esc(t.name);
  $("dept-burst-note").textContent = t.note;
  $("dept-tiles").innerHTML = t.stores.map(function(s, idx){
    return '<div class="dept-tile" data-dept-src="tier" data-dept-tier="' + tierNum + '" data-dept-idx="' + idx + '" role="button" tabindex="0">' +
      '<div class="dt-name">' + esc(s.name) + '</div>' +
      '<div class="dt-known">' + esc(s.known) + '</div>' +
      '<div class="dt-desc">' + esc(s.desc) + '</div>' +
      '<div class="dt-meta"><span class="dt-tag dtg' + t.tier + '">Tier ' + t.tier + '</span>' +
        (s.city ? '<span class="dt-tag dtg-intl">' + esc(s.city) + '</span>' : '') +
      '</div>' +
      '<div class="dt-tap">Tap for details \\u2192</div>' +
      '</div>';
  }).join("");
  $("dept-burst").classList.add("open");
  /* Stagger tile animations */
  var allTiles = $("dept-tiles").querySelectorAll(".dept-tile");
  allTiles.forEach(function(tile, i){ tile.style.animationDelay = (i * 0.06) + "s"; });
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}'''

new_showDeptTier = '''function showDeptTier(tierNum){
  var t = DEPT_DATA.tiers.find(function(x){ return x.tier === tierNum; });
  if(!t) return;
  deptView = "tier-" + tierNum;
  $("dept-sections").style.display = "none";
  $("dept-burst-title").textContent = "Tier " + t.tier + " \\u2014 " + esc(t.name);
  $("dept-burst-note").textContent = t.note;
  $("dept-tiles").innerHTML = t.stores.map(function(s, idx){
    return '<div class="dept-tile" data-dept-src="tier" data-dept-tier="' + tierNum + '" data-dept-idx="' + idx + '" role="button" tabindex="0">' +
      '<div class="dt-name">' + esc(s.name) + '</div>' +
      '<div class="dt-known">' + esc(s.known) + '</div>' +
      '<div class="dt-desc">' + esc(s.desc) + '</div>' +
      '<div class="dt-meta"><span class="dt-tag dtg' + t.tier + '">Tier ' + t.tier + '</span>' +
        (s.city ? '<span class="dt-tag dtg-intl">' + esc(s.city) + '</span>' : '') +
      '</div>' +
      '<div class="dt-tap">Tap for details \\u2192</div>' +
      '</div>';
  }).join("");
  $("dept-pyr").classList.add("hidden");
  $("dept-burst").classList.add("open");
  deptExplode();
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}'''

assert old_showDeptTier in html, "Cannot find old showDeptTier"
html = html.replace(old_showDeptTier, new_showDeptTier)
print("✓ showDeptTier updated with explode animation")

# Replace showDeptSection similarly
old_showDeptSection_anim = '''  $("dept-burst").classList.add("open");
  /* Stagger tile animations */
  var allTiles = $("dept-tiles").querySelectorAll(".dept-tile");
  allTiles.forEach(function(tile, i){ tile.style.animationDelay = (i * 0.06) + "s"; });
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}

function deptBurstBack(){'''

new_showDeptSection_anim = '''  $("dept-pyr").classList.add("hidden");
  $("dept-burst").classList.add("open");
  deptExplode();
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}

function deptBurstBack(){'''

# Need to be careful — there are two instances of the stagger pattern. 
# The first one was replaced in showDeptTier. The remaining one is in showDeptSection.
assert old_showDeptSection_anim in html, "Cannot find showDeptSection animation block"
html = html.replace(old_showDeptSection_anim, new_showDeptSection_anim)
print("✓ showDeptSection updated with explode animation")

# Replace deptBurstBack to use implode animation
old_deptBurstBack = '''function deptBurstBack(){
  deptView = "";
  $("dept-burst").classList.remove("open");
  $("dept-pyr").classList.remove("hidden");
  $("dept-sections").style.display = "";
  /* Reset section buttons */
  var btns = $("dept-sections").querySelectorAll(".dept-sec-btn");
  btns.forEach(function(b){ b.setAttribute("aria-pressed", "false"); });
  $("dept-pyr").scrollIntoView({behavior:"smooth", block:"start"});
}'''

new_deptBurstBack = '''function deptBurstBack(){
  if(deptClosing) return;
  deptClosing = true;
  deptImplode(function(){
    deptView = "";
    $("dept-burst").classList.remove("open");
    $("dept-pyr").classList.remove("hidden");
    $("dept-sections").style.display = "";
    /* Reset section buttons */
    var btns = $("dept-sections").querySelectorAll(".dept-sec-btn");
    btns.forEach(function(b){ b.setAttribute("aria-pressed", "false"); });
    deptClosing = false;
    $("dept-pyr").scrollIntoView({behavior:"smooth", block:"start"});
  });
}'''

assert old_deptBurstBack in html, "Cannot find old deptBurstBack"
html = html.replace(old_deptBurstBack, new_deptBurstBack)
print("✓ deptBurstBack updated with implode animation")

# Add deptExplode and deptImplode functions + deptClosing var
# Insert right before the openDeptDetail function
inject_point = "function openDeptDetail(s){"
dept_anim_js = '''var deptClosing = false;

function deptExplode(){
  var tiles = Array.from($("dept-tiles").querySelectorAll(".dept-tile"));
  var pyrRect = $("dept-pyr").getBoundingClientRect();
  var cx = pyrRect.left + pyrRect.width / 2;
  var cy = pyrRect.top + pyrRect.height / 2;
  tiles.forEach(function(tile, i){
    var r = tile.getBoundingClientRect();
    var dx = cx - (r.left + r.width / 2);
    var dy = cy - (r.top + r.height / 2);
    tile.style.transition = "none";
    tile.style.transform = "translate(" + dx + "px," + dy + "px) scale(.12) rotate(" + (Math.random()*40-20) + "deg)";
    tile.style.opacity = "0";
    tile.style.animation = "none";
    requestAnimationFrame(function(){
      requestAnimationFrame(function(){
        var delay = Math.min(i * 18, 600);
        tile.style.transition = "transform .65s cubic-bezier(.16,1,.3,1) " + delay + "ms, opacity .4s ease " + delay + "ms";
        tile.style.transform = "none";
        tile.style.opacity = "1";
      });
    });
  });
}

function deptImplode(done){
  var tiles = Array.from($("dept-tiles").querySelectorAll(".dept-tile"));
  if(!tiles.length){ done(); return; }
  var pyrRect = $("dept-pyr").getBoundingClientRect();
  var cx = pyrRect.left + pyrRect.width / 2;
  var cy = pyrRect.top + pyrRect.height / 2;
  tiles.forEach(function(tile, i){
    var r = tile.getBoundingClientRect();
    var dx = cx - (r.left + r.width / 2);
    var dy = cy - (r.top + r.height / 2);
    var delay = Math.min((tiles.length - i) * 10, 300);
    tile.style.transition = "transform .45s cubic-bezier(.7,0,.3,1) " + delay + "ms, opacity .3s ease " + delay + "ms";
    tile.style.transform = "translate(" + dx + "px," + dy + "px) scale(.1) rotate(" + (Math.random()*30-15) + "deg)";
    tile.style.opacity = "0";
  });
  setTimeout(done, 650);
}

''' + inject_point
assert inject_point in html, "Cannot find openDeptDetail injection point"
html = html.replace(inject_point, dept_anim_js, 1)
print("✓ deptExplode and deptImplode functions added")

# Remove the CSS animation on .dept-tile that conflicts with JS animation
# The old CSS makes tiles animate on their own via keyframes
old_dept_tile_anim = '''.dept-tile{cursor:pointer;opacity:0;transform:translateY(16px);animation:deptTileIn .4s ease forwards;}
@keyframes deptTileIn{to{opacity:1;transform:translateY(0);}}'''

new_dept_tile_anim = '''.dept-tile{cursor:pointer;}'''

assert old_dept_tile_anim in html, "Cannot find old dept-tile animation CSS"
html = html.replace(old_dept_tile_anim, new_dept_tile_anim)
print("✓ Removed CSS keyframe animation from dept-tile (now uses JS explode)")

# ═══════════════════════════════════════════════════════════════
# 3. ADD ACTIVEWEAR/GYM CATEGORY
# ═══════════════════════════════════════════════════════════════

activewear_guide = {
    "id": "activewear",
    "label": "Activewear & Gym",
    "source": "activewear.html",
    "cats": [
        {"id": "y", "name": "Yoga & Studio"},
        {"id": "r", "name": "Running"},
        {"id": "g", "name": "Gym & Training"},
        {"id": "a", "name": "Athleisure"},
        {"id": "o", "name": "General"}
    ],
    "tiers": [
        {"n": 1, "name": "Mass Market / Basic", "price": "$15\u2013$50", "note": "<b>Functional basics.</b> Gets the job done for the gym. Moisture-wicking polyester, basic construction, nothing memorable. You wear it, sweat in it, wash it, repeat. No one at the gym notices or cares."},
        {"n": 2, "name": "Solid Performance", "price": "$40\u2013$100", "note": "<b>Performance meets identity.</b> Real athletic technology \u2014 better fabrics, better cuts, actual R&D behind the product. The Nike swoosh or Adidas stripes carry meaning here. You feel a difference in fit and function over Tier 1."},
        {"n": 3, "name": "Premium Activewear", "price": "$80\u2013$150", "note": "<b>The athleisure sweet spot.</b> These brands blur the line between gym and street. You can wear Vuori joggers to brunch without looking like you just left the gym. Superior fabrics, tailored cuts, and genuine style. This is where activewear becomes fashion."},
        {"n": 4, "name": "Luxury Performance", "price": "$120\u2013$300", "note": "<b>Elevated essentials.</b> Premium materials like Pima cotton, cashmere blends, and proprietary performance fabrics. These pieces look as good at a coffee shop as they do in the studio. Design-forward with fashion credibility."},
        {"n": 5, "name": "Designer Activewear", "price": "$200\u2013$600+", "note": "<b>Fashion house athletics.</b> Luxury brands that bring runway aesthetics to activewear. You\u2019re paying for the design vision, the brand cachet, and materials that feel unlike anything else. Statement pieces for people who want their gym wardrobe to be an extension of their style."}
    ],
    "brands": [
        {"name": "Lululemon", "tier": 3, "cat": "y", "desc": "The brand that created the premium activewear category. ABC pants are genuinely the best athleisure pant under $150. Metal Vent Tech shirts are exceptional for training. The only activewear brand where every guy who tries it becomes a convert.", "known": "ABC pants and Metal Vent Tech \u2014 the activewear gold standard", "pop": "Vuori, Rhone, Alo \u2014 premium activewear competing on fabric and lifestyle", "pod": "Created the premium men\u2019s activewear category; ABC pant is the definitive gym-to-street crossover", "audience": "25\u201345 \u00b7 Active professionals who want gym clothes they can wear to brunch", "star": True, "country": "\U0001f1e8\U0001f1e6 Canada", "dist": "Own stores \u00b7 Own website", "tags": ["athleisure", "premium-fabric", "versatile"], "fame": 5, "price_anchor": "ABC pant \u00b7 $128", "who_wears": "Tech bros and active professionals", "entry_point": "ABC Classic-Fit pant"},
        {"name": "Vuori", "tier": 3, "cat": "a", "desc": "California-born brand that nailed the beach-meets-gym aesthetic. Softer, more relaxed fits than Lululemon. The Ponto Performance pant is their hero \u2014 genuinely comfortable enough to sleep in and sharp enough for errands.", "known": "The softest joggers in activewear", "pop": "Lululemon, Rhone, Outdoor Voices \u2014 premium athleisure with lifestyle positioning", "pod": "Softest hand-feel in the category; California-casual aesthetic that\u2019s less corporate than Lululemon", "audience": "25\u201340 \u00b7 West Coast-influenced guys who want soft, relaxed activewear", "star": True, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own stores \u00b7 Own website \u00b7 Nordstrom \u00b7 REI", "tags": ["California-casual", "soft-fabrics", "lifestyle"], "fame": 4, "price_anchor": "Ponto pant \u00b7 $94", "who_wears": "SoCal-influenced active lifestyle guys", "entry_point": "Ponto Performance pant"},
        {"name": "Alo Yoga", "tier": 4, "cat": "y", "desc": "LA-based brand that merged yoga culture with streetwear. Celebrity-backed and Instagram-driven. Their pieces photograph beautifully and the fabrics are genuinely luxurious. The Airlift line is standout.", "known": "Instagram-era yoga meets streetwear", "pop": "Lululemon, Vuori, Beyond Yoga \u2014 premium yoga-influenced activewear", "pod": "Strongest celebrity and influencer positioning; merges yoga culture with high-fashion street aesthetic", "audience": "22\u201338 \u00b7 Style-forward fitness enthusiasts influenced by LA wellness culture", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own stores \u00b7 Own website \u00b7 Nordstrom", "tags": ["yoga", "streetwear", "Instagram-aesthetic"], "fame": 4, "price_anchor": "Airlift hoodie \u00b7 $138", "who_wears": "LA wellness culture and yoga-adjacent influencers", "entry_point": "Airlift pullover hoodie"},
        {"name": "Nike", "tier": 2, "cat": "g", "desc": "The default gym brand. Dri-FIT is solid technology, and Tech Fleece joggers crossed over into casual wear. Essential for footwear, solid for training \u2014 but their activewear is more about the swoosh than the fabric.", "known": "The swoosh \u2014 default gym choice", "pop": "Adidas, Under Armour, Puma \u2014 mass-market athletic apparel", "pod": "Unmatched brand recognition; Dri-FIT technology is the baseline standard everyone else copies", "audience": "All ages \u00b7 Anyone who goes to the gym and doesn\u2019t think hard about what to wear", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own stores \u00b7 Nordstrom \u00b7 Dick\u2019s \u00b7 Multi-retailer", "tags": ["athletic", "innovation", "mass-market"], "fame": 5, "price_anchor": "Dri-FIT training tee \u00b7 $35", "who_wears": "Everyone who goes to the gym", "entry_point": "Dri-FIT training tee"},
        {"name": "Adidas", "tier": 2, "cat": "g", "desc": "Better European streetwear crossover than Nike in activewear. The 3-stripe track suit is iconic. AEROREADY fabric rivals Dri-FIT. Stronger in soccer and lifestyle than pure gym.", "known": "3-stripe track suits and AEROREADY tech", "pop": "Nike, Puma, Under Armour \u2014 athletic apparel and performance gear", "pod": "Stronger European sport heritage; 3-stripe aesthetic has more fashion credibility than the swoosh", "audience": "18\u201335 \u00b7 Soccer-influenced and streetwear-leaning gym-goers", "star": False, "country": "\U0001f1e9\U0001f1ea Germany", "dist": "Own stores \u00b7 Nordstrom \u00b7 Dick\u2019s \u00b7 Multi-retailer", "tags": ["athletic", "streetwear", "sport-heritage"], "fame": 4, "price_anchor": "AEROREADY training tee \u00b7 $30", "who_wears": "Soccer fans and European sport culture", "entry_point": "AEROREADY training tee"},
        {"name": "Under Armour", "tier": 2, "cat": "g", "desc": "Pure performance, zero fashion points. Compression gear and HeatGear are genuinely good for intense training. But wearing UA outside the gym says \u2018I don\u2019t think about clothes.\u2019 Gym only. Always.", "known": "Compression king \u2014 gym only", "pop": "Nike, Adidas, Lululemon \u2014 performance athletic apparel", "pod": "Purest performance positioning; compression and moisture-wicking focus with zero fashion aspiration", "audience": "20\u201340 \u00b7 Serious athletes who care about performance metrics, not style", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own stores \u00b7 Dick\u2019s \u00b7 Multi-retailer", "tags": ["performance", "compression", "gym-only"], "fame": 3, "price_anchor": "HeatGear compression tee \u00b7 $30", "who_wears": "Gym-focused athletes who don\u2019t care about style", "entry_point": "HeatGear Armour compression tee"},
        {"name": "Rhone", "tier": 3, "cat": "g", "desc": "Premium men\u2019s-only activewear that positions itself as the thinking man\u2019s gym brand. Commuter pant is their hero \u2014 genuinely works for office and gym. Fabrics are excellent, cuts are clean, and the styling is appropriately understated.", "known": "The Commuter pant \u2014 office-to-gym crossover", "pop": "Lululemon, Vuori, Ten Thousand \u2014 premium men\u2019s activewear", "pod": "Men\u2019s-only focus with the best office-to-gym crossover pant; more professional than Lululemon", "audience": "28\u201345 \u00b7 Finance and consulting professionals who want to go from desk to gym", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own stores \u00b7 Own website \u00b7 Nordstrom", "tags": ["office-to-gym", "premium-fabric", "understated"], "fame": 3, "price_anchor": "Commuter pant \u00b7 $138", "who_wears": "Wall Street and consulting gym-goers", "entry_point": "Commuter pant"},
        {"name": "Ten Thousand", "tier": 3, "cat": "g", "desc": "Minimalist, no-nonsense training gear. Their shorts are considered the best training shorts in the market \u2014 built-in liner, perfect length, durable construction. If you do CrossFit or serious training, these are the shorts.", "known": "Best training shorts, period", "pop": "Lululemon shorts, Nike Flex, Rhone \u2014 premium training shorts", "pod": "Laser-focused on training essentials; their shorts have cult status among serious lifters", "audience": "22\u201340 \u00b7 CrossFitters, lifters, and serious training enthusiasts", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own website \u00b7 DTC only", "tags": ["training", "minimalist", "cult-following"], "fame": 2, "price_anchor": "Interval short \u00b7 $68", "who_wears": "CrossFitters and serious lifters", "entry_point": "Interval Short"},
        {"name": "Fabletics", "tier": 1, "cat": "o", "desc": "Kevin Hart-backed subscription activewear. Aggressive VIP pricing model that\u2019s designed to get you locked into monthly purchases. Quality is fine for the price, but the subscription model is the real product.", "known": "Subscription model \u2014 decent gear, questionable business model", "pop": "Old Navy Active, Champion, Target All in Motion \u2014 budget activewear", "pod": "Celebrity-backed subscription model with aggressive VIP pricing and regular new drops", "audience": "20\u201335 \u00b7 Budget-conscious gym-goers who like monthly drops and don\u2019t mind subscriptions", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own stores \u00b7 Own website (subscription)", "tags": ["subscription", "affordable", "celebrity-backed"], "fame": 3, "price_anchor": "The One Short \u00b7 $30 (VIP)", "who_wears": "Budget-conscious activewear shoppers", "entry_point": "The One Short (VIP pricing)"},
        {"name": "Outdoor Voices", "tier": 3, "cat": "a", "desc": "The \u2018Doing Things\u2019 brand that made recreational exercise cool. Exercise dress went viral. Aesthetic is playful and approachable \u2014 the opposite of intense athletic brands. Rocky business history but the brand identity is strong.", "known": "Doing Things \u2014 making casual exercise cool", "pop": "Vuori, Alo, Girlfriend Collective \u2014 lifestyle activewear", "pod": "Strongest recreational exercise positioning; \u2018Doing Things\u2019 made non-competitive fitness aspirational", "audience": "22\u201335 \u00b7 Casual exercisers who want activewear that feels approachable, not intense", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own stores \u00b7 Own website \u00b7 Nordstrom", "tags": ["recreational", "playful", "lifestyle"], "fame": 3, "price_anchor": "CloudKnit hoodie \u00b7 $98", "who_wears": "Millennial joggers and park exercisers", "entry_point": "CloudKnit hoodie"},
        {"name": "Gymshark", "tier": 2, "cat": "g", "desc": "UK-born fitness brand built entirely on YouTube and Instagram influencer marketing. Their fitted aesthetic is popular with the bodybuilding crowd. Quality is decent for the price, cuts are gym-optimized.", "known": "Influencer-era gym brand", "pop": "Nike, Adidas, Under Armour \u2014 performance gym apparel for the social media generation", "pod": "Built entirely through fitness influencer partnerships; strongest Gen Z gym brand recognition", "audience": "18\u201330 \u00b7 Gen Z gym-goers influenced by fitness YouTube and Instagram", "star": False, "country": "\U0001f1ec\U0001f1e7 UK", "dist": "Own website \u00b7 Own stores (select)", "tags": ["influencer-driven", "fitted", "Gen-Z"], "fame": 4, "price_anchor": "Vital seamless tee \u00b7 $38", "who_wears": "Young gym-goers who follow fitness influencers", "entry_point": "Vital seamless tee"},
        {"name": "Champion", "tier": 1, "cat": "o", "desc": "Heritage athletic wear with streetwear cred. The Reverse Weave hoodie is a gym bag staple and a streetwear icon. Great for warm-ups and post-gym. Quality at this price is hard to beat.", "known": "Reverse Weave hoodie \u2014 gym bag staple", "pop": "Nike basics, Hanes, Russell Athletic \u2014 basic athletic heritage", "pod": "Authentic athletic heritage; Reverse Weave hoodie has dual gym and streetwear credibility", "audience": "16\u201330 \u00b7 Budget-conscious gym-goers who value heritage athletic aesthetic", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own stores \u00b7 Macy\u2019s \u00b7 Dick\u2019s \u00b7 Multi-retailer", "tags": ["heritage", "streetwear", "value"], "fame": 3, "price_anchor": "Reverse Weave hoodie \u00b7 $65", "who_wears": "Heritage athletic fans and streetwear enthusiasts", "entry_point": "Reverse Weave hoodie"},
        {"name": "Puma", "tier": 2, "cat": "g", "desc": "Third behind Nike and Adidas in gym wear. Decent training gear at a slight discount. Motorsport partnerships give it niche credibility. The T7 track jacket is iconic.", "known": "Bronze medalist of gym brands", "pop": "Nike, Adidas, Under Armour \u2014 athletic performance apparel", "pod": "Slight price advantage over Nike/Adidas; motorsport heritage adds niche appeal", "audience": "18\u201330 \u00b7 Value-conscious gym-goers who want brand recognition at a discount", "star": False, "country": "\U0001f1e9\U0001f1ea Germany", "dist": "Own stores \u00b7 Macy\u2019s \u00b7 Dick\u2019s \u00b7 Multi-retailer", "tags": ["athletic", "value", "motorsport"], "fame": 2, "price_anchor": "dryCELL training tee \u00b7 $28", "who_wears": "Budget-conscious athletes", "entry_point": "dryCELL training tee"},
        {"name": "Allbirds", "tier": 3, "cat": "r", "desc": "Sustainable activewear that\u2019s better known for shoes but makes solid performance apparel. Merino and tree fiber fabrics are genuinely comfortable and naturally odor-resistant. The eco-story is real.", "known": "Sustainable performance fabrics", "pop": "Vuori, On Running, Tracksmith \u2014 eco-conscious premium activewear", "pod": "Strongest sustainability story in activewear; natural fiber performance fabrics (merino, tree fiber)", "audience": "28\u201345 \u00b7 Eco-conscious professionals who want sustainable performance gear", "star": False, "country": "\U0001f1f3\U0001f1ff New Zealand", "dist": "Own stores \u00b7 Own website", "tags": ["sustainable", "natural-fiber", "eco-conscious"], "fame": 3, "price_anchor": "Natural Run tee \u00b7 $58", "who_wears": "Eco-conscious runners and casual athletes", "entry_point": "Natural Run tee"},
        {"name": "On Running", "tier": 3, "cat": "r", "desc": "Swiss running brand that crossed over into lifestyle. CloudTec cushioning is genuinely innovative and the shoes look sharp enough for everyday wear. Apparel is clean, technical, and understated.", "known": "CloudTec cushioning \u2014 running meets lifestyle", "pop": "Nike Running, HOKA, Allbirds \u2014 premium running brands with lifestyle crossover", "pod": "Swiss engineering with the cleanest lifestyle crossover in running; CloudTec is a genuine innovation", "audience": "25\u201345 \u00b7 Runners and active professionals who want technical gear that looks sharp", "star": False, "country": "\U0001f1e8\U0001f1ed Switzerland", "dist": "Own stores \u00b7 Nordstrom \u00b7 Dick\u2019s \u00b7 Multi-retailer", "tags": ["running", "Swiss-engineering", "lifestyle"], "fame": 4, "price_anchor": "Performance tee \u00b7 $78", "who_wears": "Design-conscious runners and athleisure adopters", "entry_point": "Performance-T"},
        {"name": "Tracksmith", "tier": 4, "cat": "r", "desc": "New England running heritage brand. Everything feels like it was designed for a runner who went to prep school. Beautiful materials, collegiate aesthetic, and genuinely great performance. The Harrier long sleeve is iconic.", "known": "Prep school running aesthetic", "pop": "On Running, Satisfy, District Vision \u2014 premium running brands with design focus", "pod": "Strongest heritage running aesthetic; collegiate New England style with legitimate performance", "audience": "28\u201345 \u00b7 Serious runners who care about aesthetics and appreciate heritage design", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own website \u00b7 DTC only", "tags": ["heritage-running", "collegiate", "premium"], "fame": 2, "price_anchor": "Harrier long sleeve \u00b7 $98", "who_wears": "Serious runners with design sensibility", "entry_point": "Harrier long sleeve"},
        {"name": "Satisfy Running", "tier": 5, "cat": "r", "desc": "French luxury running brand that treats running gear like fashion. Tie-dye, deconstructed seams, and fabrics that feel like nothing else. For runners who think running is an art form.", "known": "French luxury running \u2014 running as art", "pop": "Tracksmith, District Vision, Pas Normal Studios \u2014 designer running apparel", "pod": "Only brand treating running apparel as genuine fashion; French design house approach to performance", "audience": "25\u201340 \u00b7 Design-obsessed runners willing to pay luxury prices for unique running gear", "star": False, "country": "\U0001f1eb\U0001f1f7 France", "dist": "Own website \u00b7 Specialty running stores", "tags": ["luxury-running", "fashion-forward", "French"], "fame": 1, "price_anchor": "MothTech\\u2122 tee \u00b7 $175", "who_wears": "Fashion-forward runners and design enthusiasts", "entry_point": "MothTech\\u2122 tee"},
        {"name": "District Vision", "tier": 5, "cat": "r", "desc": "Meditation-meets-running brand from NYC. Known primarily for their running sunglasses but make excellent performance apparel. Mindful running philosophy with premium Japanese fabrics.", "known": "Meditation-meets-running \u2014 mindful performance", "pop": "Satisfy, Tracksmith, Pas Normal Studios \u2014 designer running and wellness", "pod": "Unique meditation-running fusion; Japanese performance fabrics with wellness philosophy", "audience": "28\u201342 \u00b7 Mindfulness-oriented runners in urban environments", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own website \u00b7 Specialty retail", "tags": ["mindful", "Japanese-fabrics", "wellness"], "fame": 1, "price_anchor": "Lightweight tee \u00b7 $145", "who_wears": "NYC runners who meditate", "entry_point": "Tomthin running tee"},
        {"name": "Reigning Champ", "tier": 4, "cat": "a", "desc": "Canadian brand that makes the finest fleece in activewear. Mid-weight terry and heavyweight fleece are benchmarks. Minimal branding, exceptional construction. The hoodie that brands like Supreme use as their blank.", "known": "The finest fleece in activewear", "pop": "Lululemon, Wings+Horns, John Elliott \u2014 premium basics and fleece", "pod": "Makes the blank that other brands buy; finest fleece construction in the market", "audience": "25\u201340 \u00b7 Quality-obsessed minimalists who want the best-made basics", "star": False, "country": "\U0001f1e8\U0001f1e6 Canada", "dist": "Own website \u00b7 Nordstrom \u00b7 Specialty retail", "tags": ["premium-fleece", "minimalist", "made-in-Canada"], "fame": 2, "price_anchor": "Midweight terry hoodie \u00b7 $155", "who_wears": "Quality-obsessed minimalists and brand insiders", "entry_point": "Midweight terry hoodie"},
        {"name": "New Balance", "tier": 2, "cat": "o", "desc": "Better known for shoes, but their activewear is solid and improving. NB Dry fabric is reliable. The brand\u2019s dad-shoe-to-cool pipeline has boosted their activewear credibility too.", "known": "Dad shoes turned cool \u2014 activewear follows", "pop": "Nike, Adidas, Asics \u2014 athletic footwear brands expanding into apparel", "pod": "Shoe-led brand credibility boost; NB Dry fabric is reliable for training", "audience": "22\u201340 \u00b7 New Balance fans extending brand loyalty from footwear to activewear", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own stores \u00b7 Nordstrom \u00b7 Dick\u2019s \u00b7 Multi-retailer", "tags": ["footwear-first", "reliable", "rising"], "fame": 2, "price_anchor": "Impact Run tee \u00b7 $45", "who_wears": "NB shoe fans who want matching activewear", "entry_point": "Impact Run tee"},
        {"name": "Old Navy Active", "tier": 1, "cat": "o", "desc": "Surprisingly decent gym basics at rock-bottom prices. StretchTech fabric works fine for casual gym sessions. Nobody will compliment you, but they won\u2019t notice either. Perfectly adequate.", "known": "Budget gym gear that gets the job done", "pop": "Target All in Motion, Amazon Essentials, Champion basics \u2014 bottom-tier gym basics", "pod": "Lowest price point for branded activewear that\u2019s actually functional", "audience": "All ages \u00b7 Budget-conscious gym-goers who just need something to sweat in", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Old Navy stores \u00b7 Own website", "tags": ["budget", "functional", "adequate"], "fame": 2, "price_anchor": "StretchTech training short \u00b7 $20", "who_wears": "Anyone who needs cheap gym clothes", "entry_point": "StretchTech training short"},
        {"name": "Target All in Motion", "tier": 1, "cat": "o", "desc": "Target\u2019s activewear house brand that quietly overdelivers. Moisture-wicking, four-way stretch, and decent styling at $20\u2013$30. The secret best value in budget activewear.", "known": "Target\u2019s surprisingly good gym line", "pop": "Old Navy Active, Amazon Essentials, Fabletics \u2014 budget activewear", "pod": "Punches above weight like all Target brands; best design at the bottom price tier", "audience": "22\u201340 \u00b7 Target shoppers who want gym gear without a separate trip", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Target stores only", "tags": ["value", "clean-design", "overperformer"], "fame": 2, "price_anchor": "Training short \u00b7 $22", "who_wears": "Target shoppers who discover it by accident", "entry_point": "Training short"},
        {"name": "ASICS", "tier": 2, "cat": "r", "desc": "Japanese running brand with serious technical credibility. Gel cushioning is proven technology. Apparel is functional and understated \u2014 designed by runners, for runners. No fashion pretension.", "known": "Japanese running precision", "pop": "Nike Running, New Balance, Brooks \u2014 serious running brands", "pod": "Deepest running science heritage; Gel technology is proven over decades of marathon testing", "audience": "25\u201450 \u00b7 Dedicated runners who prioritize performance science over brand cachet", "star": False, "country": "\U0001f1ef\U0001f1f5 Japan", "dist": "Own stores \u00b7 Dick\u2019s \u00b7 Specialty running stores", "tags": ["running-science", "Japanese", "no-frills"], "fame": 2, "price_anchor": "Core running tee \u00b7 $35", "who_wears": "Serious marathon runners", "entry_point": "Core running tee"},
        {"name": "Lorna Jane", "tier": 3, "cat": "y", "desc": "Australian activewear brand that\u2019s expanding its men\u2019s offering. Known for bold colors and functional fabrics. Strong in yoga and studio environments. The Australian fitness culture influence is real.", "known": "Australian studio activewear", "pop": "Lululemon, Alo, Vuori \u2014 premium studio and yoga activewear", "pod": "Australian fitness culture with bolder colors than North American competitors", "audience": "22\u201338 \u00b7 Studio fitness enthusiasts who want something different from Lululemon", "star": False, "country": "\U0001f1e6\U0001f1fa Australia", "dist": "Own stores \u00b7 Own website", "tags": ["Australian", "studio", "bold-color"], "fame": 1, "price_anchor": "Studio short \u00b7 $65", "who_wears": "Australian fitness culture fans", "entry_point": "Studio training short"},
        {"name": "Chubbies", "tier": 2, "cat": "o", "desc": "Started as a short-shorts brand and expanded into activewear with the same fun, irreverent energy. 5.5-inch inseam shorts are their identity. Great for the gym bro who doesn\u2019t take himself too seriously.", "known": "5.5-inch shorts and gym bro energy", "pop": "Birddogs, Ten Thousand, Rhone \u2014 men\u2019s shorts brands", "pod": "Strongest brand personality in men\u2019s shorts; 5.5-inch inseam became a cultural statement", "audience": "22\u201335 \u00b7 Fun-loving gym-goers and weekend athletes who embrace the short-shorts movement", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own website \u00b7 Multi-retailer", "tags": ["fun", "short-shorts", "irreverent"], "fame": 3, "price_anchor": "Everywear Short \u00b7 $60", "who_wears": "Weekend warriors and gym bros", "entry_point": "5.5-inch Everywear Short"},
        {"name": "Lulu\u2019s Studio", "tier": 1, "cat": "o", "desc": "Amazon\u2019s activewear house brand. Functional, cheap, and completely generic. It exists, it works, nobody will ever ask where you got it. Fine for a gym you\u2019re just getting started at.", "known": "Amazon\u2019s generic gym brand", "pop": "Amazon Essentials, Hanes Sport \u2014 lowest-tier commodity activewear", "pod": "Amazon convenience and next-day delivery at commodity prices", "audience": "All ages \u00b7 Amazon shoppers who need gym clothes delivered tomorrow", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Amazon only", "tags": ["commodity", "convenience"], "fame": 1, "price_anchor": "Training tee \u00b7 $18", "who_wears": "Amazon shoppers who don\u2019t want to think about it", "entry_point": "Training tee"},
        {"name": "Beyond Yoga", "tier": 3, "cat": "y", "desc": "Known for Spacedye fabric that\u2019s buttery soft and flattering. Men\u2019s line is growing. Studio-focused with excellent stretch and comfort. Premium yoga brand that\u2019s expanding beyond the mat.", "known": "Spacedye fabric \u2014 buttery soft studio wear", "pop": "Alo Yoga, Lululemon, Vuori \u2014 premium yoga and studio activewear", "pod": "Spacedye fabric is the softest in yoga; expanding men\u2019s line with studio-first design", "audience": "25\u201340 \u00b7 Yoga practitioners who want the softest possible studio wear", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own website \u00b7 Nordstrom", "tags": ["yoga", "soft-fabric", "studio"], "fame": 2, "price_anchor": "Spacedye jogger \u00b7 $110", "who_wears": "Dedicated yoga practitioners", "entry_point": "Spacedye Commuter jogger"},
        {"name": "NOBULL", "tier": 3, "cat": "g", "desc": "CrossFit-adjacent brand built for functional fitness. Their trainers are the go-to for WODs and the apparel matches \u2014 durable, minimal, and built to handle anything. Official shoe of the CrossFit Games.", "known": "CrossFit Games official brand", "pop": "Nike Metcon, Reebok CrossFit, Ten Thousand \u2014 functional fitness gear", "pod": "Official CrossFit Games shoe; strongest functional fitness community credibility", "audience": "22\u201340 \u00b7 CrossFitters and functional fitness athletes", "star": False, "country": "\U0001f1fa\U0001f1f8 USA", "dist": "Own website \u00b7 DTC only", "tags": ["CrossFit", "functional-fitness", "durable"], "fame": 3, "price_anchor": "Training tee \u00b7 $48", "who_wears": "CrossFitters and functional fitness athletes", "entry_point": "NOBULL training tee"},
        {"name": "Pas Normal Studios", "tier": 5, "cat": "r", "desc": "Danish cycling and running brand with minimalist Scandinavian design. Ultra-premium fabrics, architectural cuts, and a design philosophy that treats athletic apparel as an art form.", "known": "Scandinavian minimalist performance art", "pop": "Satisfy, District Vision, Rapha \u2014 designer performance apparel", "pod": "Purest Scandinavian minimalism in performance wear; architectural approach to athletic design", "audience": "28\u201445 \u00b7 Design-obsessed cyclists and runners willing to pay for Scandinavian minimalism", "star": False, "country": "\U0001f1e9\U0001f1f0 Denmark", "dist": "Own website \u00b7 Specialty cycling/running stores", "tags": ["Scandinavian", "minimalist", "design-art"], "fame": 1, "price_anchor": "Essential jersey \u00b7 $180", "who_wears": "Copenhagen cyclists and design purists", "entry_point": "Essential running tee"}
    ]
}

# Parse JSON data, add new guide, and re-serialize
json_match = re.search(r'(<script id="guides" type="application/json">)(.*?)(</script>)', html, re.DOTALL)
assert json_match, "Cannot find guides JSON script tag"

guides = json.loads(json_match.group(2))
# Check if activewear already exists
if not any(g["id"] == "activewear" for g in guides):
    guides.append(activewear_guide)
    new_json = json.dumps(guides, ensure_ascii=False)
    html = html[:json_match.start(2)] + new_json + html[json_match.end(2):]
    print(f"✓ Activewear guide added ({len(activewear_guide['brands'])} brands)")
else:
    print("⚠ Activewear guide already exists, skipping")

# ═══════════════════════════════════════════════════════════════
# 4. ADD "outdoor" AND "activewear" TO SEASONAL GROUP
# ═══════════════════════════════════════════════════════════════

old_seasonal = 'var seasonal = ["winter","knitwear"].filter(function(id){ return gMap[id]; });'
new_seasonal = 'var seasonal = ["winter","knitwear","outdoor","activewear"].filter(function(id){ return gMap[id]; });'
assert old_seasonal in html, "Cannot find seasonal group definition"
html = html.replace(old_seasonal, new_seasonal)

# Also rename the section from "Seasonal" to "Seasonal & Active"
old_section_label = 'if(seasonal.length) html += sectionHTML("Seasonal", seasonal);'
new_section_label = 'if(seasonal.length) html += sectionHTML("Seasonal & Active", seasonal);'
assert old_section_label in html, "Cannot find seasonal section label"
html = html.replace(old_section_label, new_section_label)
print("✓ Added outdoor and activewear to Seasonal & Active group")

# ═══════════════════════════════════════════════════════════════
# WRITE OUTPUT
# ═══════════════════════════════════════════════════════════════

with open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

# Count total brands
json_match2 = re.search(r'<script id="guides" type="application/json">(.*?)</script>', html, re.DOTALL)
guides2 = json.loads(json_match2.group(1))
total = sum(len(g["brands"]) for g in guides2)
print(f"\n✅ All changes applied. Total brands: {total}")
print(f"   Guides: {len(guides2)} categories")
