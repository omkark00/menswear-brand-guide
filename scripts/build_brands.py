#!/usr/bin/env python3
"""
Rebuild brand_cosmos.html with Keller positioning framework:
  - Points of Parity (POP): Who they compete with, what category signals they share
  - Points of Differentiation (POD): What uniquely sets them apart
  - Target Audience: Who buys this, age, income, lifestyle

Also adds: Aldo, Thursday Boots, Louis Vuitton, Bergdorf Goodman, Fendi, Brioni
"""

import re, json

# Map: brand_name -> (pop, pod, audience)
KELLER = {
# ═══ TIER 1 ═══
"Zara": (
    "H&M, ASOS, Shein — fast fashion competing on trend speed and low price",
    "Fastest runway-to-rack turnaround; mimics high-fashion aesthetics better than any competitor",
    "18–30 · Budget-conscious trend followers who want designer looks at fast-fashion prices"
),
"H&M": (
    "Zara, Primark, Forever 21 — high-volume fast fashion at rock-bottom prices",
    "Scale enables designer collaborations (H&M × Balmain, Mugler) no other fast-fashion brand lands",
    "16–30 · Budget-conscious shoppers needing wardrobe basics and occasional trend pieces"
),
"ASOS": (
    "Zara, Boohoo, PacSun — online fast fashion targeting trend-savvy young shoppers",
    "Unmatched multi-brand curation; carries 800+ brands alongside its own house labels",
    "18–28 · Online-first shoppers exploring niche aesthetics cheaply"
),
"Shein": (
    "H&M, Primark, Temu — competing purely on lowest possible price",
    "AI-driven micro-trend production; launches thousands of styles daily at the industry's lowest prices",
    "16–25 · Ultra-budget shoppers who prioritize quantity and trend-chasing over durability"
),
"Forever 21": (
    "H&M, Zara, PacSun — mall-based fast fashion for teens",
    "Youngest-skewing positioning; leans hardest into micro-trends and social media aesthetics",
    "14–22 · Teens and college students experimenting with identity through fashion"
),
"Primark": (
    "H&M, Shein, Walmart — competing on absolute lowest price in physical retail",
    "No online store; relies entirely on massive physical footprint with $5 price points",
    "16–30 · In-store impulse buyers who need something cheap immediately"
),
"Uniqlo": (
    "H&M, Gap, Muji — affordable basics competing on simplicity and functionality",
    "Proprietary fabric technology (Heattech, Airism, Supima) rivals brands at 2–3× the price",
    "20–45 · Value-conscious minimalists who want functional basics that quietly outperform"
),
"Gap": (
    "J.Crew, Banana Republic, Old Navy — American casual basics for the middle market",
    "Legacy American brand identity; strongest in simple denim and basic tees at mid-range prices",
    "25–45 · Middle-income Americans looking for safe, inoffensive casual basics"
),
"Old Navy": (
    "Target Goodfellow, Amazon Essentials, Walmart — budget family basics",
    "Gap's budget architecture with family-sized pricing; anchors value mall traffic",
    "25–40 · Budget-conscious families who need functional basics for the whole household"
),
"Target Goodfellow": (
    "Amazon Essentials, Old Navy, Kirkland — private-label basics at mass-retail prices",
    "Surprisingly elevated design for a mass retailer; clean aesthetics punch well above the price",
    "22–40 · Target shoppers who want clean basics without a separate clothing trip"
),
"Amazon Essentials": (
    "Kirkland, Old Navy, Hanes — lowest-tier commodity basics",
    "Next-day delivery convenience; zero design intent but maximum availability and lowest friction",
    "All ages · Anyone who needs basics delivered tomorrow and cares about nothing else"
),
"Kirkland Signature": (
    "Amazon Essentials, Hanes, Fruit of the Loom — private-label commodity basics",
    "Costco's buying power creates quality outliers (white tees, wool socks) at commodity prices",
    "30–55 · Costco members who stumble into genuinely good basics while buying groceries"
),
"Carhartt": (
    "Dickies, Wrangler, Red Wing — workwear built for manual labor",
    "Unmatched durability; the chore coat accidentally crossed into mainstream fashion as an icon",
    "25–50 · Blue-collar workers and fashion-aware urbanites who co-opted the workwear aesthetic"
),
"Dickies": (
    "Carhartt, Wrangler, Ben Davis — workwear adopted by subcultures",
    "The 874 work pant became a genuine cultural icon through skate and Chicano culture adoption",
    "18–35 · Skaters, tradespeople, and subcultural dressers who value unpretentious durability"
),
"Wrangler": (
    "Levi's, Dickies, Carhartt — durable American workwear denim",
    "Western/rodeo heritage gives it cowboy credibility no competitor has; zero fashion pretension",
    "25–55 · Rural and Western-lifestyle men who need durable jeans without fashion markup"
),
"Columbia": (
    "The North Face, Eddie Bauer, L.L.Bean — functional outdoor gear",
    "Purely functional outdoor performance; zero fashion aspiration keeps prices honest",
    "30–55 · Hikers and outdoor enthusiasts who want functional gear without paying for brand cachet"
),
"American Eagle": (
    "Abercrombie, PacSun, Hollister — mall brands targeting college-age casual",
    "Flex jeans with strong stretch technology at accessible prices; best-fitting affordable denim",
    "16–25 · College students who want comfortable casual basics at mall-brand prices"
),
"Abercrombie & Fitch": (
    "J.Crew, Gap, American Eagle — American casual competing on style and trend",
    "Genuine reinvention story; shed logo-heavy image for cleaner designs that now rival Tier 2",
    "22–35 · Young professionals who want polished casual at accessible prices"
),
"Express": (
    "H&M, Zara, Bar III — cheap going-out and entry-level workwear",
    "Once defined the young-professional going-out shirt; now declining with no clear differentiator",
    "22–30 · Young office workers buying their first blazer or going-out shirt on a budget"
),
"PacSun": (
    "Zumiez, Hollister, American Eagle — West Coast surf-adjacent casualwear for teens",
    "Strongest surf and skate lifestyle positioning at the teen price point",
    "14–22 · West Coast teens and young adults drawn to surf and skate culture"
),
"Levi's": (
    "Wrangler, Gap denim, Uniqlo jeans — affordable quality denim",
    "Invented jeans in 1853; the 501, 511, and 502 are timeless silhouettes with unmatched heritage",
    "All ages · Anyone who wears jeans — Levi's is a category-defining brand, not just a competitor"
),
"Nike": (
    "Adidas, Puma, New Balance — athletic footwear and apparel",
    "Sneaker culture kingpin; AF1s, Dunks, and Air Max transcend athletics into cultural staples",
    "All ages · Athletes and sneaker culture enthusiasts; the brand everyone owns at least one pair from"
),
"Adidas": (
    "Nike, Puma, New Balance — athletic and lifestyle footwear",
    "Stronger European streetwear credibility; Sambas and Gazelles dominate the casual fashion shoe market",
    "18–35 · Style-conscious consumers who want athletic heritage with European fashion credibility"
),
"Puma": (
    "Nike, Adidas, New Balance — athletic footwear competing on lifestyle crossover",
    "Third-place positioning with motorsport partnerships and the Suede Classic as signature heritage",
    "18–30 · Value-conscious athletic shoe buyers who want brand recognition at a slight discount"
),
"Under Armour": (
    "Nike, Adidas, Lululemon — performance athletic apparel",
    "Pure performance positioning with zero fashion aspiration; compression and moisture-wicking focus",
    "20–40 · Gym-focused athletes who want functional performance gear and don't care about style"
),
"Champion": (
    "Nike basics, Hanes, Russell Athletic — basic athletic wear",
    "The Reverse Weave hoodie became a streetwear staple; authentic heritage other basics brands lack",
    "16–30 · Streetwear enthusiasts and budget-conscious buyers who want authentic athletic heritage"
),
"Alfani": (
    "Club Room, INC, Van Heusen — department store house-brand basics",
    "Macy's-exclusive availability; fill-the-rack business casual with zero brand identity",
    "30–50 · Last-minute Macy's shoppers who need a shirt for tomorrow and don't care which brand"
),
"INC": (
    "Alfani, Bar III, Express — Macy's private-label fashion-forward line",
    "Macy's most trend-forward house label; bolder prints and styles than conservative siblings",
    "25–35 · Macy's shoppers who want something more fashion-forward than basic department store labels"
),
"Club Room": (
    "Alfani, Izod, Haggar — conservative department store basics",
    "Macy's most conservative house label; safe polos and sweaters with zero design risk",
    "35–55 · Suburban dads buying polos and sweaters without thinking about brand names"
),
"Bar III": (
    "Express suiting, Kenneth Cole, Calvin Klein suiting — budget-friendly modern suits",
    "Slimmest and most modern cuts among Macy's house labels; best budget option for a first suit",
    "22–30 · Young professionals buying their first interview suit at the lowest possible price"
),
"Sun + Stone": (
    "Alfani, Club Room, Old Navy — generic casual filler",
    "Macy's newest casualwear label; exists primarily to fill rack space at sale-driven price points",
    "20–35 · Incidental Macy's shoppers picking up casual pieces during clearance sales"
),
"Aldo": (
    "Steve Madden, Call It Spring, DSW house brands — affordable fashion footwear",
    "Broad range of trend-driven shoe styles at accessible prices; reliable for occasion-specific shoes",
    "20–35 · Budget-conscious shoppers needing dress shoes or trendy footwear for a specific occasion"
),

# ═══ TIER 2 ═══
"Calvin Klein": (
    "Tommy Hilfiger, Hugo Boss, Ralph Lauren — accessible luxury competing on brand cachet",
    "Minimalist DNA and underwear dominance; the CK waistband is one of fashion's most recognized marks",
    "22–40 · Young professionals who want clean, modern, quietly branded basics"
),
"Ralph Lauren Polo": (
    "Tommy Hilfiger, Brooks Brothers, Lacoste — American heritage and prep identity",
    "The most powerful American menswear brand identity; the polo horse signifies a specific aspirational lifestyle",
    "25–55 · Aspirational professionals and prep-culture loyalists across all income levels"
),
"Tommy Hilfiger": (
    "Ralph Lauren Polo, Nautica, Lacoste — American prep with strong logo identity",
    "Red-white-blue flag logo carries strong instant brand recognition; preppy Americana at accessible prices",
    "20–40 · Logo-conscious consumers who want recognizable American prep at mid-range prices"
),
"Banana Republic": (
    "J.Crew, Club Monaco, Massimo Dutti — work-to-weekend smart casual",
    "Gap Inc.'s premium positioning; strongest in unstructured blazers and work trousers, but only on sale",
    "28–45 · Office professionals who want polished basics and shop sales constantly"
),
"J.Crew": (
    "Banana Republic, Brooks Brothers, Club Monaco — American casual style with prep roots",
    "Style curation eye remains strong; the Ludlow suit and chinos defined a generation of American casual",
    "25–40 · Creative professionals and style-aware Americans who blend prep with personality"
),
"Brooks Brothers": (
    "Ralph Lauren, J.Crew, Charles Tyrwhitt — traditional American menswear institutions",
    "Invented the OCBD and the ready-made suit; nearly 200 years of heritage no competitor can replicate",
    "30–60 · Traditionalists, finance and law professionals who value institutional heritage"
),
"Nautica": (
    "Tommy Hilfiger, Izod, Perry Ellis — mid-range American casual with lifestyle branding",
    "Nautical theme gives slight differentiation but hasn't evolved meaningfully since the 90s",
    "30–50 · Casual shoppers loyal to brands they discovered in the 90s"
),
"Vineyard Vines": (
    "Ralph Lauren Polo, Johnnie-O, Peter Millar — New England/coastal prep lifestyle",
    "Extreme specificity of Cape Cod, New England prep; the whale logo signals a very particular lifestyle",
    "22–45 · New England prep loyalists, country club members, and coastal lifestyle aspirants"
),
"Bonobos": (
    "J.Crew, Banana Republic, Rhone — smart casual basics with strong fit",
    "Built entirely on fit innovation; most inclusive sizing system with the best chinos for every body type",
    "25–40 · Fit-conscious office professionals who struggle with standard sizing"
),
"Psycho Bunny": (
    "Ralph Lauren Polo, Lacoste, Tommy Hilfiger — branded polo shirts at mid-premium prices",
    "Skull-and-crossbones bunny logo adds edge to polo culture; louder personality than preppy competitors",
    "22–35 · Logo-conscious men who want polo-shirt culture with more attitude"
),
"Johnnie-O": (
    "Vineyard Vines, Peter Millar, Faherty — coastal prep lifestyle",
    "SoCal spin on East Coast prep; more relaxed, more sun-bleached, surfboard energy",
    "25–40 · West Coast professionals who want prep style adapted for warm, laid-back climates"
),
"Peter Millar": (
    "Vineyard Vines, Johnnie-O, Ralph Lauren — golf and country club lifestyle",
    "Highest quality in the golf-lifestyle category; performance fabrics with genuine luxury hand-feel",
    "35–60 · Country club members and serious golfers with high disposable income"
),
"UNTUCKit": (
    "Bonobos, Charles Tyrwhitt, Banana Republic — office-casual shirting",
    "Single-product innovation: shirts cut specifically to wear untucked without looking sloppy",
    "30–50 · Office-casual professionals who want neat untucked shirts without tailoring"
),
"Charles Tyrwhitt": (
    "Brooks Brothers, Thomas Pink, Bonobos dress shirts — formal/business shirting",
    "Near-custom precision through exact collar/sleeve sizing at off-the-rack prices",
    "28–55 · Finance, law, and corporate professionals who need precise dress shirt fit"
),
"Massimo Dutti": (
    "COS, Reiss, Club Monaco — smart casual at the top of Tier 2",
    "Zara parent company's premium craftsmanship; consistently punches into Tier 3 territory on quality",
    "25–45 · Style-aware professionals who want European smart-casual elegance at accessible prices"
),
"Suitsupply": (
    "Hugo Boss, Brooks Brothers suiting, Banana Republic suiting — affordable quality suits",
    "Best fabric-and-construction quality under $600; free in-store tailoring is a category-defining perk",
    "24–40 · Young professionals buying their first real suit or upgrading from department store options"
),
"Mango Man": (
    "Zara, Massimo Dutti, H&M — European fast-fashion smart casual",
    "Trendier and cheaper than sibling Massimo Dutti; better fashion edge than H&M at similar prices",
    "20–32 · European-style-conscious young men who want trend-forward pieces at fast-fashion prices"
),
"Ted Baker": (
    "Robert Graham, Paul Smith, Hugo Boss — personality-driven smart casual",
    "British eccentricity built into every piece; floral linings, bold prints, and quirky details",
    "25–40 · Men who want clothes with personality and don't mind standing out in an office"
),
"Hugo Boss": (
    "Calvin Klein, Suitsupply, Canali — mid-range to premium suiting and formalwear",
    "BOSS suiting punches above its price on construction and fit; everything else is just logo tax",
    "28–50 · Status-aware professionals who want a recognized luxury name at a mid-range price"
),
"Kenneth Cole": (
    "Calvin Klein, DKNY, Express — fading mid-range American brands",
    "Once defined urban professional cool; now declining without a clear reason to exist in a crowded tier",
    "30–45 · Shoppers loyal to the name from its peak years"
),
"DKNY": (
    "Kenneth Cole, Calvin Klein, Michael Kors — fading 90s NYC fashion brands",
    "Donna Karan's name and NYC mystique carry residual brand equity, but the product hasn't kept up",
    "25–40 · Brand-name-conscious shoppers drawn to the New York fashion mystique"
),
"Robert Graham": (
    "Ted Baker, Psycho Bunny, Tommy Bahama — loud, maximalist casual shirts",
    "Boldest prints and embroidery in the tier; every shirt is a conversation starter",
    "30–55 · Men who enjoy loud, maximalist style and want their clothing to make a statement"
),
"Scotch & Soda": (
    "Ted Baker, Mango Man, AllSaints — European fashion-forward casual",
    "Dutch eclecticism offers more creative personality than most mid-range brands",
    "22–35 · Creatively minded men who want playful European styling without premium prices"
),
"Quince": (
    "Everlane, Uniqlo, Amazon Essentials — DTC value-focused basics",
    "Lowest-possible-price luxury materials through radical DTC model; $50 cashmere, $30 linen",
    "25–45 · Value-maximizing professionals who want premium materials without brand markup"
),
"Everlane": (
    "Quince, COS, Uniqlo — minimalist ethical basics",
    "Radical price transparency and ethical supply chain as core brand identity; every cost is disclosed",
    "24–38 · Ethically minded professionals who want clean basics and transparent business practices"
),
"Buck Mason": (
    "Faherty, Marine Layer, Todd Snyder — elevated American casual basics",
    "Best-in-class tees and henleys with rugged LA craftsmanship; sits at the ceiling of Tier 2",
    "25–40 · LA-sensibility men who want premium American basics without pretension"
),
"Faherty": (
    "Marine Layer, Johnnie-O, Buck Mason — California coastal casual",
    "Soft-washed fabrics and genuine sustainability; authentic beach-town lifestyle, not manufactured",
    "25–40 · Coastal professionals with a laid-back lifestyle who want premium casual comfort"
),
"Frank and Oak": (
    "Everlane, Bonobos, COS — sustainable smart casual basics",
    "Canadian sustainability leadership with clean designs and genuine environmental commitments",
    "22–35 · Eco-conscious professionals seeking affordable, sustainable smart-casual basics"
),
"Flint and Tinder": (
    "Buck Mason, Filson, Faherty — American-made heritage casual",
    "American manufacturing emphasis with standout pieces like the waxed trucker jacket",
    "25–40 · Buy-American patriots who want heritage-inspired casual pieces from domestic factories"
),
"Marine Layer": (
    "Faherty, Buck Mason, Vuori — soft California casual basics",
    "Re-Spun fabric technology feels impossibly soft and broken-in from day one; tactile differentiation",
    "24–38 · San Francisco tech workers and weekend dressers who want the softest tees possible"
),
"Pendleton": (
    "Woolrich, Filson, L.L.Bean — heritage wool and outdoor brands",
    "Pacific Northwest wool heritage since 1863; iconic plaid patterns with genuine textile artistry",
    "30–55 · Heritage-minded men who value American textile tradition and high-quality wool"
),
"Filson": (
    "Barbour, L.L.Bean, Pendleton — heritage outdoor brands",
    "Extreme durability philosophy: bags and jackets designed to outlive the owner, guaranteed for life",
    "28–55 · Buy-it-for-life advocates who want heirloom outdoor gear with genuine Seattle heritage"
),
"L.L.Bean": (
    "Eddie Bauer, Columbia, Patagonia — outdoor heritage brands",
    "The Bean Boot is an American icon; dependable functional quality with genuine New England authenticity",
    "30–55 · Practical outdoor enthusiasts and New Englanders who value function over fashion"
),
"Eddie Bauer": (
    "L.L.Bean, Columbia, REI house brand — mid-range outdoor casual",
    "Invented the down jacket in 1936; reliable quality with no strong fashion identity",
    "30–55 · Suburban outdoor-casual men who want reliable gear without fashion pretension"
),
"Woolrich": (
    "Pendleton, Filson, L.L.Bean — American heritage outerwear",
    "Founded in 1830, America's oldest outdoor brand; the Arctic Parka has genuine expedition heritage",
    "30–55 · Heritage enthusiasts and cold-weather residents who value authentic American outdoor tradition"
),
"Barbour": (
    "Filson, Belstaff, L.L.Bean — heritage waxed-cotton outerwear",
    "British countryside heritage since 1894; waxed jackets develop beautiful patina as genuine investment pieces",
    "28–60 · British-heritage admirers, countryside enthusiasts, and investment-outerwear buyers"
),
"Patagonia": (
    "Arc'teryx, The North Face, REI — premium outdoor and sustainability brands",
    "Strongest sustainability ethos in the entire industry; 'Don't Buy This Jacket' anti-consumption stance",
    "25–50 · Environmentally conscious professionals and genuine outdoor enthusiasts"
),
"Carhartt WIP": (
    "Stüssy, Noah, Norse Projects — streetwear with workwear roots",
    "Fashion reinterpretation of workwear Carhartt; slimmer cuts and streetwear sensibility",
    "20–35 · Urban creatives and streetwear enthusiasts who want workwear credibility with fashion cuts"
),
"Stüssy": (
    "Carhartt WIP, Noah, Supreme — foundational streetwear brands",
    "Founded streetwear as a category from 80s Laguna Beach surf culture; still relevant after 40+ years",
    "18–35 · Streetwear culture participants who value OG heritage and surf-to-street credibility"
),
"Kith": (
    "Aimé Leon Dore, Noah, Fear of God Essentials — elevated NYC streetwear",
    "Ronnie Fieg's lifestyle empire; more polished than core streetwear, with premium retail experiences",
    "20–35 · NYC streetwear enthusiasts with higher budgets who want premium retail experiences"
),
"Aimé Leon Dore": (
    "Kith, Noah, Rowing Blazers — prep-meets-streetwear lifestyle brands",
    "Hottest brand blending prep with streetwear and Mediterranean influence; coveted New Balance collabs",
    "20–35 · Style-forward NYC men who want prep and streetwear fused with Mediterranean flair"
),
"Noah": (
    "Aimé Leon Dore, Stüssy, Supreme — socially conscious streetwear",
    "Founded by Supreme's former creative director for men who've outgrown Supreme but want that energy",
    "25–38 · Socially conscious streetwear graduates seeking preppy edge with activist values"
),
"AG Jeans": (
    "Joe's Jeans, PAIGE, 7 For All Mankind — LA premium denim",
    "Comfort-first stretch technology; premium denim that prioritizes feeling like sweatpants",
    "28–45 · Men upgrading from Levi's who want premium comfort denim without fashion attitude"
),
"Joe's Jeans": (
    "AG Jeans, PAIGE, DL1961 — LA premium denim brands",
    "Solid LA denim with minimal personality; competent construction without strong brand identity",
    "28–42 · Denim upgraders looking for quality without committing to a fashion-forward identity"
),
"7 For All Mankind": (
    "AG Jeans, Joe's Jeans, PAIGE — the original premium denim pioneers",
    "Created the $200+ jeans category; legacy brand that proved denim could be a premium product",
    "28–45 · Premium denim loyalists and men who discovered the brand during its peak influence"
),
"DL1961": (
    "AG Jeans, PAIGE, Citizens of Humanity — sustainable premium denim",
    "Strongest sustainability credentials in premium denim through proprietary eco-conscious manufacturing",
    "25–40 · Eco-conscious premium denim buyers who want quality stretch without environmental guilt"
),
"PAIGE": (
    "AG Jeans, 7 For All Mankind, Joe's Jeans — LA premium stretch denim",
    "Transcend fabric line delivers the most comfortable premium denim; jeans that don't feel like jeans",
    "25–42 · Comfort-obsessed men who want premium denim that feels like wearing nothing"
),
"Madewell": (
    "J.Crew, Everlane, Gap — clean casual basics with a denim foundation",
    "Originally women's brand with a surprisingly strong men's expansion; clean J.Crew alternative",
    "22–35 · Men who find J.Crew too preppy and want cleaner, less-branded American basics"
),
"Lululemon": (
    "Vuori, Rhone, Nike athleisure — premium athleisure and performance wear",
    "ABC pants genuinely bridge gym and office; pioneered the athleisure-to-work crossover category",
    "25–45 · Fitness-focused professionals who want gym-to-office versatility in premium fabrics"
),
"Vuori": (
    "Lululemon, Faherty, Rhone — California premium athleisure",
    "More beach-town casual than Lululemon's corporate athlete; authentic SoCal weekend energy",
    "25–40 · California-lifestyle men who want comfortable athleisure without corporate gym vibes"
),
"Rhone": (
    "Lululemon, Vuori, Ministry of Supply — performance-meets-office athleisure",
    "Most office-appropriate athleisure; Commuter pants bridge the gym-to-office gap most convincingly",
    "28–42 · Professional men who want performance fabrics that look like proper office trousers"
),
"Outdoor Voices": (
    "Vuori, Lululemon, Alo Yoga — lifestyle athleisure brands",
    "Playful, colorful 'Doing Things' philosophy; less intense than competitors, more fun and approachable",
    "22–35 · Recreational exercisers who work out for enjoyment, not competition"
),
"Tracksmith": (
    "On Running, Satisfy, Janji — running-focused performance brands",
    "Heritage prep aesthetic applied to serious running gear; Ivy League track team energy",
    "25–45 · Serious runners who care about style and heritage as much as performance"
),
"Alo Yoga": (
    "Lululemon, Vuori, Nike athleisure — yoga-to-street premium activewear",
    "Yoga-luxe positioning expanding into menswear; cleaner minimalist aesthetic than Lululemon",
    "22–38 · Yoga practitioners and wellness-culture men who want activewear as lifestyle wear"
),
"On Running": (
    "Nike, Hoka, New Balance — running performance shoes crossing into lifestyle",
    "Swiss CloudTec sole technology and clinical design; the anti-Nike for people who find Nike too common",
    "25–45 · Design-conscious runners and urban professionals wanting athletic shoes without mass-market feel"
),
"TravisMathew": (
    "Peter Millar, Lululemon, Johnnie-O — golf-to-lifestyle casual performance",
    "Golf-to-bar crossover; performance fabrics that transition from course to casual dining seamlessly",
    "28–50 · Golfers and country club members who want gear that works on the course and after"
),
"Arc'teryx": (
    "Patagonia, The North Face, Moncler — premium outdoor-to-urban technical wear",
    "Alpine-grade technical construction; Gore-Tex shells became urban fashion status symbols",
    "25–45 · Outdoor enthusiasts and urban status seekers; Veilance line reaches Tier 4 luxury"
),
"Lacoste": (
    "Ralph Lauren Polo, Fred Perry, Tommy Hilfiger — heritage polo and sport brands",
    "Invented the polo shirt; L.12.12 is the original and arguably finest polo ever made",
    "25–50 · Classic sportswear enthusiasts who value French sporting heritage and the croc logo"
),
"G-Star RAW": (
    "Diesel, Levi's Premium, True Religion — denim brands with fashion attitude",
    "Industrial-design approach to denim; more experimental cuts and constructions than Levi's",
    "22–38 · Denim enthusiasts who find standard jeans boring and want architectural construction"
),
"The North Face": (
    "Patagonia, Columbia, Arc'teryx — outdoor performance turned lifestyle",
    "The Nuptse puffer jacket is iconic streetwear; strongest crossover from outdoor to urban fashion",
    "18–40 · Urban fashion enthusiasts and outdoor users; the puffer is a universal cold-weather staple"
),
"Rodd & Gunn": (
    "Barbour, Brooks Brothers, Peter Millar — refined casual with heritage sensibility",
    "New Zealand origin gives unique Southern Hemisphere perspective; a hidden gem outside Australia/NZ",
    "30–55 · Well-traveled men who want refined casual from beyond the usual American/European brands"
),
"Guess": (
    "Calvin Klein, Tommy Hilfiger, DKNY — 90s logo-driven brands living on nostalgia",
    "Triangle logo carries strong 90s nostalgia; brand recognition exceeds current product relevance",
    "20–35 · Nostalgia-driven or logo-conscious shoppers in markets where the brand still carries cachet"
),
"Michael Kors": (
    "Calvin Klein, Tommy Hilfiger, Coach — accessible luxury with logo-driven identity",
    "Women's handbag dominance; men's line is a clear afterthought without independent identity",
    "25–40 · Brand-name-conscious shoppers attracted by the fashion house name, not the men's product"
),
"Levi's Premium": (
    "Nudie Jeans, APC denim, Rag & Bone denim — elevated heritage denim",
    "Same heritage as Levi's mainline but with better fabrics, Japanese selvedge, and Premium Made & Crafted",
    "25–45 · Denim enthusiasts upgrading from mainline Levi's who want heritage credibility with better materials"
),
"True Religion": (
    "7 For All Mankind, Ed Hardy, Affliction — peak-2000s flashy denim brands",
    "Horseshoe stitching defined mid-2000s premium denim; that era ended and the brand didn't evolve",
    "25–40 · Loyalists from its peak era who haven't moved on to contemporary denim brands"
),
"Thursday Boots": (
    "Red Wing, Wolverine 1000 Mile, Allen Edmonds — quality leather boots at accessible prices",
    "Best value in heritage-style leather boots through DTC model; expanding from footwear into jackets",
    "24–40 · Value-conscious boot buyers who want heritage leather quality without Red Wing prices"
),

# ═══ TIER 3 ═══
"Theory": (
    "Reiss, Vince, Club Monaco — clean smart casual for professionals",
    "Best work-to-dinner versatility in Tier 3; Irving OCBD and Zaine pants are category benchmarks",
    "28–45 · Urban professionals with $80K+ income who want polished, minimal workwear"
),
"Reiss": (
    "Theory, Massimo Dutti, Sandro — European smart casual with tailoring DNA",
    "British tailoring heritage in a contemporary brand; blazers and overcoats have genuine construction quality",
    "26–42 · London and NYC professionals who want sharp tailoring translated into modern casual"
),
"Todd Snyder": (
    "Billy Reid, J.Crew Heritage, Ralph Lauren — American menswear with personality",
    "Best personality-to-quality balance in Tier 3; Italian fabrics in an accessible American framework",
    "28–50 · Style-aware American men with $80K+ income who want craft with character"
),
"APC": (
    "COS, Norse Projects, Acne Studios — minimalist fashion with cult following",
    "Parisian minimalism distilled to essence; Petit Standard raw denim has genuine cult status",
    "22–38 · Creative professionals and minimalists who want French cool without logos"
),
"COS": (
    "Massimo Dutti, APC, Filippa K — elevated minimalist basics",
    "Best value proposition in Tier 3; delivers premium minimalist quality at near-Tier-2 prices",
    "24–40 · Design-conscious minimalists who want architectural fashion at smart prices"
),
"Club Monaco": (
    "J.Crew, Banana Republic, Theory — polished American smart casual",
    "What J.Crew should have evolved into; clean layering pieces with better quality and less prep",
    "25–40 · Upgrading J.Crew customers who want cleaner, more contemporary smart casual"
),
"AllSaints": (
    "John Varvatos, The Kooples, Rag & Bone — edgy/rock-influenced fashion",
    "Best leather jackets under $500; rock-and-roll DNA is the most authentic in the category",
    "22–38 · Style-forward men who want edgy, rock-influenced fashion without full designer prices"
),
"Vince": (
    "Theory, COS, Brunello Cucinelli aesthetic — California luxury basics",
    "Buttery-soft materials in minimal designs; nails luxury basics better than any brand at this price",
    "28–50 · High-income Californians and minimalists who want the absolute best tees and cashmere"
),
"Sandro": (
    "APC, AMI Paris, The Kooples — French fashion-forward smart casual",
    "French slim cuts with Parisian edge at a more accessible price than Saint Laurent or Dior",
    "24–36 · Fashion-aware young professionals who want French cool on a non-designer budget"
),
"NN07": (
    "Norse Projects, Filippa K, COS — Scandinavian minimalist menswear",
    "Most underrated brand in menswear; consistently great quality, fit, and pricing with zero marketing",
    "25–40 · In-the-know minimalists who discover brands through quality, not advertising"
),
"Norse Projects": (
    "NN07, Our Legacy, Carhartt WIP — Scandinavian minimalism with streetwear influence",
    "The Nunk jacket is a modern classic; perfect balance of minimal design and streetwear credibility",
    "22–38 · Nordic-minimalism enthusiasts and streetwear-adjacent dressers who value clean construction"
),
"Filippa K": (
    "COS, NN07, Jil Sander aesthetic — polished Scandinavian minimalism",
    "Swedish polish and effortless modernity; underappreciated outside Scandinavia for suiting and outerwear",
    "25–45 · Scandinavian-design enthusiasts and professionals who want clean suiting alternatives"
),
"AMI Paris": (
    "Sandro, APC, Acne Studios — French fashion-casual with personality",
    "Ami de Coeur heart logo adds playful personality to Parisian minimalism without being obnoxious",
    "22–35 · Creative professionals who want Parisian style with more warmth and personality"
),
"Our Legacy": (
    "Acne Studios, Norse Projects, Lemaire — fashion-forward Scandinavian brands",
    "Most creatively ambitious in Tier 3; unique textures and boundary-pushing silhouettes",
    "22–35 · Fashion-forward men who use clothing for creative self-expression"
),
"John Varvatos": (
    "AllSaints, The Kooples, Diesel Black Gold — rock-meets-tailoring aesthetic",
    "Dark romantic aesthetic and excellent boots; the fashion-rock crossover done most authentically",
    "28–45 · Rock-and-roll lifestyle enthusiasts who want that aesthetic in well-made clothing"
),
"Rag & Bone": (
    "APC, AllSaints, Theory — NYC downtown-cool fashion",
    "Brooklyn cool with genuine quality construction; effortless NYC aesthetic across all categories",
    "25–40 · NYC creative professionals who want downtown edge with reliable quality"
),
"Frame": (
    "APC denim, Rag & Bone, PAIGE — premium fashion denim",
    "LA-meets-Paris denim with European minimalist sensibility; among the best premium jeans available",
    "25–40 · Premium denim enthusiasts who want European polish applied to California denim"
),
"The Kooples": (
    "AllSaints, Sandro, John Varvatos — French rock-and-roll fashion",
    "French-accented rock-and-roll tailoring; more explicitly Parisian than AllSaints or Varvatos",
    "24–36 · Fashion-forward men drawn to rock-influenced style with French tailoring finesse"
),
"Helmut Lang": (
    "Jil Sander, APC, Acne Studios — minimalist fashion with art-world credibility",
    "Defined 90s minimalism; stark, urban, stripped-back aesthetic with genuine fashion-history significance",
    "24–38 · Art-world-adjacent professionals and 90s-minimalism devotees"
),
"Alex Mill": (
    "J.Crew, Club Monaco, Buck Mason — elevated clean American casual",
    "Exactly what J.Crew should have become; unfussy American basics with quietly better quality",
    "25–40 · J.Crew graduates and minimalist-leaning Americans who want simple, well-made casual"
),
"Billy Reid": (
    "Todd Snyder, Faherty, Ralph Lauren — American heritage with designer sensibility",
    "Bond Peacoat won GQ's Best New Designer; Southern charm and heritage craft with modern design",
    "28–50 · Southern-style-aware men who want heritage Americana with genuine designer ambition"
),
"Sunspel": (
    "John Smedley, James Perse, Vince — heritage luxury basics",
    "British heritage since 1860; possibly the best tees, polos, and underwear in existence. Bond wore it.",
    "28–50 · Basics perfectionist and quality obsessives who invest in the finest foundational pieces"
),

# ═══ TIER 4 ═══
"Officine Générale": (
    "Margaret Howell, Lemaire, Brunello Cucinelli aesthetic — refined quiet-luxury casual",
    "French relaxed tailoring with fabrics that genuinely punch above their price; top of contemporary",
    "30–55 · $150K+ income · Design connoisseurs who want the finest everyday clothing without logos"
),
"Margaret Howell": (
    "Officine Générale, Sunspel elevated, Jil Sander — refined understated luxury",
    "British connoisseur's brand; most refined basics you'll touch, known only to those who seek it out",
    "35–60 · $120K+ income · Quiet-luxury connoisseurs who wear the finest without telling anyone"
),
"Barena Venezia": (
    "Boglioli, Officine Générale, Brunello Cucinelli casual — deconstructed Italian tailoring",
    "Tactile differentiation: touch one jacket and the hand-feel immediately justifies the price",
    "30–55 · $120K+ income · Italian-craft devotees who understand tailoring and fabric quality"
),
"Acne Studios": (
    "Our Legacy, APC, Lemaire — Scandinavian fashion-forward brands",
    "Sets trends others follow two seasons later; the face logo is iconic without being gaudy",
    "22–40 · $80K+ income · Fashion-forward professionals who want trend-setting Swedish design"
),
"Lemaire": (
    "Officine Générale, Jil Sander, The Row — intellectual minimalist fashion",
    "Draped silhouettes and muted earth tones for people who think deeply about how fabric falls",
    "28–50 · $100K+ income · Architects, gallery owners, and intellectual creatives"
),
"Isabel Marant": (
    "Zadig & Voltaire, IRO, AllSaints elevated — French bohemian luxury",
    "French bohemian rock-and-roll with premium materials; effortless cool at a genuinely premium level",
    "25–45 · $100K+ income · Creatives and musicians who want bohemian luxury with French pedigree"
),
"Herno": (
    "Moncler, Canada Goose, Moorer — premium technical outerwear",
    "Italian outerwear engineering since 1948; remarkably thin yet warm lightweight down is unmatched",
    "35–60 · $120K+ income · Travelers and professionals who want the finest outerwear engineering"
),
"Stone Island": (
    "Moncler, CP Company, Arc'teryx Veilance — technical luxury sportswear",
    "Experimental fabric treatments (garment dyeing, resin coating) and the iconic compass badge",
    "20–40 · $80K+ income · Cult-following enthusiasts who collect experimental fabrics and the badge"
),
"Canali": (
    "Corneliani, Zegna, Hugo Boss elevated — Italian luxury suiting",
    "Less flashy than Zegna, more accessible than Brioni; beautiful Italian suits without the logo flex",
    "35–60 · $120K+ income · Corporate executives who want exceptional suiting without designer theatrics"
),
"Corneliani": (
    "Canali, Zegna, Boglioli — Italian luxury suiting and tailoring",
    "Expert wrinkle-resistant construction; the frequent-traveler's suit that arrives sharp after a flight",
    "35–60 · $120K+ income · Traveling executives who need luxury suiting that performs on the road"
),
"Moncler": (
    "Canada Goose, Herno, Stone Island — luxury outerwear with fashion credibility",
    "THE luxury puffer jacket brand; iconic silhouette with Genius collaborations bridging fashion and function",
    "25–50 · $100K+ income · Status-conscious buyers and fashion enthusiasts who want the definitive puffer"
),
"Canada Goose": (
    "Moncler, Moose Knuckles, Arc'teryx — premium cold-weather outerwear",
    "Arctic-grade engineering for genuine extreme cold; original purpose was expedition, not fashion",
    "25–50 · $80K+ income · Cold-climate residents and status-seekers, though ubiquity diluted exclusivity"
),
"Luca Faloni": (
    "Brunello Cucinelli aesthetic, Loro Piana basics, Suitsupply quality — Italian luxury DTC basics",
    "Exceptional Italian mill fabrics (Loro Piana cashmere, Zegna Baruffa wool) at DTC pricing, no middlemen",
    "30–50 · $100K+ income · Value-conscious luxury seekers who want top Italian fabrics without full luxury markup"
),

# ═══ TIER 5 ═══
"Brunello Cucinelli": (
    "Loro Piana, Zegna, Kiton — ultra-quiet Italian luxury competing on materials",
    "Zero logos, extraordinary cashmere; the king of quiet luxury, defines the stealth-wealth category",
    "40–65 · $250K+ income · C-suite executives and ultra-high-net-worth individuals who detest visible branding"
),
"Zegna": (
    "Brunello Cucinelli, Canali, Tom Ford — Italian luxury suiting and menswear",
    "Supplies fabric to other luxury houses; vertical integration from sheep to suit is unmatched",
    "35–60 · $200K+ income · Senior executives and luxury suiting connoisseurs"
),
"Tom Ford": (
    "Brioni, Zegna, Gucci — power-dressing luxury with glamour",
    "Maximum polish and confidence; James Bond's tailor in the Daniel Craig era. Designed to dominate a room.",
    "30–55 · $200K+ income · Power players who want their clothing to project authority and glamour"
),
"Loro Piana": (
    "Brunello Cucinelli, Kiton, Hermès accessories — ultimate quiet luxury",
    "Finest fabrics on earth (vicuña, baby cashmere); zero logos, staggering prices justified by materials alone",
    "40–65 · $300K+ income · Ultra-high-net-worth individuals who want the absolute finest without any logo"
),
"Giorgio Armani": (
    "Tom Ford, Zegna, Ralph Lauren Purple Label — luxury menswear establishment",
    "Invented the deconstructed relaxed suit in the 1980s and permanently changed how men dress globally",
    "35–60 · $150K+ income · Sophisticated men who want timeless Italian elegance with Armani's specific vision"
),
"Dolce & Gabbana": (
    "Versace, Gucci, Balmain — maximalist Italian luxury brands",
    "Mediterranean sensuality and unapologetic maximalism; the polar opposite of quiet luxury, by design",
    "25–45 · $100K+ income · Status-conscious men who want bold Italian luxury that's impossible to miss"
),
"Ferragamo": (
    "Gucci, Tod's, Bottega Veneta — Italian luxury leather goods and accessories",
    "Exceptional shoes and leather goods; the Gancini buckle loafer is an icon of Italian craftsmanship",
    "35–60 · $150K+ income · Classic luxury consumers who value Italian leather craft and heritage"
),
"Bottega Veneta": (
    "Hermès, Loro Piana, Brunello Cucinelli — quiet luxury with distinctive craft",
    "The intrecciato leather weave IS the logo; zero visible branding, craft is the status signal",
    "28–50 · $150K+ income · Quiet-luxury devotees who want their taste, not a logo, to signal status"
),
"Gucci": (
    "Louis Vuitton, Versace, Dolce & Gabbana — logo-driven luxury status brands",
    "Most recognizable luxury logo on earth; the interlocking G is universal status signaling",
    "22–45 · $80K+ income · Status-conscious consumers across all ages who want instantly recognizable luxury"
),
"Versace": (
    "Dolce & Gabbana, Gucci, Balmain — bold maximalist luxury",
    "Medusa head and baroque prints are unapologetically loud, sexy, over-the-top; antithesis of subtlety",
    "22–40 · $80K+ income · Men who want luxury that makes a loud, unambiguous statement"
),
"Valentino": (
    "Dior, Givenchy, Ferragamo — refined Italian luxury with romantic heritage",
    "Bold reds and sophisticated tailoring; more refined than Versace, more romantic than Prada",
    "28–50 · $150K+ income · Luxury consumers who want romance and elegance without maximalist excess"
),
"Amiri": (
    "Saint Laurent, Fear of God, Chrome Hearts — luxury streetwear with rock influence",
    "LA luxury distressed denim and rock-inspired details; where Sunset Strip meets Rodeo Drive",
    "22–38 · $100K+ income · LA-adjacent style-setters who want luxury with deliberate rock-and-roll edge"
),
"Saint Laurent": (
    "Celine, Dior, Prada — French fashion houses with strong creative direction",
    "Rock-and-roll high fashion with sharp silhouettes; Hedi Slimane's DNA defines the brand's edge",
    "24–42 · $120K+ income · Creative professionals and musicians who want French luxury with rock attitude"
),
"Prada": (
    "Miu Miu, Bottega Veneta, Jil Sander — intellectual luxury fashion",
    "Fashion as art and intellectual provocation; the triangle logo is iconic. The thinking person's luxury.",
    "25–50 · $120K+ income · Intellectually minded luxury consumers who see fashion as cultural commentary"
),
"Dries Van Noten": (
    "Comme des Garçons, Marni, Etro — artistic luxury fashion with prints and texture",
    "Rich prints and artistic sensibility; treats dressing as creative self-expression, not status",
    "28–55 · $120K+ income · Art-world-adjacent professionals who see fashion as a creative medium"
),
"Hermès": (
    "Loro Piana, Brunello Cucinelli, Louis Vuitton heritage — apex luxury craftsmanship",
    "Multi-year waitlists for Birkin bags; handmade by artisans who train for years. Ultimate heritage luxury.",
    "35–65 · $300K+ income · Ultra-high-net-worth individuals at the absolute apex of luxury consumption"
),
"Dior": (
    "Saint Laurent, Givenchy, Louis Vuitton — French luxury houses with fashion-forward direction",
    "Dior Homme under Hedi Slimane reinvented men's silhouettes; Saddle bag became a men's icon",
    "25–50 · $150K+ income · Fashion-forward luxury consumers who want French haute couture heritage"
),
"Givenchy": (
    "Dior, Valentino, Balenciaga — French luxury with streetwear-era influence",
    "Founded luxury casual (Audrey Hepburn's favorite); evolved to blend sharp tailoring with urban edge",
    "24–40 · $100K+ income · Luxury consumers who want French fashion heritage with contemporary street influence"
),
"Balenciaga": (
    "Vetements, Off-White, Rick Owens — avant-garde luxury streetwear",
    "Most polarizing brand in fashion; oversized silhouettes and deliberately ugly-beautiful aesthetic",
    "20–35 · $80K+ income · Fashion provocateurs who wear clothing as cultural statement and don't mind controversy"
),
"Balmain": (
    "Versace, Dolce & Gabbana, Gucci — maximalist French luxury",
    "Military-inspired jackets with gold buttons and aggressive glamour; luxury that makes a loud entrance",
    "25–40 · $100K+ income · Status-seekers who want theatrical luxury with rock-and-roll opulence"
),
"Off-White": (
    "Fear of God, Palm Angels, A-Cold-Wall — luxury streetwear with fashion-art credibility",
    "Virgil Abloh's legacy: diagonal stripes and quotation marks defined 2010s luxury streetwear",
    "18–35 · $80K+ income · Streetwear-to-luxury crossover consumers and Virgil Abloh's cultural followers"
),
"Maison Margiela": (
    "Comme des Garçons, Rick Owens, Ann Demeulemeester — avant-garde deconstructionist fashion",
    "Four white stitches as only branding; deconstruction and the Tabi boot challenge fashion conventions",
    "25–45 · $120K+ income · Fashion intellectuals who want clothing that questions fashion itself"
),
"Jil Sander": (
    "The Row, Lemaire, Helmut Lang elevated — absolute minimalist luxury",
    "German minimalism at its logical extreme; zero decoration, pure fabric and line. The Queen of Less.",
    "28–50 · $120K+ income · Extreme minimalists who want luxury expressed through nothing but cut and fabric"
),
"Burberry": (
    "Gucci, Dior, Louis Vuitton — heritage luxury with global recognition",
    "Nova check and trench coat are fashion history; 1856 heritage with ongoing contemporary reinvention",
    "25–55 · $120K+ income · Heritage luxury consumers who want iconic British fashion with modern relevance"
),
"Alexander McQueen": (
    "Givenchy, Balenciaga, Valentino — dramatic high-fashion luxury",
    "Skull motifs, theatrical design, and the oversized sneaker that became ubiquitous across luxury",
    "22–40 · $100K+ income · Drama-seeking fashion consumers who want their clothing to tell a story"
),
"Thom Browne": (
    "Dior Homme, Comme des Garçons, Paul Smith — conceptual tailoring with uniform aesthetic",
    "Shrunken suits with ankle-showing crops and RWB grosgrain trim; total commitment or nothing",
    "28–45 · $150K+ income · Design-industry professionals and committed fashion aesthetes"
),
"Fear of God": (
    "Off-White, Amiri, Essentials — LA luxury streetwear",
    "Jerry Lorenzo elevated streetwear to genuine luxury; Essentials sub-line democratized the vision",
    "18–35 · $60K+ income · Streetwear enthusiasts who want luxury quality without traditional fashion codes"
),
"Rick Owens": (
    "Maison Margiela, Comme des Garçons, Ann Demeulemeester — avant-garde fashion as ideology",
    "Dystopian, architectural fashion that exists in its own universe; completely uncommercial, completely brilliant",
    "24–45 · $100K+ income · Architecture-school-adjacent creatives and avant-garde fashion devotees"
),
"Louis Vuitton": (
    "Gucci, Dior, Hermès — global luxury megabrands with massive brand recognition",
    "LV monogram is the most recognized luxury symbol globally; Pharrell's menswear direction brings fresh street energy",
    "22–55 · $100K+ income · Broad luxury consumers from first-time buyers to lifelong collectors"
),
"Fendi": (
    "Prada, Gucci, Bottega Veneta — Italian luxury fashion houses",
    "Double-F logo and Peekaboo bag are iconic; under LVMH, blends Roman craftsmanship with modern fashion",
    "25–50 · $120K+ income · Italian-luxury devotees who want heritage craft with contemporary creative direction"
),
"Brioni": (
    "Kiton, Zegna, Tom Ford — ultimate luxury suiting",
    "Handmade Roman suiting since 1945; every suit takes 220 steps. James Bond's choice before Tom Ford.",
    "40–65 · $250K+ income · C-suite executives and heads of state who want the absolute finest suit in the world"
),
"Bergdorf Goodman": (
    "Saks Fifth Avenue, Neiman Marcus, Barneys (closed) — luxury department store curation",
    "Not a brand but THE luxury retail destination; curates the finest designers under one roof on 5th Avenue",
    "35–65 · $200K+ income · A luxury shopping destination, not a clothing brand — carries Tier 4–5 brands"
),
}

