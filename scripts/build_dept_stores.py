#!/usr/bin/env python3
"""Add missing department store men's brands to the brand explorer."""
import re, sys

HTML = "brand_cosmos.html"

# New brands: [name, tier, category, desc, knownFor, pop, pod, targetAudience, star?]
# Categories: m=Minimalist, h=Heritage, s=Street/Tech, t=Tailored, a=Athletic, g=General
NEW_BRANDS = [
    # ═══ TIER 1 ═══
    ["Lucky Brand", 1, "g",
     "California-born denim brand that built its identity on vintage-washed jeans with a laid-back American vibe. Expanded into full casualwear but never shook its roots — if you want lived-in denim without thinking too hard, Lucky is there.",
     "Vintage-washed denim with that already-broken-in feel",
     "Affordable casual denim alongside Gap, Levi's, and American Eagle",
     "That California vintage aesthetic — washed-out, sun-faded, effortlessly worn — at a price point where you don't baby your jeans",
     "Men 25-45 who want comfortable, unpretentious American casualwear; budget $30-$80 per piece"],

    ["Vans", 1, "s",
     "Skate culture's original footwear brand, born in 1966 in Anaheim. The Old Skool and Authentic are as iconic as Converse Chuck Taylors. Their apparel line leans heavy into skate and street graphics — this is lifestyle brand dressing, not fashion.",
     "The Old Skool side-stripe sneaker — a streetwear staple for decades",
     "Casual street sneakers and apparel competing with Converse, DC, Element at the entry level",
     "Authenticity in skate culture — not borrowing skate aesthetic, but being the source of it since the '60s",
     "Teens to 30-somethings in skate, surf, and street culture; budget $25-$80 per piece"],

    ["Chubbies", 1, "g",
     "The brand that made 5.5-inch inseam shorts a personality trait. Started as a weekend-warrior shorts company and expanded into swim and casual basics. If you think cargo shorts are a war crime and believe thighs should be free, Chubbies is your tribe.",
     "Short-inseam shorts with loud prints and weekend-party energy",
     "Casual men's shorts alongside Bonobos, Patagonia Baggies, and J.Crew at the fun end of the spectrum",
     "Built an entire brand identity around showing leg — the anti-cargo-short movement with humor baked into every product name",
     "Men 22-35 who treat weekends seriously and want shorts that say 'I'm fun'; budget $40-$70 per piece"],

    # ═══ TIER 2 ═══
    ["Alpha Industries", 2, "h",
     "The original military outerwear company — they literally supplied the U.S. military with flight jackets before selling to civilians. The MA-1 bomber jacket is their icon, and it's been adopted by everyone from punk kids to fashion editors. No other brand owns 'bomber jacket' the way Alpha does.",
     "The MA-1 bomber jacket — the definitive flight jacket silhouette",
     "Heritage outerwear competing with Schott NYC, Barbour, and Carhartt for Americana authenticity",
     "Actual military provenance — these aren't military-inspired, they're the real thing gone civilian, which gives them credibility no fashion brand can replicate",
     "Men 20-40 who want military heritage outerwear with street credibility; budget $100-$250 per piece"],

    ["Ben Sherman", 2, "h",
     "British brand born in the 1960s mod scene — button-down Oxford shirts and slim-cut suiting that defined a generation of British youth culture. Lost some edge going mainstream but still delivers clean, mod-influenced casualwear at a reasonable price.",
     "The Oxford button-down shirt with mod heritage — crisp, slim, British",
     "Smart-casual British menswear alongside Fred Perry, Ted Baker, and Reiss at the accessible end",
     "That specific 1960s mod DNA — the brand was literally there when mods were riding Vespas and listening to The Who",
     "Men 25-45 who appreciate British style heritage without paying Burberry prices; budget $50-$150 per piece"],

    ["Cuts", 2, "m",
     "Premium basics brand that charges $60-$70 for a T-shirt and somehow makes you feel it's worth it. Their PYCA fabric is genuinely excellent — wrinkle-free, moisture-wicking, holds its shape. This is the brand for guys who want to look put-together in a T-shirt without trying.",
     "The Curve Hem crew neck tee — the $68 T-shirt that actually earns its price",
     "Premium basics competing with Buck Mason, Vuori, and Rhone in the 'elevated essentials' space",
     "PYCA proprietary fabric that genuinely performs — wrinkle-resistant, four-way stretch, holds shape wash after wash — making the premium basics promise feel real instead of just marketing",
     "Men 25-40 who live in basics but want them to look and feel premium; income $75K+; budget $50-$80 per piece"],

    ["Hoka", 2, "a",
     "The chunky-soled running shoe brand that went from niche ultramarathon gear to fashion-adjacent streetwear staple. Their maximalist cushioning was mocked until everyone realized their feet stopped hurting. Now seen as much on SoHo sidewalks as on trails.",
     "Maximalist cushioned running shoes — the Clifton and Bondi models are everywhere",
     "Performance athletic footwear competing with Nike, New Balance, ASICS, and On Running in the premium running space",
     "Pioneered the maximalist cushion category when everyone else was going minimal — turned 'ugly' chunky soles into a design advantage that's now industry-standard",
     "Active men 25-50 who prioritize comfort and performance; runners and 'athleisure as lifestyle' adopters; budget $130-$200 per pair"],

    ["Mizzen+Main", 2, "t",
     "Performance dress shirts that look like traditional cotton but are actually moisture-wicking, wrinkle-free athletic fabric. Founded by a guy who was tired of sweating through dress shirts. If you need to look sharp from morning meetings to evening drinks without changing, this is your brand.",
     "Performance fabric dress shirts that look traditional but feel athletic",
     "Performance dress shirts competing with UNTUCKit, Charles Tyrwhitt, and Proper Cloth for the modern office",
     "Genuinely solved the 'I sweat through my dress shirt by 2pm' problem — their Leeward shirt is the gateway drug to never wearing cotton dress shirts again",
     "Professional men 28-50 who wear dress shirts regularly and hate ironing; travelers; budget $100-$150 per shirt"],

    ["Outerknown", 2, "h",
     "Kelly Slater's sustainable menswear brand — surf culture meets environmental responsibility. Everything is made from recycled or organic materials, and they're transparent about their supply chain. Looks like a California surf brand, acts like a sustainability nonprofit.",
     "The Blanket Shirt — a heavyweight flannel that became a cult favorite",
     "Sustainable casual menswear competing with Patagonia, Faherty, and Marine Layer in the 'responsible California lifestyle' space",
     "Founded by the greatest surfer ever (Kelly Slater) with actual sustainability commitments — not greenwashing but certified Fair Trade and recycled materials throughout",
     "Environmentally conscious men 25-45 with outdoorsy California lifestyle; budget $60-$200 per piece"],

    ["Reigning Champ", 2, "a",
     "Canadian brand that makes the best heavyweight fleece and sweatshirts in the game. No logos, no graphics — just impeccably constructed athletic basics in premium fabrics. They supply blank garments to other luxury brands, which tells you everything about their quality.",
     "Heavyweight midweight terry and fleece — the gold standard for premium sweats",
     "Premium athletic basics competing with Nike premium, Champion Reverse Weave, and John Elliott at the quality-obsessed end",
     "Made-in-Canada construction with Japanese and North American fabrics — they're the OEM supplier that brands like Wings+Horns and others use as their base, which is the ultimate quality endorsement",
     "Men 25-40 who want the best-made sweats and athletic basics money can buy without logos; budget $80-$160 per piece"],

    ["Fair Harbor", 2, "a",
     "Sustainable swim and activewear brand that makes trunks from recycled plastic bottles. Started as a beach brand and expanded into performance basics. The shorts have a liner, dry fast, and you can go from ocean to bar without changing — which is basically the entire brand pitch.",
     "Recycled-material swim trunks with built-in liner — beach to bar in one pair",
     "Sustainable swim and casual competing with Chubbies, Vuori, and Patagonia in the 'do-everything shorts' space",
     "11 recycled plastic bottles per pair of shorts — sustainability isn't the afterthought, it's the product, with swim-to-street versatility that actually works",
     "Active, environmentally conscious men 22-38 in coastal or warm-weather areas; budget $50-$90 per piece"],

    # ═══ TIER 3 ═══
    ["Emporio Armani", 3, "t",
     "Giorgio Armani's contemporary line — younger, more accessible, but still unmistakably Armani. The eagle logo is a status symbol in many markets. Think of it as Armani with the volume turned up slightly — more fashion-forward, less boardroom, but still Italian-tailored and polished.",
     "The eagle logo and Italian-tailored contemporary menswear at accessible luxury prices",
     "Contemporary designer competing with BOSS, Versace, and Diesel at the branded luxury-casual level",
     "Carries the Armani name and Italian tailoring DNA at roughly half the price of mainline Giorgio — the 'entry to Armani' that doesn't feel like a compromise",
     "Fashion-conscious men 25-40 who want designer credibility without mainline prices; income $80K-$150K; budget $150-$400 per piece"],

    ["Orlebar Brown", 3, "h",
     "British luxury swim brand that invented the tailored swim short — the kind you can wear to a beach club lunch without looking like you just came from a pool party. Founded after the founder watched James Bond step out of the ocean looking sharp. That's literally the brand story.",
     "The Bulldog swim trunk — the tailored swim short that started the category",
     "Luxury resort and swim competing with Vilebrequin, Loro Piana beachwear, and Ralph Lauren swim",
     "Invented the 'swim short as proper menswear' category — these are tailored garments that happen to be waterproof, with flat-front construction and proper fabric that blurs the line between poolside and restaurant",
     "Affluent men 30-55 who vacation at resorts and want swimwear that doesn't scream 'beach bum'; budget $150-$350 per piece"],

    ["Palm Angels", 3, "s",
     "Italian luxury streetwear brand founded by a photographer who documented LA skate culture. It's what happens when Milan fashion house sensibility meets Venice Beach skate park energy — tracksuit sets with designer price tags, logo tees that cost as much as a weekend trip.",
     "Logo tracksuits and graphic tees where Italian luxury meets skate culture",
     "Luxury streetwear competing with Off-White, BAPE, and Fear of God at the fashion-meets-street intersection",
     "An Italian art-director perspective on LA skate culture — it's not American streetwear, it's an Italian fashion insider's romanticism of it, which creates something neither industry makes alone",
     "Hype-conscious men 18-35 who mix luxury and street; income $60K+ or prioritize fashion spending; budget $200-$600 per piece"],

    ["Parajumpers", 3, "h",
     "Italian-designed premium outerwear brand inspired by the Alaska 210th Rescue Squadron parachute jumpers. Serious technical outerwear that looks fashion-forward — real down, real fur trim, military-grade construction. Think Canada Goose energy with Italian design sensibility.",
     "Technical down jackets with military-rescue heritage and Italian design",
     "Premium outerwear competing with Canada Goose, Moncler, and Moose Knuckles for cold-weather dominance",
     "Marries actual military parachute-rescue heritage with Italian fashion design — the technical specs are real (not decorative), and the silhouettes are distinctly European rather than North American",
     "Men 25-45 in cold climates who want premium outerwear with European styling; budget $400-$1200 per jacket"],

    ["Purple Brand", 3, "s",
     "Premium denim brand out of Montreal that's become a streetwear-denim hybrid darling. Known for aggressive washes, distressing, and bold details that make regular jeans look boring. If your style vocabulary includes words like 'stacked' and 'waxed,' you already know Purple.",
     "Heavily distressed and artfully washed premium denim with street credibility",
     "Premium street-denim competing with Amiri, Ksubi, and PRPS in the 'denim as statement' category",
     "Takes denim distressing to an art form — where others do subtle fading, Purple does full-on paint splatter, heavy stacking, and wax coatings that make each pair look like it survived something",
     "Street-fashion-forward men 18-35 who treat jeans as the focal point of an outfit; budget $200-$350 per pair"],

    ["Rowing Blazers", 3, "h",
     "Prep school heritage brand with a wink — founded by a national rowing champion who wanted to bring back blazers, rugby stripes, and collegiate style without the stuffiness. It's what happens when prep meets irony: croquet mallets on a sweatshirt, but make it cool.",
     "Collegiate rugby shirts and blazers — prep revival with a sense of humor",
     "New-prep competing with Ralph Lauren Polo, J.Crew, and Noah for the 'classic American style with personality' market",
     "Authentic athletic heritage (the founder actually rowed competitively) combined with self-aware humor about preppy culture — it's prep that's in on the joke rather than unaware of it",
     "Style-conscious men 22-40 who grew up around prep culture and want to wear it with irony and fun; budget $80-$300 per piece"],

    ["RRL", 3, "h",
     "Ralph Lauren's most personal line — named after his ranch in Colorado, Double RL is vintage Americana obsession made manifest. Selvedge denim, leather goods, Western shirts, all with the patina and detail of actual vintage finds. This is Ralph Lauren without the polo player logo.",
     "Vintage-inspired selvedge denim, Western wear, and workwear with obsessive detailing",
     "Premium heritage Americana competing with Filson, Levi's Vintage Clothing, and visvim for the 'authentic American workwear' collector",
     "Ralph Lauren's personal passion project with no compromise on authenticity — real selvedge denim, actual vintage hardware sourcing, and hand-distressing that takes months — it's what Ralph Lauren would wear on his ranch",
     "Americana enthusiasts and vintage collectors, men 30-55, who value craftsmanship over logos; budget $150-$500 per piece"],

    ["Citizens of Humanity", 3, "m",
     "Premium denim brand from the founder of 7 For All Mankind (he started this after selling that). Positioned as the quieter, more refined premium denim — less flash than Amiri, less workwear than RRL, just really well-made jeans with clean silhouettes and sustainable practices.",
     "Refined premium denim with clean silhouettes and sustainable production",
     "Premium denim competing with AG, PAIGE, and Frame in the 'sophisticated everyday denim' category",
     "Founded by the godfather of premium denim (Jerome Dahan) with a focus on sustainability and craftsmanship over trend — the grown-up version of premium jeans",
     "Men 28-50 who want excellent jeans without logos or statement distressing; income $80K+; budget $180-$300 per pair"],

    ["Belstaff", 3, "h",
     "British heritage brand founded in 1924, famous for waxed cotton and leather motorcycle jackets. David Beckham wore them. Steve McQueen wore them. If you want a jacket that looks like it's been on a cross-country motorcycle trip through the English countryside, Belstaff invented that look.",
     "Waxed cotton and leather moto jackets — British heritage outerwear since 1924",
     "Heritage outerwear competing with Barbour, Schott NYC, and Filson for 'vintage adventure' credibility",
     "Over a century of actual motorcycle and expedition heritage — from aviators in the 1920s to Che Guevara's jacket — with waxed cotton construction that Barbour competes with but Belstaff pioneered",
     "Adventure-minded men 30-55 who value heritage craftsmanship and rugged British style; budget $200-$600 per piece"],

    # ═══ TIER 4 ═══
    ["Boglioli", 4, "t",
     "Italian tailoring house from Gambara that specializes in deconstructed, unlined blazers and suits. If you've ever wondered what it feels like to wear a blazer that weighs nothing, Boglioli answered that question. Their K-Jacket is the gold standard for unstructured tailoring.",
     "The K-Jacket — the unstructured, unlined blazer that redefined Italian casual tailoring",
     "Luxury Italian tailoring competing with Canali, Boggi Milano, and Lardini in the unstructured suiting space",
     "Pioneered the garment-dyed, unstructured blazer that Italian men wear like a second skin — their construction technique removes all the stiffness of traditional suiting while keeping the shape",
     "Professional men 35-60 who want Italian tailoring that doesn't feel like armor; income $150K+; budget $500-$1200 per piece"],

    ["Bode", 4, "h",
     "Emily Adams Bode's one-of-a-kind menswear label that turns antique textiles — quilts, tablecloths, grain sacks — into clothing. Every piece is essentially a wearable art object with provenance. Won the CFDA Emerging Designer award. This is fashion as storytelling, not fashion as product.",
     "One-of-a-kind garments made from antique and repurposed textiles",
     "Artisan designer menswear in the same conversation as Visvim, Greg Lauren, and Kapital for craft-forward clothing",
     "Literally no two pieces are identical — made from actual antique fabrics with documented provenance, turning clothing into wearable history that cannot be mass-produced",
     "Creative-class men 28-50 who see clothing as art and self-expression; collectors; income $120K+; budget $300-$900 per piece"],

    ["Drake's", 4, "t",
     "British accessories and clothing brand that's become the uniform of the well-dressed internet. Started with handmade ties and pocket squares in London, expanded into a full menswear line that's essentially what a British gentleman would wear if he were also cool. #menswear personified.",
     "Handmade ties, pocket squares, and smart-casual British menswear",
     "British smart-casual competing with Paul Smith, Margaret Howell, and Sunspel for the 'effortless English style' market",
     "Artisan production values in a world of mass manufacturing — ties hand-tipped in East London, jackets made in small Italian factories — with a specific aesthetic that defined 'internet menswear' culture",
     "Sartorially engaged men 30-55 who follow menswear media and value craft; income $120K+; budget $100-$600 per piece"],

    ["Eleventy", 4, "t",
     "Milanese brand that occupies the sweet spot between casual and formal Italian dressing. Everything feels like it was designed for a man who has an important lunch but also might take a walk through a cobblestone village after. Soft tailoring, luxury knits, earth tones.",
     "Soft Italian tailoring and luxury knitwear — the Milan lunch wardrobe",
     "Italian smart-casual competing with Brunello Cucinelli, Boglioli, and Canali at the dressed-down luxury end",
     "Nails the specific Italian talent of making tailored clothing feel casual — where most brands are either 'casual trying to look dressy' or 'dressy trying to look casual,' Eleventy starts in the middle",
     "Professional men 35-60 who live in that Italian smart-casual zone; income $150K+; budget $300-$800 per piece"],

    ["Jacquemus", 4, "m",
     "Simon Porte Jacquemus's French fashion house — originally women's-focused but the menswear line has become a force. Known for sun-drenched Mediterranean aesthetics, bold proportions, and that unmistakable French cool that makes simple pieces feel like a vacation in Provence.",
     "Mediterranean-inspired French fashion with bold proportions and sunny minimalism",
     "Fashion-forward designer competing with AMI, Lemaire, and Sandro at the accessible French fashion end",
     "A singular Mediterranean-meets-French vision — wheat fields, lavender, oversized silhouettes, miniature bags — that creates a complete aspirational world rather than just making clothes",
     "Fashion-forward men 22-40 who follow runway trends and want wearable French cool; budget $200-$600 per piece"],

    ["Rhude", 4, "s",
     "LA-based luxury streetwear by Rhuigi Villaseñor that blends Filipino heritage, motorsport aesthetics, and Hollywood flash. The bandana print became iconic. This is streetwear that sits in the same room as Amiri but with more personal storytelling and cultural specificity.",
     "The Rhude bandana print and motorsport-meets-luxury-streetwear aesthetic",
     "Luxury streetwear competing with Amiri, Fear of God, and Palm Angels for the 'LA luxury street' crown",
     "Deeply personal cultural storytelling — Rhuigi's Filipino-American immigrant experience woven into luxury fabrics and motorsport references — giving streetwear emotional depth beyond hype cycles",
     "Hype-aware men 20-35 in streetwear culture who want luxury pieces with cultural narrative; income $80K+; budget $300-$800 per piece"],

    ["Sacai", 4, "s",
     "Chitose Abe's Japanese label built on hybridization — taking two garments and merging them into one. A trench coat that's also a bomber. A sweater that's also a shirt. Everything feels like two ideas colliding in the best way. The Nike Sacai sneaker collab put them on the global map.",
     "Hybrid garments and the Nike x Sacai sneaker collaboration",
     "Japanese avant-garde fashion competing with Comme des Garçons, Undercover, and Junya Watanabe for conceptual menswear",
     "The hybridization concept — literally deconstructing two garments and reconstructing them as one — creating pieces that are intellectually interesting but actually wearable, unlike most avant-garde fashion",
     "Fashion-literate men 25-45 who appreciate conceptual design that's still wearable; sneaker enthusiasts; budget $300-$1000 per piece"],

    ["MooRER", 4, "h",
     "Italian luxury outerwear house from Verona — if Moncler is the flashy luxury down jacket, MooRER is the understated one your Italian banker wears. Premium goose down, cashmere-blend fabrics, and tailored silhouettes that work over a suit. Under the radar but not under-engineered.",
     "Understated Italian luxury down jackets with tailored silhouettes",
     "Luxury outerwear competing with Herno, Moncler, and Moose Knuckles for high-end winter jackets",
     "Takes the quiet luxury approach to premium outerwear — no flashy logos, no camp collaborations, just impeccable Italian construction with goose down and fabrics like cashmere and silk blends",
     "Affluent professional men 35-60 who want luxury outerwear that doesn't announce itself; income $200K+; budget $800-$2000 per piece"],

    # ═══ TIER 5 ═══
    ["Comme des Garçons", 5, "m",
     "Rei Kawakubo's revolutionary Japanese fashion house that's been challenging every Western fashion convention since 1969. CDG doesn't follow trends — it ignores them entirely and creates something the fashion world spends years catching up to. The PLAY heart logo is everywhere, but mainline CDG is something else entirely.",
     "Deconstructed, avant-garde fashion and the iconic PLAY heart logo",
     "Japanese avant-garde luxury competing with Yohji Yamamoto, Rick Owens, and Maison Margiela for conceptual fashion",
     "The original fashion disruptor — Kawakubo's 1981 Paris debut literally made critics question what clothing could be, and 40+ years later CDG still refuses to make 'normal' clothes while somehow remaining commercially viable through brilliant brand architecture (PLAY, Shirt, Homme Plus)",
     "Creative-class men 25-55 who view fashion as cultural expression; collectors; income $100K+ or prioritize fashion; budget $300-$2000+ per piece"],

    ["Isaia", 5, "t",
     "Neapolitan tailoring house that's been making suits in Naples since 1920. If you think Italian suits should feel like you're wearing a cardigan, Isaia agrees. Known for their coral-branch logo, vibrant linings, and construction so soft you forget you're wearing a structured garment.",
     "Ultra-soft Neapolitan tailoring with the coral-branch logo — suits that feel like knitwear",
     "Ultra-luxury tailoring competing with Kiton, Brioni, and Zegna for the 'best Italian suit' title",
     "Neapolitan construction taken to its softest extreme — lighter shoulder padding, hand-stitched everything, fabrics that drape rather than hold, with playful pattern mixing and bold linings that say 'I know the rules well enough to break them'",
     "Affluent professionals and sartorial enthusiasts 35-65; income $250K+; budget $2000-$5000+ per suit"],

    ["Lanvin", 5, "t",
     "The oldest continuously operating French fashion house, founded in 1889. Under various creative directors it's oscillated between classic French elegance and streetwear-influenced modernism. The curb sneaker became a cult item. Lanvin is what happens when over a century of French fashion DNA meets contemporary culture.",
     "The Curb sneaker and 135+ years of French haute couture heritage",
     "French luxury house competing with Givenchy, Dior, and Saint Laurent for Parisian luxury menswear",
     "The longest-running French fashion house brings a depth of heritage that even other luxury brands can't match — 135+ years of continuous operation means Lanvin IS French fashion history, not just a participant in it",
     "Affluent fashion-conscious men 30-55 who appreciate French fashion heritage; income $200K+; budget $500-$3000+ per piece"],

    ["Kiton", 5, "t",
     "If you asked 'what's the most expensive suit in the room,' the answer is often Kiton. Neapolitan tailoring taken to the absolute extreme — 25 hours of handwork per suit, fabrics woven exclusively for them, and a philosophy that each garment should be the best ever made. This is where tailoring becomes obsession.",
     "The world's most meticulously handcrafted suits — 25 hours of handwork per garment",
     "Ultra-luxury Neapolitan tailoring competing with Brioni and Isaia at the absolute summit of menswear",
     "Pushes handcraftsmanship to its absolute limit — their own fabric mill, their own tailoring school, 50 craftspeople touching each suit — making Kiton not just expensive but genuinely the most labor-intensive menswear on earth",
     "Ultra-affluent men 40-70 who want the absolute best in tailoring; income $500K+; budget $5000-$10000+ per suit"],
]

