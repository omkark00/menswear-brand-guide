#!/usr/bin/env python3
"""Add missing SoHo menswear brands to brand_cosmos.html."""

import re, json

# New brands: [name, tier, cat, desc, knownFor, pop, pod, audience]
NEW_BRANDS = [
    # ═══ TIER 1 ═══
    ["Converse", 1, "a",
     "Chuck Taylor is arguably the most iconic sneaker silhouette ever made. Cheap, simple, goes with everything from jeans to a suit if you're bold enough. Quality is basic canvas and rubber — they're not built to last, but at $50-$65, who cares.",
     "Chuck Taylor All-Stars — the universal sneaker",
     "Vans, Nike SB, Adidas Originals — affordable lifestyle sneakers with cultural cachet",
     "Most iconic sneaker silhouette in history; 100+ years of cultural relevance from basketball to punk to fashion runways",
     "15–45 · All incomes · Anyone who wants a simple, universally recognized sneaker that works with literally everything"],

    ["Crocs", 1, "g",
     "Polarizing foam clogs that prioritize comfort above all else. Either you get it or you don't. Post-Balenciaga collaboration, they became weirdly cool in streetwear circles. The Classic Clog is everywhere from hospitals to Coachella.",
     "Comfort-first foam clogs — love them or hate them",
     "Birkenstock, UGG, Keen — comfort-first casual footwear brands",
     "Went from universally mocked to streetwear-cool via high-fashion collabs; Jibbitz customization created a whole subculture",
     "15–40 · All incomes · Comfort-seekers and ironic fashion enthusiasts who don't care about conventional style rules"],

    ["Hollister", 1, "g",
     "Abercrombie's younger sibling targeting high schoolers and college freshmen. California surfer branding, dark stores, loud music — the whole vibe is frozen in 2008. Affordable basics that you'll outgrow stylistically before they wear out.",
     "A&F's teen-focused California surf brand",
     "American Eagle, PacSun, Zumiez — teen/young adult casual brands with lifestyle branding",
     "More aggressively youthful than A&F; the SoCal surfer fantasy for teens who've never surfed",
     "14–22 · Budget-conscious teens and college students buying into California lifestyle branding"],

    ["Skechers", 1, "a",
     "Comfort-engineered footwear that your dad probably wears. Memory foam insoles are genuinely comfortable. Zero fashion credibility among anyone under 40, but they sell billions for a reason — people who stand all day swear by them.",
     "Memory foam comfort shoes — dad-core essential",
     "New Balance 608, ASICS walking shoes, ECCO casual — comfort-first men's footwear",
     "Memory Foam technology dominance in the comfort footwear category; massive retail footprint",
     "35–65 · Middle income · Men who prioritize comfort over style, healthcare workers, people on their feet all day"],

    ["Timberland", 2, "h",
     "The 6-inch wheat boot is a cultural monument — from construction sites to hip-hop to SoHo sidewalks. Quality leather at an accessible price point. The brand has expanded into apparel and outdoor gear, but the boots are why you know the name.",
     "The 6-inch wheat boot — a cultural icon",
     "Red Wing, Dr. Martens, Thursday Boots — heritage leather boots with cultural crossover",
     "The wheat boot transcended workwear to become a hip-hop and street style icon; no other work boot achieved that cultural status",
     "18–45 · $40K–$80K income · Urban men who want a rugged boot with serious cultural credibility"],

    ["Urban Outfitters", 1, "g",
     "Curated lifestyle retailer selling a mix of their own basics and trendy third-party brands. The men's section is decent for graphic tees, casual pants, and apartment décor you'll regret. Prices are reasonable but quality is hit-or-miss.",
     "Curated lifestyle retail — clothes, home, music",
     "PacSun, ASOS, Zara — trend-forward multi-brand retailers targeting young adults",
     "Lifestyle curation beyond just clothes — the apartment aesthetic, the vinyl, the candles — it's selling a whole identity",
     "18–30 · $30K–$60K income · College students and young professionals buying into curated aesthetic living"],

    # ═══ TIER 2 ═══
    ["ASICS", 2, "a",
     "Japanese performance running brand with genuine technical credibility. Gel technology is the real deal for serious runners. The retro lifestyle models (Gel-Lyte III, Gel-Kayano 14) have become streetwear staples without the brand trying too hard.",
     "Japanese running tech — Gel technology pioneer",
     "Nike Running, New Balance, Saucony — performance running shoes with lifestyle crossover",
     "GEL cushioning technology is genuinely best-in-class for runners; retro models gained streetwear credibility organically",
     "22–40 · $50K–$100K income · Serious runners and sneaker enthusiasts who appreciate Japanese engineering over hype"],

    ["Armani Exchange", 2, "g",
     "Giorgio Armani's most accessible diffusion line. Trendy, logo-forward pieces at prices that won't destroy your wallet. It's the Armani name without the Armani quality or subtlety — but for a 25-year-old wanting designer-adjacent style, it works.",
     "Armani's accessible diffusion line",
     "BOSS, Calvin Klein, DKNY — accessible diffusion lines of major fashion houses",
     "Carries the Armani name at H&M-adjacent prices; the most affordable entry into the Armani universe",
     "20–32 · $40K–$70K income · Young professionals who want a designer name without designer prices"],

    ["Birkenstock", 2, "h",
     "German orthopedic sandals that became a fashion statement. The cork footbed is genuinely engineered for foot health. Once the domain of hippies and podiatrists, now seen on every fashion editor and tech CEO. The Boston clog is the current menswear darling.",
     "German cork-footbed sandals turned fashion staple",
     "Crocs, Dr. Martens sandals, Teva — comfort sandals with fashion crossover",
     "250-year German heritage with genuine orthopedic engineering; went from anti-fashion to high-fashion without changing the product",
     "22–50 · $60K–$120K income · Men who want comfort footwear with intellectual/design-conscious credibility"],

    ["Cole Haan", 2, "g",
     "American brand bridging dress shoes and sneaker comfort with GrandPrø technology. Nike owned them for years and the comfort influence stuck. Good for the guy who needs to look professional but walks 10 blocks to the office.",
     "Dress shoes with sneaker comfort technology",
     "Johnston & Murphy, Allen Edmonds entry-level, Ecco — comfortable professional footwear",
     "GrandPrø technology puts genuine sneaker cushioning inside dress shoe silhouettes; the commuter's dress shoe",
     "28–50 · $70K–$120K income · Office professionals who need presentable shoes they can actually walk in"],

    ["Diesel", 2, "s",
     "Italian denim brand that peaked in the early 2000s with premium washed jeans and provocative advertising. Still makes excellent denim with distinctive washes and treatments. The fashion-forward pieces can feel try-hard, but the core denim is legit.",
     "Italian premium denim with bold washes",
     "G-Star RAW, True Religion, 7 For All Mankind — premium denim with distinctive styling",
     "Pioneered the premium washed denim category; distinctive Italian design sensibility applied to denim and casual wear",
     "22–38 · $50K–$90K income · Denim enthusiasts who want something more distinctive than standard premium brands"],

    ["Dr. Martens", 2, "h",
     "British boots with air-cushioned soles and a rebellious soul. From factory workers to punks to fashion kids — the 1460 boot has been counterculture's uniform since the 60s. Break-in period is brutal, but they last for years once you survive it.",
     "British air-cushioned boots — counterculture's uniform",
     "Timberland, Red Wing, Blundstone — heritage leather boots with cultural significance",
     "The original counterculture boot; authentic connection to punk, grunge, and every subculture since the 1960s",
     "16–35 · $40K–$80K income · Creative types and subculture-adjacent dressers who want boots with genuine rebel credibility"],

    ["ECCO", 2, "g",
     "Danish footwear brand that owns its entire production chain — tanneries, factories, everything. Comfort and durability are genuinely excellent. Not fashionable in any trend-forward sense, but the quality-to-price ratio for everyday shoes is hard to beat.",
     "Danish vertically-integrated comfort footwear",
     "Cole Haan, Clarks, Rockport — comfortable everyday men's shoes with quality construction",
     "Owns its entire supply chain from cow to shoe; consistently excellent comfort engineering without fashion pretense",
     "30–60 · $60K–$100K income · Men who want durable, comfortable shoes and don't care about trend credibility"],

    ["Fjällräven", 2, "h",
     "Swedish outdoor brand best known for the Kånken backpack and G-1000 fabric. Genuine technical outdoor performance with a clean Scandinavian aesthetic that works in the city. More expensive than it looks, but the fabrics and construction are seriously durable.",
     "Swedish outdoor with the Kånken backpack",
     "Patagonia, Arc'teryx, Helly Hansen — Scandinavian/outdoor brands that cross into urban wear",
     "G-1000 fabric is genuinely innovative; Swedish heritage outdoor brand with clean urban crossover without trying to be streetwear",
     "22–40 · $60K–$100K income · Outdoor enthusiasts and urban minimalists who appreciate Scandinavian design philosophy"],

    ["Indochino", 2, "t",
     "Online made-to-measure suiting that actually delivers decent results at $400-$600. The showroom experience walks you through measurements. Not bespoke quality, but for the price of an off-the-rack suit, you get something that fits your body specifically.",
     "Online made-to-measure suits at off-the-rack prices",
     "Suitsupply, Charles Tyrwhitt, Brooks Brothers — accessible tailored menswear",
     "Made-to-measure at off-the-rack prices through a DTC model with showrooms; the entry point to custom suiting",
     "25–40 · $60K–$100K income · Young professionals buying their first properly-fitted suit who can't afford true bespoke"],

    ["Mack Weldon", 2, "m",
     "Men's basics brand built on the premise that your underwear, socks, and undershirts should actually be good. Silver-infused antimicrobial fabrics. The subscription model hooks you. Quality is genuine — these are the best everyday basics most guys will own.",
     "Premium men's basics — underwear and undershirts done right",
     "Calvin Klein underwear, Tommy John, Pair of Thieves — elevated men's basics and underwear",
     "Silver-infused antimicrobial technology in everyday basics; solved the 'why do all my undershirts suck' problem",
     "25–45 · $60K–$120K income · Men who finally realized spending $30 on underwear that actually works is worth it"],

    ["New Balance", 2, "a",
     "Boston-based athletic brand that makes some of its best shoes in the USA and UK — a rarity. The 990 series went from running shoe to dad shoe to fashion icon. Currently the hottest sneaker brand in fashion circles, somehow without trying.",
     "Made-in-USA running shoes turned fashion icons",
     "Nike, ASICS, Adidas — major athletic brands with lifestyle crossover",
     "Some models still manufactured in USA/UK; went from anti-fashion dad shoe to the most fashion-credible sneaker brand without changing its identity",
     "20–50 · $50K–$120K income · Everyone from actual runners to fashion editors to guys who just want comfortable, well-made sneakers"],

    ["Rains", 2, "m",
     "Danish brand that made rainwear cool. Clean Scandinavian lines, waterproof everything, and that signature rubberized fabric. The backpacks are everywhere. Simple concept executed perfectly — why did it take so long for someone to make rain jackets look this good?",
     "Danish waterproof outerwear with Scandinavian minimalism",
     "Stutterheim, Arc'teryx Veilance, Save the Duck — minimalist waterproof outerwear",
     "Made waterproof outerwear genuinely stylish; signature matte rubber aesthetic is instantly recognizable",
     "22–38 · $50K–$100K income · Urban minimalists who want to look good in the rain without wearing a garbage bag"],

    ["Save the Duck", 2, "g",
     "Italian outerwear brand that uses zero animal products — no down, no fur, no leather. The puffer jackets use recycled synthetic insulation that genuinely performs. For the guy who wants a warm jacket without the ethical baggage of Canada Goose.",
     "Italian animal-free puffer jackets",
     "Canada Goose, Patagonia, The North Face — performance outerwear with values-driven positioning",
     "100% animal-free outerwear with genuine Italian design; PLUMTECH insulation as a credible down alternative",
     "24–40 · $60K–$100K income · Environmentally-conscious consumers who want stylish outerwear without animal products"],

    ["UGG", 2, "g",
     "Australian sheepskin boots that became a global phenomenon. The Classic Boot is primarily a women's item, but the men's slippers and casual boots are legitimately comfortable. Neumel chukka is the men's entry point that doesn't scream 'UGG'.",
     "Sheepskin comfort footwear — the Neumel for men",
     "Birkenstock, Crocs, Sorel — comfort-first casual footwear",
     "Sheepskin comfort is genuinely unmatched; Neumel chukka created a men's category the brand never originally targeted",
     "22–40 · $50K–$90K income · Men who want insanely comfortable casual shoes and have gotten over the brand's feminine reputation"],

    ["Veja", 2, "a",
     "French sustainable sneaker brand that uses Brazilian organic cotton, wild rubber from the Amazon, and pays fair wages. The V-10 and Campo are clean, minimal designs. Fashion crowd loves them. Sustainability isn't marketing — it's genuinely core to their model.",
     "French sustainable sneakers — ethics built in",
     "Common Projects, Koio, Thousand Fell — clean minimal sneakers with sustainability focus",
     "Transparency-first supply chain with organic materials and fair trade; proved sustainable sneakers can be fashionable, not just virtuous",
     "22–38 · $60K–$120K income · Design-conscious consumers who want clean sneakers with genuine ethical production"],

    # ═══ TIER 3 ═══
    ["ATM", 3, "m",
     "Anthony Thomas Melillo's elevated basics line. Perfect-weight cotton tees, modal-blend joggers, and cashmere that doesn't feel like overkill. The kind of brand where you spend $95 on a t-shirt and then understand why people spend $95 on t-shirts.",
     "Elevated basics — the $95 t-shirt that makes sense",
     "James Perse, Sunspel, John Elliott — premium basics brands that charge serious money for simple garments",
     "Perfect-weight cotton fabrics that justify luxury pricing on basics; minimalism executed with obsessive material focus",
     "28–45 · $80K–$150K income · Men who've tried expensive basics and understand why fabric weight and drape matter"],

    ["BAPE", 3, "s",
     "Japanese streetwear pioneer with the shark hoodie and ABC camo that defined 2000s hype culture. Nigo created a blueprint every streetwear brand still follows. Quality has been inconsistent since his departure, but the cultural impact is undeniable.",
     "Japanese streetwear — shark hoodies and ABC camo",
     "Supreme, Palace, Stüssy — foundational streetwear brands with collector culture",
     "Pioneered the streetwear hype model — limited drops, camo patterns, and the shark hoodie became a streetwear Rosetta Stone",
     "18–35 · $50K–$100K income · Streetwear enthusiasts and collectors drawn to Japanese street culture and hype-driven releases"],

    ["Boggi Milano", 3, "t",
     "Italian menswear brand doing smart-casual and tailoring at prices below Canali and Zegna. The SoHo store is well-curated. Good travel suits in performance fabrics. Not exciting, but solid Italian craftsmanship for the office-to-dinner guy.",
     "Accessible Italian smart-casual tailoring",
     "Suitsupply, Massimo Dutti, Charles Tyrwhitt — accessible tailored menswear with European sensibility",
     "Italian-made quality at prices well below traditional Italian luxury houses; strong in performance travel suiting",
     "30–50 · $80K–$150K income · Business travelers and office professionals who want Italian tailoring without the Canali price tag"],

    ["Coach", 3, "g",
     "American heritage brand that rebuilt itself from outlet-mall purgatory into a credible fashion house. The men's line — leather jackets, bags, shoes — is genuinely well-made. Under Stuart Vevers, the brand found a modern identity without abandoning its leather goods DNA.",
     "American leather goods heritage, rebuilt for modern fashion",
     "Michael Kors, Kate Spade (Tapestry brands), Furla — accessible luxury leather goods and fashion",
     "Authentic American leather goods heritage dating to 1941; successfully pivoted from outlet-mall overexposure to fashion credibility under Stuart Vevers",
     "24–40 · $60K–$120K income · Men who want quality leather goods and outerwear from a brand with genuine American heritage"],

    ["Falconeri", 3, "m",
     "Italian knitwear specialist from the Calzedonia group. Cashmere sweaters at prices that undercut Brunello Cucinelli by 70%. The quality is genuinely excellent — these are real Italian-made knits, not fast-fashion cashmere. Best-kept secret in affordable luxury.",
     "Italian cashmere at a fraction of Cucinelli prices",
     "Luca Faloni, Massimo Dutti, Uniqlo cashmere — cashmere knitwear at accessible prices",
     "Delivers genuine Italian-made cashmere quality at 70% less than Brunello Cucinelli; backed by the scale of the Calzedonia group",
     "28–50 · $70K–$130K income · Men who want real Italian cashmere but think paying $1,000+ for a sweater is insane"],

    ["IRO", 3, "g",
     "French contemporary brand with a Parisian rock-and-roll edge. Leather jackets, distressed tees, and slim-cut everything. The men's line is smaller than women's but captures that effortless French cool-kid energy. Best pieces are the leathers and knits.",
     "French rock-and-roll contemporary fashion",
     "AllSaints, The Kooples, Zadig & Voltaire — European contemporary with rock-influenced edge",
     "Authentic Parisian rock-chic aesthetic; leather jackets that look lived-in from day one without ironic distressing",
     "25–40 · $70K–$130K income · Men drawn to French rock-influenced style who want something edgier than COS but more refined than AllSaints"],

    ["James Perse", 3, "m",
     "LA-based brand that charges $60-$100 for a t-shirt and somehow makes it feel reasonable. Supima cotton, garment-dyed, perfectly relaxed fits. The epitome of expensive-casual — you look like you just rolled out of bed in Malibu, but your shirt cost more than dinner.",
     "LA luxury basics — the Malibu-casual lifestyle",
     "ATM, Sunspel, Vince — premium basics brands with elevated fabrics and relaxed fits",
     "Supima cotton garment-dyed basics that define LA luxury-casual; the uniform of people who look effortlessly expensive",
     "28–50 · $100K–$200K income · LA/coastal types and minimalists who want the best version of simple clothes"],

    ["Ksubi", 3, "s",
     "Australian denim brand with a punk attitude and distinctive cross logo. Premium distressed jeans, graphic tees, and leather pieces. Big in hip-hop and skate circles. The denim washes are genuinely excellent — they know how to destroy jeans artfully.",
     "Australian punk denim — artful destruction",
     "Amiri, R13, Purple Brand — premium distressed denim with streetwear credibility",
     "Artful denim destruction elevated to luxury pricing; authentic skate/punk roots with hip-hop crossover",
     "20–35 · $60K–$100K income · Streetwear-influenced guys who want premium distressed denim with genuine subcultural credibility"],

    ["Mackage", 3, "g",
     "Canadian luxury outerwear brand making leather jackets and down coats with high-end materials and clean, urban silhouettes. Less logo-heavy than Canada Goose, more refined than Moose Knuckles. The leather jackets are the standout — genuine lambskin at attainable luxury prices.",
     "Canadian luxury outerwear with clean urban lines",
     "Canada Goose, Moose Knuckles, Rudsak — Canadian luxury outerwear brands",
     "Cleaner, more fashion-forward silhouettes than Canada Goose; lambskin leather jackets at prices below designer houses",
     "25–45 · $80K–$150K income · Urban professionals who want luxury outerwear that's more refined than Canada Goose's explorer aesthetic"],

    ["Moose Knuckles", 3, "g",
     "Canadian luxury outerwear with a rebellious edge and a lot of real fur trim. Bolder, louder designs than Canada Goose with the gold knuckle-duster logo. Quality is excellent — genuine down, coyote fur ruffs, premium fabrics. Not subtle, and that's the point.",
     "Bold Canadian luxury outerwear — the loud alternative to Canada Goose",
     "Canada Goose, Mackage, Nobis — premium Canadian down outerwear",
     "The maximalist counterpoint to Canada Goose's understated style; gold knuckle-duster logo and bold designs for people who want their parka noticed",
     "22–40 · $80K–$150K income · Men who want premium Canadian outerwear but find Canada Goose too safe and ubiquitous"],

    ["Proper Cloth", 3, "t",
     "Online custom shirt maker that delivers genuinely good made-to-measure dress shirts. You build your collar, cuff, fabric, and fit online. After the first order dials in your measurements, the results are remarkably consistent. Best value in custom shirting.",
     "Online made-to-measure dress shirts that actually fit",
     "Charles Tyrwhitt, Ledbury, Ratio Clothing — custom or semi-custom men's dress shirts",
     "Best-in-class online measurement system for custom shirts; broad fabric library with Italian and Japanese mills",
     "28–50 · $80K–$150K income · Office professionals tired of off-the-rack shirts that never fit right in the collar or sleeves"],

    ["Salomon", 3, "a",
     "French trail running brand that became a fashion darling. The XT-6 is on every street style photographer's radar. Technical performance is legitimate — real trail runners use these. The fashion crowd discovered what hikers already knew: these shoes are insanely well-engineered.",
     "French trail runners turned fashion-week staples",
     "Arc'teryx, Hoka, On Running — technical performance brands with high-fashion crossover",
     "Genuine trail running credibility adopted wholesale by fashion; the XT-6 achieved Venn-diagram status between gorpcore and high fashion",
     "22–40 · $60K–$120K income · Men at the intersection of outdoor performance and fashion who want technical shoes with street credibility"],

    ["Schott NYC", 3, "h",
     "The original American leather jacket maker — they literally invented the motorcycle jacket in 1928. The Perfecto is the template every other moto jacket copies. Made in the USA, hand-cut leather, brass hardware. If you buy one leather jacket in your life, it should probably be a Schott.",
     "Invented the motorcycle jacket. Literally.",
     "AllSaints, John Varvatos, Belstaff — leather jacket-centric heritage brands",
     "Invented the motorcycle jacket in 1928; still made in the USA with the same construction; the Perfecto IS the template",
     "22–50 · $60K–$120K income · Men who want the original American leather jacket from the brand that invented the category"],

    ["Snow Peak", 3, "h",
     "Japanese outdoor brand with meticulous craftsmanship and minimalist design. Titanium cookware, beautifully engineered tents, and apparel that works on a mountain or in Tribeca. Everything feels over-engineered in the best way. Very cultish following.",
     "Japanese outdoor — meticulous engineering meets minimalist design",
     "Fjällräven, Arc'teryx Veilance, Goldwin — premium outdoor brands with clean urban crossover",
     "Japanese attention to material and construction applied to outdoor gear; titanium and minimalism as design philosophy, not marketing",
     "28–45 · $80K–$150K income · Design-obsessed outdoor enthusiasts who appreciate Japanese craftsmanship and understated functionality"],

    ["Vilebrequin", 3, "g",
     "French luxury swimwear brand since 1971. The printed swim trunks are recognizable from across the pool deck — sea turtles, octopi, tropical everything. For the guy who takes his beach game seriously. Quality is excellent, designs are unapologetically fun.",
     "French luxury swim trunks — the St-Tropez essential",
     "Orlebar Brown, Onia, Frescobol Carioca — luxury men's swimwear brands",
     "50+ years defining luxury swimwear with signature prints; the brand people associate with Côte d'Azur pool culture",
     "28–55 · $100K–$200K income · Men who vacation at places where people notice your swim trunks and you want them to"],

    ["Zadig & Voltaire", 3, "g",
     "French contemporary brand with a rock-and-roll-meets-Parisian-cool identity. Cashmere sweaters with skull motifs, distressed leather, and a generally effortless attitude. The men's line is solid for leather jackets and knitwear. Very Parisian 'I woke up like this' energy.",
     "French rock-chic cashmere and leather",
     "The Kooples, AllSaints, IRO — European contemporary with rock/bohemian influences",
     "Skull-motif cashmere and French rock-bohemian identity; makes expensive clothes look deliberately casual",
     "24–40 · $70K–$130K income · Men who want Parisian cool-kid energy with rock influences — cashmere skulls and lived-in leather"],

    # ═══ TIER 4 ═══
    ["Etro", 4, "t",
     "Italian luxury house known for paisley prints and bold patterns since 1968. When everyone else plays it safe with navy and grey, Etro is the maximalist counter-argument. The fabrics are exquisite. For men with the confidence to wear pattern-on-pattern and own it.",
     "Italian paisley and bold prints — maximalist luxury",
     "Missoni, Paul Smith, Dolce & Gabbana — pattern-forward Italian/European luxury",
     "Paisley as brand identity since 1968; the maximalist alternative in a landscape of minimalist luxury; exquisite Italian fabrics",
     "35–60 · $120K+ income · Confident dressers who embrace bold prints and want Italian luxury that isn't safe, grey, or boring"],

    ["Golden Goose", 4, "s",
     "Italian luxury sneaker brand that sells pre-distressed sneakers for $500+. The 'lived-in' aesthetic is divisive — you're paying luxury prices for shoes that look beat up on purpose. But the construction is genuinely excellent, and the brand has become a status symbol in its own right.",
     "Pre-distressed luxury sneakers — $500 to look worn-in",
     "Common Projects, Maison Margiela GATs, Axel Arigato — luxury fashion sneakers",
     "Made pre-distressed luxury sneakers an entire category; each pair is intentionally unique with hand-applied wear marks",
     "22–40 · $80K–$150K income · Fashion-forward consumers willing to pay luxury prices for sneakers that look deliberately imperfect"],

    ["Kenzo", 4, "s",
     "LVMH-owned brand revitalized by Nigo (of BAPE fame) with streetwear energy and bold graphics. The tiger motif is iconic. Bridges high fashion and street culture more successfully than most. Under Nigo, the brand found a coherent identity mixing Japanese and Parisian DNA.",
     "LVMH streetwear — the tiger, Nigo's vision",
     "Off-White, Palm Angels, Ami Paris — designer streetwear bridges between luxury and street culture",
     "Bridging Japanese streetwear and Parisian haute couture under Nigo; the tiger motif is one of fashion's most recognizable symbols",
     "22–38 · $80K–$150K income · Streetwear-aware men who want designer pieces with graphic energy and genuine cultural credibility"],

    ["Paul Smith", 4, "t",
     "British designer who made men's tailoring fun. The signature multi-colored stripe lining inside an otherwise conservative suit is Paul Smith in a nutshell — classic with a wink. Suits, shoes, and accessories are excellent. For the guy who wants to be interesting without being loud.",
     "British tailoring with a playful twist — the stripe lining",
     "Ted Baker, Etro, Hugo Boss premium — tailored menswear with personality and distinctive details",
     "Classic British tailoring with hidden details and playful touches; the multi-stripe lining became menswear's most famous hidden signature",
     "30–55 · $100K–$200K income · Professional men who want excellent tailoring with subtle personality — conservative on the outside, interesting underneath"],

    ["R13", 4, "s",
     "New York-based brand doing luxury grunge and punk-influenced denim. Shredded jeans, oversized flannels, and motorcycle boots at prices that would make Kurt Cobain spin. The denim construction is excellent despite — or because of — the deliberate destruction.",
     "Luxury punk denim — grunge at designer prices",
     "Amiri, Ksubi, Saint Laurent — luxury distressed denim and rock-influenced fashion",
     "Elevated American grunge to true luxury; each piece of destruction is deliberate, not random, with premium fabrics underneath",
     "22–38 · $80K–$150K income · Fashion-conscious men who want punk and grunge aesthetics executed with luxury materials and construction"],

    ["Y-3", 4, "s",
     "Yohji Yamamoto's collaboration with Adidas — avant-garde Japanese design meets athletic performance. Black-on-black everything, oversized silhouettes, and sneakers that look like they're from 2040. The Qasa was a landmark sneaker design.",
     "Yohji Yamamoto × Adidas — avant-garde athletic",
     "Rick Owens x Adidas, Sacai x Nike, Prada x Adidas — high-fashion athletic collaborations",
     "The longest-running fashion-sport collaboration in history; Yohji's avant-garde vision applied to sportswear created a permanent category",
     "22–40 · $80K–$150K income · Fashion-forward men who want athletic wear filtered through avant-garde Japanese design sensibility"],

    # ═══ TIER 5 ═══
    ["Loewe", 5, "m",
     "Spanish luxury house under LVMH, creative directed by Jonathan Anderson into one of fashion's most interesting brands. The Puzzle bag is iconic. Menswear is intellectual, craftsmanship-focused, and avoids logo-shouting. For people who think Gucci is too loud and Hermès is too conservative.",
     "Spanish luxury — intellectual craftsmanship, the Puzzle bag",
     "Bottega Veneta, Jil Sander, Loro Piana — quiet luxury brands prioritizing craft over logos",
     "Intellectual luxury under Jonathan Anderson; craft-first identity with the most innovative bag designs in luxury (Puzzle, Flamenco)",
     "28–50 · $150K+ income · Design-conscious consumers who want luxury that's cerebral and craft-focused, not logo-driven"],
]