# Read current file
with open("/tmp/claude-0/s/977010884701/scratchpad/brand_cosmos.html", "r") as f:
    html = f.read()

# 1. ADD NEW CSS for positioning sections
new_css = """
.dp-pop,.dp-pod,.dp-aud{margin-top:14px;padding:12px 14px;border-radius:10px;background:var(--bg2);font-size:14px;line-height:1.6}
.dp-pop .kl,.dp-pod .kl,.dp-aud .kl{font:600 10px/1 var(--fd);letter-spacing:.1em;text-transform:uppercase;color:var(--fg3);margin-bottom:5px}
.dp-pop p,.dp-pod p,.dp-aud p{color:var(--fg2)}
.dp-pod{border-left:3px solid var(--cat-c,var(--fg3))}
.dp-aud{border-left:3px solid var(--fg3);opacity:.85}
.dp-aud p{font-size:13px}
"""

# Insert new CSS before the .foot rule
html = html.replace(
    ".foot{margin-top:48px;",
    new_css.strip() + "\n\n.foot{margin-top:48px;"
)

# 2. UPDATE DATA FORMAT COMMENT
html = html.replace(
    "// [name, tier, cat, description, knownFor, star?]",
    "// [name, tier, cat, description, knownFor, pointsOfParity, pointsOfDiff, targetAudience, star?]"
)