with open(HTML, "r") as f:
    html = f.read()

# Find the brand data array end
# Pattern: last entry before ]; which closes const B=[...]
insert_marker = "];\n"
# Find the position of the closing of the B array
# We need to find "const B=[" then match to its closing "];"

# Find where const B= starts
b_start = html.index("const B=[")
# Find the matching ]; by counting brackets
depth = 0
pos = html.index("[", b_start)
for i in range(pos, len(html)):
    if html[i] == '[':
        depth += 1
    elif html[i] == ']':
        depth -= 1
        if depth == 0:
            b_end = i  # position of the closing ]
            break

# Build new brand entries
new_entries = []
for b in NEW_BRANDS:
    name, tier, cat, desc, known, pop, pod, aud = b[0], b[1], b[2], b[3], b[4], b[5], b[6], b[7]
    # Escape quotes in strings
    name_e = name.replace('"', '\\"')
    desc_e = desc.replace('"', '\\"')
    known_e = known.replace('"', '\\"')
    pop_e = pop.replace('"', '\\"')
    pod_e = pod.replace('"', '\\"')
    aud_e = aud.replace('"', '\\"')
    entry = f'["{name_e}",{tier},"{cat}","{desc_e}","{known_e}","{pop_e}","{pod_e}","{aud_e}"]'
    new_entries.append(entry)

# Insert before the closing ] of the B array
insert_text = ",\n" + ",\n".join(new_entries)
html = html[:b_end] + insert_text + html[b_end:]

# Update hero count
html = re.sub(r'200\+ brands', f'{209 + len(NEW_BRANDS)}+ brands', html)

# Update tier counts in comments if they exist
# Count new brands per tier
tier_counts = {}
for b in NEW_BRANDS:
    t = b[1]
    tier_counts[t] = tier_counts.get(t, 0) + 1

print(f"Adding {len(NEW_BRANDS)} new brands")
print(f"New tier breakdown: {tier_counts}")
print(f"New total: {209 + len(NEW_BRANDS)}")

with open(HTML, "w") as f:
    f.write(html)

print("Done! HTML updated successfully.")