# ──────────── Build ────────────
INPUT  = "brand_cosmos.html"
OUTPUT = "brand_cosmos.html"

with open(INPUT) as f:
    html = f.read()

# Find brands array end
marker = "];\n"
arr_start = html.find("const B=[")
arr_end   = html.find(marker, arr_start) + len(marker)

# Build new brand entries
lines = []
for b in NEW_BRANDS:
    name, tier, cat, desc, known, pop, pod, aud = b[0], b[1], b[2], b[3], b[4], b[5], b[6], b[7]
    star = ""  # none of these are star brands
    # Escape for JS
    def esc(s):
        return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    entry = f'["{esc(name)}", {tier}, "{cat}", "{esc(desc)}", "{esc(known)}", "{esc(pop)}", "{esc(pod)}", "{esc(aud)}"]'
    lines.append(entry)

# Insert before the closing ];
insert_text = ",\n".join(lines)
insert_point = html.rfind("]", arr_start, arr_end - 1)  # find the last ] before ];

# Actually let's find the last brand entry and append after it
# Find the position just before the ];
bracket_pos = arr_end - len(marker)  # position of the ]
# Insert before the ]
new_html = html[:bracket_pos] + ",\n// ═══ SOHO ADDITIONS ═══\n" + insert_text + "\n" + html[bracket_pos:]

# Update hero count
import re
old_count_match = re.search(r'(\d+)\+\s*brands', new_html)
if old_count_match:
    # Count total brands
    section = new_html[new_html.find("const B=["):new_html.find("];", new_html.find("const B=["))]
    section_clean = re.sub(r'//[^\n]*', '', section)
    total = len(re.findall(r'\["[^"]+",\s*\d', section_clean))
    new_count = str((total // 10) * 10)  # round down to nearest 10
    new_html = re.sub(r'(\d+)\+\s*brands', f'{new_count}+ brands', new_html, count=1)
    print(f"Brand count: {total}, hero text: {new_count}+ brands")

with open(OUTPUT, 'w') as f:
    f.write(new_html)

print(f"Output: {len(new_html)} bytes")
print(f"Added {len(NEW_BRANDS)} new brands")