# 3. REBUILD BRAND DATA with new fields + new brands
# Parse existing brand array
pattern = r'const B=\[\n(.*?)\n\];'
match = re.search(pattern, html, re.DOTALL)
if not match:
    raise Exception("Could not find brand data array")

old_data = match.group(1)

# Parse each brand line
brand_lines = []
for line in old_data.split('\n'):
    line = line.strip()
    if not line or line.startswith('//'):
        brand_lines.append(line)
        continue

    # Parse the array
    if line.startswith('['):
        # Remove trailing comma
        clean = line.rstrip(',')
        try:
            arr = json.loads(clean)
        except:
            brand_lines.append(line)
            continue

        name = arr[0]
        tier = arr[1]
        cat = arr[2]
        desc = arr[3]
        known = arr[4]
        star = arr[5] if len(arr) > 5 else None

        # Get Keller data
        pop, pod, aud = KELLER.get(name, ("", "", ""))

        new_arr = [name, tier, cat, desc, known, pop, pod, aud]
        if star:
            new_arr.append(star)

        brand_lines.append(json.dumps(new_arr, ensure_ascii=False) + ",")

# Add new brands at appropriate positions
# Find insertion points
new_brands = {
    "Aldo": {
        "data": ["Aldo", 1, "g",
            "Canadian footwear chain selling affordable, trend-driven shoes for men and women. Good for grabbing a pair of dress shoes or seasonal boots without overthinking it. Quality matches the price — fine for a season, don't expect more.",
            "Affordable occasion shoes — decent, not durable",
            "Steve Madden, Call It Spring, DSW house brands — affordable fashion footwear",
            "Broad range of trend-driven shoe styles at accessible prices; reliable for occasion-specific shoes",
            "20–35 · Budget-conscious shoppers needing dress shoes or trendy footwear for a specific occasion"],
        "tier": 1,
    },
    "Thursday Boots": {
        "data": ["Thursday Boots", 2, "h",
            "Direct-to-consumer leather boot brand that delivers genuinely impressive quality at $150–$200 — a price point that usually gets you garbage boots elsewhere. Captain and President lace-ups are the core. Expanding smartly into jackets and leather goods.",
            "Best-value leather boots in the market. Period.",
            "Red Wing, Wolverine 1000 Mile, Allen Edmonds — quality leather boots at accessible prices",
            "Best value in heritage-style leather boots through DTC model; expanding from footwear into jackets",
            "24–40 · Value-conscious boot buyers who want heritage leather quality without Red Wing prices"],
        "tier": 2,
    },
    "Louis Vuitton": {
        "data": ["Louis Vuitton", 5, "g",
            "The world's most valuable luxury brand. The LV monogram is universally recognized — it's the entry point to luxury for many and the perennial favorite for collectors. Under Pharrell Williams' creative direction, menswear has gained genuine streetwear energy and cultural relevance.",
            "The LV monogram — most recognized luxury symbol on earth",
            "Gucci, Dior, Hermès — global luxury megabrands with massive brand recognition",
            "LV monogram is the most recognized luxury symbol globally; Pharrell's menswear direction brings fresh street energy",
            "22–55 · $100K+ income · Broad luxury consumers from first-time buyers to lifelong collectors",
            1],
        "tier": 5,
    },
    "Fendi": {
        "data": ["Fendi", 5, "t",
            "Italian luxury house known for the double-F logo and exceptional leather goods. The Peekaboo bag is a modern icon. Under LVMH ownership, blends centuries of Roman craftsmanship with modern fashion direction and collaborations.",
            "Double-F logo and Italian leather craft",
            "Prada, Gucci, Bottega Veneta — Italian luxury fashion houses",
            "Double-F logo and Peekaboo bag are iconic; under LVMH, blends Roman craftsmanship with modern fashion",
            "25–50 · $120K+ income · Italian-luxury devotees who want heritage craft with contemporary creative direction"],
        "tier": 5,
    },
    "Brioni": {
        "data": ["Brioni", 5, "t",
            "The pinnacle of bespoke-quality ready-to-wear suiting. Each suit takes 220 hand-stitched steps by Roman artisans. James Bond wore Brioni before Tom Ford took over. If you want the absolute finest suit that exists in a retail store, this is it.",
            "220 hand-stitched steps per suit — the absolute pinnacle",
            "Kiton, Zegna, Tom Ford — ultimate luxury suiting",
            "Handmade Roman suiting since 1945; every suit takes 220 steps. James Bond's choice before Tom Ford.",
            "40–65 · $250K+ income · C-suite executives and heads of state who want the absolute finest suit in the world"],
        "tier": 5,
    },
    "Bergdorf Goodman": {
        "data": ["Bergdorf Goodman", 5, "g",
            "Not a clothing brand — it's New York's most prestigious luxury department store. The 5th Avenue flagship curates the absolute best of Tier 4 and Tier 5 brands under one roof. The men's store across the street is a destination in itself. If you want to touch and compare luxury brands in person, this is where you go.",
            "NYC's ultimate luxury retail destination — not a brand, a curator",
            "Saks Fifth Avenue, Neiman Marcus, Barneys (closed) — luxury department store curation",
            "Not a brand but THE luxury retail destination; curates the finest designers under one roof on 5th Avenue",
            "35–65 · $200K+ income · A luxury shopping destination, not a clothing brand — carries Tier 4–5 brands"],
        "tier": 5,
    },
}

# Build the new data section
# First, collect all brand entries by tier
tier_brands = {1: [], 2: [], 3: [], 4: [], 5: []}

for line in brand_lines:
    if not line or line.startswith('//'):
        continue
    if line.startswith('['):
        try:
            arr = json.loads(line.rstrip(','))
            tier_brands[arr[1]].append(line)
        except:
            pass

# Add new brands to their tiers
for name, info in new_brands.items():
    # Check if brand already exists
    exists = False
    for tier_list in tier_brands.values():
        for bl in tier_list:
            if f'"{name}"' in bl:
                exists = True
                break

    if not exists:
        entry = json.dumps(info["data"], ensure_ascii=False) + ","
        tier_brands[info["tier"]].append(entry)

# Rebuild the full data section
new_data_lines = []
for t in [1, 2, 3, 4, 5]:
    new_data_lines.append(f"// ═══ TIER {t} ═══")
    for bl in tier_brands[t]:
        new_data_lines.append(bl)
    new_data_lines.append("")

new_data = '\n'.join(new_data_lines).rstrip()

# Replace old data
html = re.sub(
    r'const B=\[\n.*?\n\];',
    'const B=[\n' + new_data + '\n];',
    html,
    flags=re.DOTALL
)

# 4. UPDATE STAR FLAG INDEX from b[5] to b[8]
html = html.replace(
    'el.innerHTML=`<span class="cd" style="background:var(--${c})"></span>${esc(b[0])}${b[5]?\'<span class="star">★</span>\':""}`;',
    'el.innerHTML=`<span class="cd" style="background:var(--${c})"></span>${esc(b[0])}${b[8]?\'<span class="star">★</span>\':""}`;'
)

# 5. UPDATE showDetail to include new sections
old_show = '''$("dc").innerHTML=`<div class="dp-cat"><span class="cd" style="background:var(--${c})"></span>${esc(cn[0])}</div><div class="dp-name">${esc(b[0])}</div><div class="dp-tier">Tier ${b[1]} · ${esc(TIERS[b[1]].price)}</div><div class="dp-desc">${esc(b[3])}</div>${b[4]?`<div class="dp-known" style="--cat-c:var(--${c})"><div class="kl">Known for</div><p>${esc(b[4])}</p></div>`:""}`;'''

new_show = '''$("dc").innerHTML=`<div class="dp-cat"><span class="cd" style="background:var(--${c})"></span>${esc(cn[0])}</div><div class="dp-name">${esc(b[0])}</div><div class="dp-tier">Tier ${b[1]} · ${esc(TIERS[b[1]].price)}</div><div class="dp-desc">${esc(b[3])}</div>${b[4]?`<div class="dp-known" style="--cat-c:var(--${c})"><div class="kl">Known for</div><p>${esc(b[4])}</p></div>`:""}${b[5]?`<div class="dp-pop"><div class="kl">Points of Parity</div><p>${esc(b[5])}</p></div>`:""}${b[6]?`<div class="dp-pod" style="--cat-c:var(--${c})"><div class="kl">Points of Differentiation</div><p>${esc(b[6])}</p></div>`:""}${b[7]?`<div class="dp-aud"><div class="kl">Target Audience</div><p>${esc(b[7])}</p></div>`:""}`;'''

html = html.replace(old_show, new_show)

# 6. UPDATE hero subtitle to reflect new count
html = html.replace(
    '<div class="kicker">160+ brands · 5 tiers · no sugarcoating</div>',
    '<div class="kicker">170+ brands · 5 tiers · no sugarcoating</div>'
)

# Write output
with open("/tmp/claude-0/s/977010884701/scratchpad/brand_cosmos.html", "w") as f:
    f.write(html)

print("Done! File updated with Keller framework data for all brands.")
print(f"File size: {len(html):,} bytes")
