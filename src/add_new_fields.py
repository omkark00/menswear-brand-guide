#!/usr/bin/env python3
"""Add price_anchor, who_wears, entry_point to all 1,127 brands."""

import json, re, sys

# ── Manual overrides: (guide_id, brand_name) → (price_anchor, who_wears, entry_point)
# For winter/knitwear dupes, use (guide_id, brand_name, cat_id)

O = {
# ═══════════════════════════════════════════
# CLOTHING (249 brands)
# ═══════════════════════════════════════════
# Tier 1
("clothing","Zara"):("Linen blazer · $70","College students and trend-conscious 20-somethings","Linen-blend blazer"),
("clothing","H&M"):("Slim-fit chinos · $25","Budget-conscious students and young professionals","Slim-fit chinos"),
("clothing","ASOS"):("Skinny suit · $120","UK-influenced trend followers shopping online","ASOS Design skinny suit"),
("clothing","Shein"):("Graphic tee · $8","Gen Z bargain hunters who want volume","Trending graphic tee"),
("clothing","Forever 21"):("Bomber jacket · $30","Mall teens and fast-fashion impulse buyers","Bomber jacket"),
("clothing","Primark"):("5-pack tees · $15","European budget shoppers who buy in bulk","5-pack crew-neck tees"),
("clothing","Uniqlo"):("Supima cotton tee · $15","Minimalists who want quiet quality at mass-market prices","Supima cotton crew-neck tee"),
("clothing","Gap"):("Classic khakis · $50","Suburban dads and casual American dressers","Classic khakis"),
("clothing","Old Navy"):("Everyday polo · $20","Value-driven families shopping for basics","Built-In Flex chinos"),
("clothing","Target Goodfellow"):("Henley shirt · $18","Target regulars who want decent basics cheap","Henley shirt"),
("clothing","Amazon Essentials"):("Crewneck tee 5-pack · $22","Convenience buyers who don't want to think about basics","Crewneck tee multipack"),
("clothing","Kirkland Signature"):("Pima cotton tee · $15","Costco members who know the value hack","Pima cotton tee 3-pack"),
("clothing","Carhartt"):("Detroit jacket · $100","Tradespeople who actually need durability","Detroit jacket"),
("clothing","Dickies"):("874 work pant · $25","Skaters, tradespeople, and workwear-as-fashion adopters","874 Original work pant"),
("clothing","Wrangler"):("Cowboy Cut jeans · $30","Rural America and Western lifestyle wearers","Cowboy Cut Original Fit jeans"),
("clothing","Columbia"):("Silver Ridge shirt · $45","Weekend hikers and outdoor-adjacent suburbanites","Silver Ridge utility shirt"),
("clothing","American Eagle"):("Flex jeans · $40","High schoolers and college freshmen","AirFlex slim jeans"),
("clothing","Abercrombie & Fitch"):("Linen-blend pant · $60","20-somethings rediscovering A&F's adult rebrand","Linen-blend pull-on pant"),
("clothing","Express"):("Slim stretch suit · $200","Young professionals buying their first interview suit","Slim-fit stretch cotton suit"),
("clothing","PacSun"):("Oversized hoodie · $40","California-influenced skate/surf teens","Fear of God Essentials collab hoodie"),
("clothing","Levi's"):("501 Original jeans · $70","Everyone — the universal American denim brand","501 Original Fit jeans"),
("clothing","Nike"):("Tech Fleece joggers · $110","Athletes, sneakerheads, and athleisure wearers","Tech Fleece joggers"),
("clothing","Adidas"):("Adicolor track jacket · $75","Soccer fans, hip-hop culture, European streetwear","Adicolor Classics track jacket"),
("clothing","Puma"):("T7 track jacket · $70","Soccer-influenced casual wearers on a budget","T7 Iconic track jacket"),
("clothing","Under Armour"):("HeatGear polo · $45","Gym-goers and performance-first athletes","HeatGear Armour polo"),
("clothing","Champion"):("Reverse Weave hoodie · $65","Streetwear enthusiasts and heritage athletic fans","Reverse Weave hoodie"),
("clothing","Converse"):("Chuck Taylor tee · $25","Art students and creatives with counterculture leanings","Graphic logo tee"),
("clothing","Crocs"):("Classic clog · $50","People who gave up caring what others think","Classic clog"),
("clothing","Hollister"):("Flannel shirt · $30","Younger siblings of Abercrombie shoppers","Flannel button-down"),
("clothing","Skechers"):("Performance polo · $35","Comfort-first shoppers, often older demographics","Relaxed-fit polo"),
("clothing","Vans"):("Classic tee · $25","Skaters, creatives, and laid-back West Coasters","Off The Wall classic tee"),
("clothing","Urban Outfitters"):("BDG cargo pant · $60","City-dwelling 20-somethings who want curated cool","BDG cargo pant"),
("clothing","Lucky Brand"):("412 Athletic Slim jean · $80","Casual American guys who like soft, broken-in denim","412 Athletic Slim jean"),
("clothing","Chubbies"):("5.5-inch swim trunk · $55","Fraternity brothers and weekend warriors","The Original 5.5-inch short"),
("clothing","True Classic"):("Crew neck tee · $25","Average guys who want a tee that fits well","Classic crew-neck tee"),
("clothing","Alfani"):("Slim-fit dress shirt · $50","Macy's shoppers who need office-ready basics","Slim-fit dress shirt"),
("clothing","INC"):("Moto jacket · $120","Macy's shoppers who want trendy pieces","Faux-leather moto jacket"),
("clothing","Club Room"):("Merino polo · $55","Conservative dressers who shop department stores","Merino wool polo"),
("clothing","Bar III"):("Slim-fit suit · $300","Young office workers buying affordable suiting","Slim-fit stretch suit"),
("clothing","Sun + Stone"):("Utility shirt · $45","Casual guys who shop Macy's on sale","Utility shirt jacket"),
("clothing","Aldo"):("Chelsea boot · $100","Guys buying their first pair of dress shoes","Chelsea boot"),
("clothing","Aéropostale"):("Graphic hoodie · $30","High school students in suburban malls","Logo graphic hoodie"),
("clothing","Fabletics"):("The Only Pant · $60","Athleisure converts who like subscription deals","The Only Pant"),
# Tier 2
("clothing","Calvin Klein"):("Slim-fit dress shirt · $80","Corporate professionals who want clean, modern basics","Slim-fit non-iron dress shirt"),
("clothing","Ralph Lauren Polo"):("Mesh polo shirt · $98","Country club types and preppy-casual Americans","Iconic Mesh polo shirt"),
("clothing","Tommy Hilfiger"):("Flag logo hoodie · $90","Americana fans and 90s nostalgia dressers","Flag logo hoodie"),
("clothing","Banana Republic"):("Traveler chinos · $90","Young professionals building a smart-casual wardrobe","Traveler chino"),
("clothing","J.Crew"):("Ludlow suit · $450","East Coast prep school grads and their younger imitators","Ludlow slim-fit suit"),
("clothing","Brooks Brothers"):("OCBD shirt · $95","Wall Street veterans and traditional American dressers","Original Polo button-down shirt"),
("clothing","Nautica"):("Windbreaker · $80","Casual guys who like nautical-prep vibes","Classic windbreaker"),
("clothing","Vineyard Vines"):("Shep Shirt · $125","Country club members and New England prepsters","Shep Shirt quarter-zip"),
("clothing","Bonobos"):("Stretch Washed Chinos · $98","Office guys who want better-fitting pants","Stretch Washed Chinos"),
("clothing","Psycho Bunny"):("Classic polo · $95","Men who want a polo upgrade from Ralph Lauren","Classic polo"),
("clothing","Johnnie-O"):("Hangin' Out shirt · $98","California-meets-prep golf and beach crowd","Hangin' Out button-down"),
("clothing","Peter Millar"):("Crown Comfort polo · $98","Golf-playing executives and country club dads","Crown Comfort polo"),
("clothing","UNTUCKit"):("Wrinkle-Free Las Cases · $99","Business-casual guys tired of tucking in shirts","Wrinkle-Free Las Cases shirt"),
("clothing","Charles Tyrwhitt"):("Non-iron dress shirt · $70","London and NYC office workers who buy in bundles","Non-iron slim-fit dress shirt"),
("clothing","Massimo Dutti"):("Wool-blend blazer · $200","European-leaning professionals who shop Zara's upmarket sibling","Wool-blend slim blazer"),
("clothing","Suitsupply"):("Lazio suit · $500","Style-conscious young professionals buying their first real suit","Lazio suit in Super 110s wool"),
("clothing","Mango Man"):("Linen shirt · $50","Zara-tier European shoppers wanting more refined basics","Slim-fit linen shirt"),
("clothing","Ted Baker"):("Floral shirt · $155","Guys who want personality in their office wardrobe","Floral print shirt"),
("clothing","Hugo Boss"):("BOSS suit · $600","European corporate professionals and status-conscious buyers","BOSS slim-fit wool suit"),
("clothing","Kenneth Cole"):("Slim-fit suit · $300","NYC-influenced guys buying mid-range suiting","Slim-fit stretch suit"),
("clothing","DKNY"):("Modern blazer · $200","New Yorkers who want city-ready wardrobe staples","Slim-fit modern blazer"),
("clothing","Robert Graham"):("Embroidered sport shirt · $200","Bold dressers who want to stand out at the bar","Limited Edition sport shirt"),
("clothing","Scotch & Soda"):("Printed shirt · $130","Creative types in Amsterdam-influenced eclectic style","All-over printed shirt"),
("clothing","Quince"):("Mongolian cashmere sweater · $50","DTC-savvy shoppers who want luxury fabrics at low margins","Mongolian cashmere crewneck"),
("clothing","Everlane"):("Uniform chino · $68","Ethically-minded millennials who want transparent pricing","The Uniform chino"),
("clothing","Buck Mason"):("Curved Hem tee · $35","California-casual guys who want perfect basics","Curved Hem tee"),
("clothing","Faherty"):("Legend sweater crew · $98","Beach-town dads and casual coastal Californians","Legend sweater crew"),
("clothing","Frank and Oak"):("Good Cotton tee · $35","Eco-conscious Canadians who want simple, sustainable style","Good Cotton tee"),
("clothing","Flint and Tinder"):("10-Year hoodie · $98","Huckberry shoppers who want Made-in-USA ruggedness","10-Year hoodie"),
("clothing","Marine Layer"):("Re-Spun tee · $48","San Francisco tech workers who like soft, easy basics","Re-Spun crew-neck tee"),
("clothing","Pendleton"):("Board shirt · $120","Pacific Northwest heritage fans and Americana collectors","Original Board shirt"),
("clothing","Filson"):("Mackinaw Cruiser · $450","Outdoorsmen and heritage workwear enthusiasts","Mackinaw Cruiser jacket"),
("clothing","L.L.Bean"):("Bean Boot · $140","New England outdoorsy types and practical dressers","Bean Boot"),
("clothing","Eddie Bauer"):("Down jacket · $120","Suburban dads who need reliable outdoor basics","Microtherm StormDown jacket"),
("clothing","Woolrich"):("Arctic Parka · $600","Heritage outerwear fans who value American craft","Arctic Parka"),
("clothing","Barbour"):("Bedale jacket · $450","British countryside types and anglophile city dwellers","Bedale waxed jacket"),
("clothing","Patagonia"):("Better Sweater · $140","Outdoor enthusiasts and VC-funded startup employees","Better Sweater fleece jacket"),
("clothing","Carhartt WIP"):("Michigan Chore Coat · $250","Streetwear fans who want workwear with fashion cred","Michigan Chore Coat"),
("clothing","Stüssy"):("Stock Logo tee · $40","OG streetwear heads and skaters","Basic Stüssy tee"),
("clothing","Kith"):("Williams hoodie · $165","NYC hypebeasts and sneaker culture enthusiasts","Williams III hoodie"),
("clothing","Aimé Leon Dore"):("Uniform polo · $95","Downtown NYC guys mixing prep with streetwear","Uniform polo"),
("clothing","Noah"):("Core Logo hoodie · $148","Skaters with punk-meets-prep sensibility","Core Logo hoodie"),
("clothing","AG Jeans"):("Tellis slim jean · $198","Guys who want premium denim without the attitude","Tellis Modern Slim jean"),
("clothing","Joe's Jeans"):("The Asher slim jean · $178","LA casual denim guys","The Asher relaxed slim jean"),
("clothing","7 For All Mankind"):("Slimmy jean · $178","Men who know their denim washes and fits","Slimmy Tapered jean"),
("clothing","DL1961"):("Nick slim jean · $179","Eco-conscious denim shoppers who want performance stretch","Nick Slim jean"),
("clothing","PAIGE"):("Federal slim jean · $199","Hollywood-adjacent guys who like premium denim","Federal slim straight jean"),
("clothing","Madewell"):("Athletic Slim jean · $128","Casual guys who like J.Crew's laid-back sibling","Athletic Slim Selvedge jean"),
("clothing","Lululemon"):("ABC pant · $128","Tech workers and gym-to-office commuters","ABC Classic-Fit pant"),
("clothing","Vuori"):("Ponto Performance pant · $98","California wellness culture, yoga-adjacent guys","Ponto Performance pant"),
("clothing","Rhone"):("Commuter pant · $128","Business-casual guys who want stretch performance","Commuter pant"),
("clothing","Outdoor Voices"):("Rectrek pant · $98","Doing Things crowd — casual fitness, not competition","CloudKnit hoodie"),
("clothing","Tracksmith"):("Session tee · $58","Serious recreational runners who care about aesthetics","Session tee"),
("clothing","Alo Yoga"):("Accolade hoodie · $138","Yoga studio guys and athleisure-forward dressers","Accolade hoodie"),
("clothing","On Running"):("Active pant · $148","Performance runners crossing into lifestyle wear","Active pant"),
("clothing","TravisMathew"):("Heater polo · $90","Golfers who want a modern, athletic-fit polo","Heater polo"),
("clothing","Arc'teryx"):("Atom hoody · $280","Outdoor athletes and urban techwear adopters","Atom hoody"),
("clothing","Lacoste"):("L.12.12 polo · $98","Tennis fans and European smart-casual dressers","L.12.12 Classic polo"),
("clothing","G-Star RAW"):("3D Slim jean · $160","Denim obsessives who like Dutch experimental cuts","3301 Slim jean"),
("clothing","The North Face"):("Nuptse jacket · $280","Hikers, college students, and urban cold-weather dressers","1996 Retro Nuptse jacket"),
("clothing","Rodd & Gunn"):("Linen sport shirt · $130","New Zealand and Australian smart-casual dressers","Linen sport shirt"),
("clothing","Guess"):("Logo tee · $40","90s nostalgia fans and trend followers","Guess Originals triangle logo tee"),
("clothing","Michael Kors"):("Slim-fit shirt · $80","Aspirational luxury shoppers at department stores","Slim-fit stretch-cotton shirt"),
("clothing","Levi's Premium"):("Made & Crafted 502 · $128","Denim enthusiasts who want Levi's best fabrics","Made & Crafted 502 Taper"),
("clothing","True Religion"):("Ricky Straight jean · $200","Early-2000s denim culture holdouts who like bold stitching","Ricky Straight jean"),
("clothing","Thursday Boots"):("Captain boot · $200","Guys who want real leather boots under $200","Captain lace-up boot"),
("clothing","Gymshark"):("Arrival tee · $28","Gym-obsessed lifters and fitness influencer followers","Arrival tee"),
("clothing","Peter Manning"):("Stretch chino · $98","Shorter men (5'8\" and under) who struggle with fit","Stretch chino for shorter guys"),
("clothing","Timberland"):("6-Inch boot · $200","Hip-hop influenced, rugged-casual dressers","Classic 6-Inch boot"),
("clothing","ASICS"):("Performance tee · $35","Runners and gym-goers who want function over flash","Performance running tee"),
("clothing","Armani Exchange"):("Logo tee · $60","Young guys who want the Armani name on a budget","Logo crew-neck tee"),
("clothing","Birkenstock"):("Arizona sandal · $110","Comfort-first wearers and Normcore adopters","Arizona sandal"),
("clothing","Cole Haan"):("GrandPrø sneaker · $130","Business-casual guys who want dress-shoe comfort in a sneaker","GrandPrø Topspin sneaker"),
("clothing","Diesel"):("D-Strukt slim jean · $200","European club-going guys with edgy taste","D-Strukt Slim jean"),
("clothing","Dr. Martens"):("1460 boot · $170","Punk, grunge, and alternative subculture wearers","1460 smooth leather boot"),
("clothing","ECCO"):("Soft 7 sneaker · $160","Comfort-driven Europeans and frequent walkers","Soft 7 sneaker"),
("clothing","Fjällräven"):("Kånken backpack · $80","Scandinavian-minimalist outdoor enthusiasts","Kånken backpack"),
("clothing","Indochino"):("Essential suit · $449","Guys buying their first custom-fit suit online","Essential custom suit"),
("clothing","Mack Weldon"):("Silver Boxer Brief · $34","Guys who want better underwear and basics via DTC","Silver boxer brief"),
("clothing","New Balance"):("574 sneaker · $90","Dad-shoe enthusiasts and fashion-forward sneakerheads alike","574 Classic"),
("clothing","Rains"):("Long Jacket · $145","Scandinavian-minimalist urban commuters","Long waterproof jacket"),
("clothing","Save the Duck"):("Puffer jacket · $200","Eco-conscious guys who want animal-free outerwear","Lightweight puffer jacket"),
("clothing","UGG"):("Neumel chukka · $140","Comfort seekers who want cozy casual footwear","Neumel chukka boot"),
("clothing","Veja"):("Campo sneaker · $155","Eco-conscious sneaker wearers who skew European","Campo chromefree sneaker"),
("clothing","Alpha Industries"):("MA-1 bomber · $160","Military-inspired fashion fans and bomber jacket wearers","MA-1 bomber jacket"),
("clothing","Ben Sherman"):("Signature OCBD · $90","Mod-influenced British casual dressers","Signature Oxford button-down"),
("clothing","Cuts"):("Curve-Hem tee · $48","Gym-fit guys who want a flattering basic tee","Curve-Hem crew tee"),
("clothing","Hoka"):("Bondi 8 · $165","Ultra-cushion runners and healthcare workers on their feet all day","Bondi 8 running shoe"),
("clothing","Mizzen+Main"):("Leeward dress shirt · $125","Guys who hate ironing — performance fabric office shirts","Leeward trim-fit dress shirt"),
("clothing","Outerknown"):("Blanket shirt · $148","Surf culture guys who care about sustainability","Blanket shirt"),
("clothing","Reigning Champ"):("Midweight terry hoodie · $150","Athleisure minimalists and quality-basics obsessives","Midweight terry hoodie"),
("clothing","Fair Harbor"):("Anchor swim trunk · $68","Beach guys who want sustainable swimwear","Anchor swim trunk"),
("clothing","Fear of God Essentials"):("Essentials hoodie · $90","Streetwear fans who want Fear of God at an accessible price","Essentials pullover hoodie"),
# Tier 3
("clothing","Theory"):("Zaine pant · $265","NYC finance and tech professionals who dress smart-casual","Zaine stretch-wool pant"),
("clothing","Reiss"):("Slim-fit blazer · $475","London-influenced young professionals stepping up","Slim-fit single-breasted blazer"),
("clothing","Todd Snyder"):("Italian wool topcoat · $698","Style-conscious American guys who read menswear blogs","Italian wool cashmere topcoat"),
("clothing","APC"):("Petit Standard jean · $220","Parisian minimalists and raw denim beginners","Petit Standard raw selvedge jean"),
("clothing","COS"):("Oversized tee · $45","Scandinavian-minimalist-leaning urban professionals","Oversized cotton tee"),
("clothing","Club Monaco"):("Cashmere crewneck · $200","Young professionals who want quiet, refined basics","Cashmere crewneck sweater"),
("clothing","AllSaints"):("Leather biker jacket · $500","Guys who want edgy British rock-influenced style","Milo leather biker jacket"),
("clothing","Vince"):("Cashmere crewneck · $345","Quiet luxury devotees in coastal cities","Cashmere crewneck sweater"),
("clothing","Sandro"):("Slim-fit blazer · $550","Parisian-influenced guys who want polished casual","Slim-fit wool blazer"),
("clothing","NN07"):("Miyagi linen shirt · $175","Copenhagen-influenced minimalists","Miyagi linen shirt"),
("clothing","Norse Projects"):("Niels tee · $80","Scandinavian design fans who like understated quality","Niels Standard tee"),
("clothing","Filippa K"):("M. Terry overshirt · $200","Stockholm minimalists who want quiet, clean design","M. Terry overshirt"),
("clothing","AMI Paris"):("Ami de Coeur sweater · $350","Parisian guys who want friendly luxury — not intimidating","Ami de Coeur crewneck sweater"),
("clothing","Our Legacy"):("Box shirt · $250","Fashion-forward guys exploring avant-garde Scandinavian design","Box shirt"),
("clothing","John Varvatos"):("Leather jacket · $600","Rock-influenced, edgy-cool urban guys","Leather moto jacket"),
("clothing","Rag & Bone"):("Fit 2 slim jean · $225","Downtown NYC creative types","Fit 2 Slim jean"),
("clothing","Frame"):("L'Homme slim jean · $218","LA guys who want premium denim with a French name","L'Homme Slim jean"),
("clothing","The Kooples"):("Leather biker · $750","Parisian rock-and-roll fashion guys","Leather biker jacket"),
("clothing","Helmut Lang"):("Logo tee · $125","Art-world-adjacent minimalists","Classic logo tee"),
("clothing","Alex Mill"):("Standard pleated pant · $135","Brooklyn guys who want simple, well-made American basics","Standard pleated pant"),
("clothing","Billy Reid"):("Bond peacoat · $695","Southern gentlemen with tailored taste","Bond peacoat"),
("clothing","Sunspel"):("Riviera polo · $120","James Bond fans and English-heritage minimalists","Riviera polo (the Bond polo)"),
("clothing","ATM"):("Classic jersey tee · $85","NYC women's-brand crossover — elevated basics wearers","Classic jersey tee"),
("clothing","BAPE"):("Shark hoodie · $400","Japanese streetwear collectors and hypebeast culture","Shark full-zip hoodie"),
("clothing","Boggi Milano"):("Wool travel suit · $500","Italian-leaning business travelers","Wool travel suit"),
("clothing","Coach"):("Leather jacket · $700","Accessible luxury shoppers, often women's brand crossover","Leather racer jacket"),
("clothing","Falconeri"):("Cashmere V-neck · $200","Italian cashmere fans who shop DTC","Ultrafine cashmere V-neck"),
("clothing","IRO"):("Leather jacket · $900","Parisian rock-chic guys with edge","Leather biker jacket"),
("clothing","James Perse"):("Supima crew tee · $85","Malibu-casual luxury basics wearers","Supima cotton crew tee"),
("clothing","Ksubi"):("Van Winkle skinny jean · $220","Australian streetwear fans with punk-grunge taste","Van Winkle skinny jean"),
("clothing","Mackage"):("Dixon leather jacket · $950","Cold-weather urbanites who want sharp outerwear","Dixon leather jacket"),
("clothing","Moose Knuckles"):("Ballistic bomber · $700","Canadian cold-weather flex — bold outerwear","3Q jacket"),
("clothing","Proper Cloth"):("Custom dress shirt · $120","Guys who want custom-fit shirts at a reasonable price","Custom dress shirt"),
("clothing","Salomon"):("XT-6 sneaker · $180","Trail runners and gorpcore fashion adopters","XT-6 trail sneaker"),
("clothing","Schott NYC"):("Perfecto leather jacket · $900","Punk and biker culture, leather jacket purists","Perfecto 618 leather jacket"),
("clothing","Snow Peak"):("Insulated vest · $300","Japanese outdoor-minimalism fans","Recycled down vest"),
("clothing","Vilebrequin"):("Moorea swim trunk · $280","St. Tropez and Hamptons pool-party crowd","Moorea swim trunk"),
("clothing","Zadig & Voltaire"):("Skull cashmere sweater · $400","Parisian rock-chic guys who want skull motifs","Skull cashmere sweater"),
("clothing","Emporio Armani"):("EA7 polo · $150","Young Armani fans who want the label at a lower entry","EA7 logo polo"),
("clothing","Orlebar Brown"):("Bulldog swim short · $275","Upscale resort and beach vacation dressers","Bulldog mid-length swim short"),
("clothing","Palm Angels"):("Logo track jacket · $500","Streetwear-meets-luxury, LA skate culture","Track jacket with side stripe"),
("clothing","Parajumpers"):("Right Hand parka · $900","Cold-weather guys who want technical luxury outerwear","Right Hand parka"),
("clothing","Purple Brand"):("P001 skinny jean · $275","Fashion-forward denim collectors who like distressing","P001 skinny jean"),
("clothing","Rowing Blazers"):("Rugby shirt · $168","Ivy-nostalgia prepsters and collegiate-cool dressers","Rugby shirt"),
("clothing","RRL"):("Slim bootcut jean · $280","Ralph Lauren heritage fans who love Americana and vintage","Slim bootcut jean"),
("clothing","Citizens of Humanity"):("Gage straight jean · $228","Premium denim aficionados from LA","Gage Classic Straight jean"),
("clothing","Belstaff"):("Trialmaster jacket · $1,100","British heritage motorcycle jacket fans","Trialmaster waxed jacket"),
# Tier 4
("clothing","Officine Générale"):("Nehemiah blazer · $600","Parisian off-duty elegance guys","Nehemiah wool blazer"),
("clothing","Margaret Howell"):("Oversized cotton shirt · $350","British art-school minimalists","Oversized cotton shirt"),
("clothing","Barena Venezia"):("Torceo overshirt · $450","Venice-influenced Italian casual dressers","Torceo jersey overshirt"),
("clothing","Acne Studios"):("Face patch sweater · $350","Stockholm art-school grads and fashion insiders","Face patch crewneck"),
("clothing","Lemaire"):("Twisted shirt · $450","Architecture-influenced quiet luxury seekers","Twisted cotton shirt"),
("clothing","Isabel Marant"):("Étoile logo sweatshirt · $280","Parisian bohemian-chic crossover","Étoile logo sweatshirt"),
("clothing","Herno"):("Laminar down jacket · $900","Italian luxury outerwear connoisseurs","Laminar Gore-Tex down jacket"),
("clothing","Stone Island"):("Compass badge overshirt · $400","European football casuals and techwear fans","Ghost piece overshirt"),
("clothing","Canali"):("Wool suit · $1,800","Italian business executives and tailoring enthusiasts","Exclusive wool suit"),
("clothing","Corneliani"):("ID suit · $1,500","European corporate executives who want understated Italian tailoring","ID wool suit"),
("clothing","Moncler"):("Maya down jacket · $1,500","Après-ski luxury crowd and fashion-forward city dwellers","Maya short down jacket"),
("clothing","Canada Goose"):("Expedition Parka · $1,350","Cold-climate city professionals and extreme-weather dressers","Expedition Parka"),
("clothing","Luca Faloni"):("Cashmere crewneck · $290","Italian craftsmanship fans who shop DTC for value","Pure cashmere crewneck sweater"),
("clothing","Etro"):("Paisley shirt · $450","Bold pattern lovers — Italian maximalist dressers","Paisley print cotton shirt"),
("clothing","Golden Goose"):("Superstar sneaker · $530","Distressed-luxury sneaker collectors","Superstar sneaker"),
("clothing","Kenzo"):("Tiger sweatshirt · $350","Fashion-art crossover crowd who like bold graphics","Tiger-embroidered sweatshirt"),
("clothing","Paul Smith"):("Signature stripe tie · $125","British creative professionals who like color and wit","Signature stripe silk tie"),
("clothing","R13"):("Distressed crossover jean · $400","Downtown NYC rock-and-roll-meets-grunge crowd","Crossover distressed jean"),
("clothing","Y-3"):("Qasa sneaker · $350","Yohji Yamamoto fans merging sport and avant-garde","Qasa High sneaker"),
("clothing","Boglioli"):("K-Jacket · $1,100","Italian sprezzatura fans who want unstructured tailoring","K-Jacket unstructured blazer"),
("clothing","Bode"):("Patchwork shirt · $600","Fashion-insider crowd who love handcrafted Americana","One-of-a-kind patchwork shirt"),
("clothing","Drake's"):("Shaggy Dog sweater · $325","British Ivy-menswear enthusiasts","Shaggy Dog Shetland sweater"),
("clothing","Eleventy"):("Wool-blend blazer · $700","Italian smart-casual executives","Unstructured wool-blend blazer"),
("clothing","Jacquemus"):("Le Polo · $250","French fashion-forward minimalists","Le Polo knit polo"),
("clothing","Rhude"):("Rhecess sneaker · $350","LA luxury streetwear enthusiasts","Rhecess Hi sneaker"),
("clothing","Sacai"):("Hybrid jacket · $900","Japanese avant-garde fashion insiders","Hybrid layered jacket"),
("clothing","MooRER"):("Cashmere-down jacket · $1,500","Italian luxury outerwear connoisseurs","Cashmere-trimmed down jacket"),
("clothing","Casablanca"):("Printed silk shirt · $600","Fashion-forward guys who love tennis-club maximalism","Printed silk short-sleeve shirt"),
("clothing","Wales Bonner"):("Adidas collab track pant · $200","Intellectual fashion crowd mixing diaspora culture and sportswear","Wales Bonner × Adidas track pant"),
# Tier 5
("clothing","Brunello Cucinelli"):("Cashmere sweater · $1,500","Quiet luxury devotees — tech billionaires and old money","Cashmere crewneck sweater"),
("clothing","Zegna"):("Trofeo suit · $3,500","Italian-tailoring enthusiasts and luxury business travelers","Trofeo 600 wool suit"),
("clothing","Tom Ford"):("Shelton suit · $4,500","Hollywood power players and sharp dressers","Shelton peak-lapel suit"),
("clothing","Loro Piana"):("Summer Walk loafer · $900","Ultra-wealthy quiet luxury — Italian coastal elegance","Summer Walk suede loafer"),
("clothing","Giorgio Armani"):("Upton suit · $3,200","Power brokers and Italian elegance devotees","Upton suit"),
("clothing","Dolce & Gabbana"):("Crown logo tee · $450","Bold Mediterranean maximalists and showmen","Crown logo cotton tee"),
("clothing","Ferragamo"):("Gancini loafer · $750","Italian luxury professionals and refined shoe lovers","Gancini bit loafer"),
("clothing","Bottega Veneta"):("Cassette bag · $2,900","Stealth wealth — no-logo luxury enthusiasts","Intrecciato leather card case"),
("clothing","Gucci"):("Horsebit loafer · $850","Fashion-forward luxury lovers and status seekers","Horsebit 1953 loafer"),
("clothing","Versace"):("Medusa polo · $600","Bold, maximalist dressers and Italian glamour fans","Medusa logo polo"),
("clothing","Valentino"):("Rockstud sneaker · $850","High-fashion enthusiasts who like Italian romance","Rockstud Untitled sneaker"),
("clothing","Amiri"):("MX1 jean · $1,090","LA rockstar-luxury guys who like distressed premium denim","MX1 distressed leather-panel jean"),
("clothing","Saint Laurent"):("Leather biker jacket · $5,500","Rock-and-roll chic devotees — Hedi Slimane fans","Classic leather biker jacket"),
("clothing","Prada"):("Re-Nylon jacket · $1,800","Fashion intellectuals and Italian luxury minimalists","Re-Nylon triangle logo jacket"),
("clothing","Dries Van Noten"):("Floral print shirt · $550","Art-world types who appreciate painterly prints","Floral print cotton shirt"),
("clothing","Hermès"):("Birkin bag · $10,000+","Ultra-elite — old money, royalty, and the global 0.01%","Silk tie"),
("clothing","Dior"):("Oblique jacket · $3,000","Fashion-forward luxury enthusiasts — Kim Jones era","Oblique print jacket"),
("clothing","Givenchy"):("4G logo hoodie · $850","Edgy luxury streetwear enthusiasts","4G logo cotton hoodie"),
("clothing","Balenciaga"):("Triple S sneaker · $1,050","Fashion provocateurs and Demna fans","Triple S sneaker"),
("clothing","Balmain"):("Embossed logo tee · $450","Gold-chain maximalists and French glamour seekers","Embossed logo cotton tee"),
("clothing","Off-White"):("Diagonal stripe tee · $350","Virgil Abloh-era streetwear-to-luxury crossover fans","Diagonal stripe logo tee"),
("clothing","Maison Margiela"):("Replica sneaker · $500","Deconstructionist fashion intellectuals","Replica painted-toe sneaker"),
("clothing","Jil Sander"):("Oversized cotton shirt · $500","Ultra-minimalists who want zero branding","Oversized cotton poplin shirt"),
("clothing","Burberry"):("Trench coat · $2,290","British heritage luxury fans — the original trench","Heritage Kensington trench coat"),
("clothing","Alexander McQueen"):("Oversized sneaker · $590","Fashion-art crossover — dramatic and British","Oversized leather sneaker"),
("clothing","Thom Browne"):("4-Bar cardigan · $1,200","Prep-meets-avant-garde fashion insiders","4-Bar classic cardigan"),
("clothing","Fear of God"):("Eternal collection hoodie · $550","Jerry Lorenzo fans merging faith, sport, and luxury","Eternal collection hoodie"),
("clothing","Rick Owens"):("Geobasket sneaker · $1,200","Dark avant-garde and goth-luxury wearers","Geobasket hi-top sneaker"),
("clothing","Louis Vuitton"):("Keepall bag · $2,100","Global luxury travelers and logo-culture enthusiasts","Keepall Bandoulière 50"),
("clothing","Fendi"):("FF logo polo · $750","Italian fashion house devotees and logo lovers","FF Vertigo polo"),
("clothing","Brioni"):("Bespoke suit · $6,000+","James Bond–level tailoring — Italian power suits","Bespoke wool suit"),
("clothing","Bergdorf Goodman"):("Curated edit · varies","NYC upper-crust shoppers at the ultimate luxury department store","Walk into the men's floor and ask"),
("clothing","Loewe"):("Anagram tee · $550","Craft-meets-luxury fashion insiders","Anagram embroidered tee"),
("clothing","Comme des Garçons"):("Play heart tee · $120","Art-fashion intellectuals and avant-garde devotees","Play red heart logo tee"),
("clothing","Isaia"):("Aquaspider suit · $3,500","Neapolitan tailoring purists","Aquaspider wool suit"),
("clothing","Lanvin"):("Curb sneaker · $890","French fashion-house heritage fans","Curb leather sneaker"),
("clothing","Kiton"):("Super 180s suit · $7,500","The absolute top of Italian tailoring — connoisseurs only","K-50S Super 180s wool suit"),

# ═══════════════════════════════════════════
# WATCHES (77 brands)
# ═══════════════════════════════════════════
("watches","Casio"):("F-91W · $15","Everyone — the universal beater watch","F-91W digital watch"),
("watches","Timex"):("Weekender · $45","Budget-conscious guys who want a clean daily watch","Weekender 40mm"),
("watches","Fossil"):("Grant chronograph · $100","Mall shoppers buying a fashion watch","Grant chronograph"),
("watches","MVMT"):("Classic 45mm · $130","Instagram-ad-influenced minimalist watch buyers","Classic 45mm"),
("watches","Daniel Wellington"):("Classic 40mm · $180","Social-media-driven minimalist dressers","Classic 40mm"),
("watches","Swatch"):("Gent collection · $80","Playful, design-conscious watch wearers","Gent 34mm"),
("watches","Seiko 5"):("SNK809 · $100","Watch enthusiasts starting their collection","SNK809 automatic"),
("watches","Invicta"):("Pro Diver · $70","Guys who want a big, flashy watch cheap","Pro Diver 40mm"),
("watches","Citizen Quartz"):("Eco-Drive Corso · $200","Practical guys who never want to change a battery","Eco-Drive Corso"),
("watches","Nixon"):("Time Teller · $100","Action-sports guys — surf, skate, snow","Time Teller"),
("watches","Skagen"):("Signatur slim · $100","Scandinavian minimalists who want ultra-thin","Signatur slim 40mm"),
("watches","Bulova"):("Lunar Pilot · $400","Space-history enthusiasts and value seekers","Lunar Pilot chronograph"),
("watches","Garmin"):("Fenix 7 · $700","Outdoor athletes who want GPS and fitness tracking","Fenix 7"),
("watches","Apple Watch"):("Series 9 · $400","iPhone users who want notifications on their wrist","Apple Watch Series 9"),
("watches","G-Shock"):("DW5600 · $70","Military, outdoor, and indestructible-watch fans","DW5600 square"),
("watches","Mondaine"):("Official Swiss Railways · $300","Design purists and Swiss transit fans","Official Swiss Railways 40mm"),
("watches","Seiko Presage"):("Cocktail Time · $450","Watch enthusiasts who appreciate Japanese finishing","Cocktail Time automatic"),
("watches","Orient"):("Bambino · $200","Budget automatic watch enthusiasts","Bambino V2"),
("watches","Hamilton"):("Khaki Field · $500","Watch nerds and military-watch history fans","Khaki Field Mechanical 38mm"),
("watches","Tissot"):("PRX Powermatic 80 · $650","Entry-level Swiss automatic seekers","PRX Powermatic 80"),
("watches","Certina"):("DS Action Diver · $600","Value-focused Swiss dive watch seekers","DS Action Diver"),
("watches","Mido"):("Baroncelli · $500","Dress-watch enthusiasts on a budget","Baroncelli Heritage"),
("watches","Frederique Constant"):("Classics Automatic · $800","Men wanting affordable Swiss dress watches","Classics Automatic"),
("watches","Raymond Weil"):("Freelancer · $1,000","Music and arts lovers — the brand sponsors concerts","Freelancer automatic"),
("watches","Junghans"):("Max Bill Automatic · $1,000","Bauhaus design devotees","Max Bill Automatic 38mm"),
("watches","Christopher Ward"):("C60 Sealander · $800","Watch enthusiasts who want Swiss quality at forum-approved prices","C60 Sealander GMT"),
("watches","Baltic"):("Aquascaphe · $600","Vintage-inspired micro-brand fans","Aquascaphe dive watch"),
("watches","Lorier"):("Neptune · $500","Reddit watch community favorites","Neptune Series IV"),
("watches","Luminox"):("Navy SEAL · $350","Military and tactical watch wearers","Navy SEAL 3001"),
("watches","Victorinox"):("I.N.O.X. · $500","Swiss Army knife fans who want matching toughness","I.N.O.X. Mechanical"),
("watches","Movado"):("Museum Classic · $600","Minimalist dress watch buyers who like the dot dial","Museum Classic 40mm"),
("watches","Glycine"):("Combat Sub · $500","Dive watch collectors on a budget","Combat Sub 42mm"),
("watches","Farer"):("Lander Kano · $1,100","British design fans who want colorful, independent watches","Lander Kano III"),
("watches","Marathon"):("GSAR · $1,000","Military-spec watch enthusiasts","General Purpose Search and Rescue"),
("watches","Brew"):("Metric Retro Dial · $350","Micro-brand fans with retro taste","Metric Retro Dial"),
("watches","Halios"):("Seaforth · $750","Micro-brand collectors who appreciate proportions","Seaforth III"),
("watches","Zodiac"):("Super Sea Wolf · $1,300","Vintage diver enthusiasts","Super Sea Wolf 53"),
("watches","TAG Heuer"):("Carrera · $3,200","Motorsport fans and guys wanting their first luxury chronograph","Carrera chronograph"),
("watches","Longines"):("HydroConquest · $1,400","Value-seeking Swiss luxury buyers with deep heritage taste","HydroConquest 41mm"),
("watches","Tudor"):("Black Bay · $3,900","Rolex-curious guys who want the heritage without the waitlist","Black Bay 41"),
("watches","Oris"):("Aquis Date · $2,300","Sustainable-luxury watch enthusiasts","Aquis Date 41.5mm"),
("watches","Sinn"):("556 · $1,500","German engineering enthusiasts and tool-watch fans","556 A pilot watch"),
("watches","NOMOS Glashütte"):("Tangente · $2,500","Bauhaus purists who want German-made in-house movements","Tangente 35mm"),
("watches","Bell & Ross"):("BR 03-92 · $4,200","Aviation and cockpit-instrument design fans","BR 03-92 Diver"),
("watches","Rado"):("Captain Cook · $2,100","Ceramic-case enthusiasts and vintage diver fans","Captain Cook 42mm"),
("watches","Baume & Mercier"):("Classima · $1,800","Conservative dress-watch buyers entering luxury","Classima 40mm"),
("watches","Grand Seiko (entry)"):("SBGW231 · $3,400","Zaratsu polishing enthusiasts — the entry-level GS experience","SBGW231 manual-wind"),
("watches","Montblanc"):("1858 · $3,000","Luxury pen brand crossover — business professionals","1858 Automatic"),
("watches","Monta"):("Oceanking · $2,100","American micro-luxury watch enthusiasts","Oceanking dive watch"),
("watches","Maurice Lacroix"):("Aikon Automatic · $1,500","Sporty luxury watch seekers on a budget","Aikon Automatic 42mm"),
("watches","Tutima"):("Flieger · $2,500","German pilot watch purists","Flieger automatic"),
("watches","Stowa"):("Flieger · $1,100","Affordable German pilot watch seekers","Flieger Classic 40"),
("watches","Doxa"):("SUB 200 · $1,100","Dive watch historians and Jacques Cousteau fans","SUB 200 Professional"),
("watches","Laco"):("Augsburg pilot · $500","WWII pilot watch enthusiasts","Augsburg 42mm"),
("watches","Omega"):("Speedmaster Moonwatch · $6,900","Space enthusiasts and grail-watch seekers","Speedmaster Professional Moonwatch"),
("watches","Breitling"):("Navitimer · $8,500","Aviation enthusiasts and bold-watch lovers","Navitimer B01 chronograph"),
("watches","IWC Schaffhausen"):("Pilot's Watch · $7,000","Pilot watch purists and engineering appreciators","Big Pilot's Watch 43"),
("watches","Cartier"):("Santos · $7,500","Fashion-forward luxury — first modern wristwatch heritage","Santos de Cartier medium"),
("watches","Panerai"):("Luminor Marina · $8,500","Big-wristed Italian military-dive watch fans","Luminor Marina 44mm"),
("watches","Zenith"):("Chronomaster Sport · $8,500","Chronograph movement nerds — the El Primero is iconic","Chronomaster Sport"),
("watches","Grand Seiko"):("Snowflake SBGA211 · $6,300","Japanese finishing connoisseurs — Zaratsu polishing","Snowflake SBGA211 Spring Drive"),
("watches","Hublot"):("Big Bang · $13,000","Bold, flashy watch wearers — sports stars and rappers","Big Bang 44mm"),
("watches","Chopard"):("Alpine Eagle · $12,000","Refined luxury sports watch seekers","Alpine Eagle 41mm"),
("watches","Blancpain"):("Fifty Fathoms · $14,500","Dive watch purists — the original dive watch","Fifty Fathoms Bathyscaphe"),
("watches","Jaeger-LeCoultre"):("Reverso · $8,500","Watch connoisseurs who appreciate Art Deco engineering","Reverso Classic Medium"),
("watches","Rolex"):("Submariner · $9,100","Everyone who wants the most recognizable luxury watch","Submariner Date 41mm"),
("watches","Patek Philippe"):("Calatrava · $25,000","Generational wealth and horological purists","Calatrava 5227G"),
("watches","Audemars Piguet"):("Royal Oak · $28,000","Watch collectors who want the ultimate sports watch","Royal Oak 41mm"),
("watches","Vacheron Constantin"):("Overseas · $28,000","Old-money collectors who want discreet prestige","Overseas 41mm"),
("watches","A. Lange & Söhne"):("Lange 1 · $35,000","German haute horlogerie enthusiasts","Lange 1 in white gold"),
("watches","Richard Mille"):("RM 011 · $200,000+","Ultra-high-net-worth tech and sports celebrities","RM 011 automatic"),
("watches","Breguet"):("Classique · $20,000","Watch history scholars — Breguet invented the tourbillon","Classique 5177"),
("watches","F.P. Journe"):("Chronomètre Bleu · $25,000","Independent watchmaking connoisseurs","Chronomètre Bleu"),
("watches","H. Moser & Cie"):("Endeavour · $15,000","Funky dial enthusiasts who like Swiss indie watchmaking","Endeavour Centre Seconds"),
("watches","Piaget"):("Altiplano · $20,000","Ultra-thin dress watch devotees","Altiplano 40mm"),
("watches","Girard-Perregaux"):("Laureato · $14,000","Deep-cut luxury sports watch enthusiasts","Laureato 42mm"),
("watches","MB&F"):("Legacy Machine · $80,000","Avant-garde horological art collectors","Legacy Machine No.1"),

# ═══════════════════════════════════════════
# FRAGRANCES (69 brands)
# ═══════════════════════════════════════════
("fragrances","Old Spice"):("Classic EDT · $8","Every American man's introduction to fragrance","Classic After Shave"),
("fragrances","Axe / Lynx"):("Body spray · $6","Middle school boys and dorm-room freshmen","Dark Temptation body spray"),
("fragrances","Nautica Voyage"):("Voyage EDT · $20","Budget-conscious guys wanting a fresh aquatic","Nautica Voyage EDT 100ml"),
("fragrances","Brut"):("Classic EDT · $8","Old-school barbershop nostalgia crowd","Brut Classic EDT"),
("fragrances","Adidas"):("Moves EDT · $12","Athletes who want a quick post-workout spray","Moves EDT"),
("fragrances","Playboy"):("VIP EDT · $10","Young guys buying their first drugstore cologne","VIP EDT"),
("fragrances","Jovan"):("Musk EDT · $10","Classic musk lovers on a strict budget","Musk for Men EDT"),
("fragrances","Stetson"):("Original Cologne · $12","Rural America and Western-lifestyle men","Original Cologne"),
("fragrances","STR8"):("Original EDT · $10","Eastern European budget fragrance market","Original EDT"),
("fragrances","English Leather"):("Classic · $15","Grandpa's cologne — pure nostalgia","English Leather Cologne"),
("fragrances","Hugo Boss"):("Boss Bottled EDP · $80","Corporate guys who want a safe office scent","Boss Bottled EDP 100ml"),
("fragrances","Versace"):("Dylan Blue EDT · $80","Guys who want a mass-appealing date-night scent","Dylan Blue EDT 100ml"),
("fragrances","Paco Rabanne"):("1 Million EDT · $80","Confident, flashy guys going out on Saturday night","1 Million EDT 100ml"),
("fragrances","Calvin Klein"):("Eternity EDT · $55","Safe-choice guys who've worn the same cologne for 20 years","Eternity for Men EDT"),
("fragrances","Dolce & Gabbana"):("Light Blue EDT · $75","Mediterranean summer vacation scent seekers","Light Blue pour Homme EDT"),
("fragrances","Montblanc"):("Explorer EDP · $65","Guys who want an Aventus-inspired scent at 1/3 the price","Explorer EDP 100ml"),
("fragrances","Coach"):("Coach for Men EDT · $70","Accessible designer fragrance shoppers","Coach for Men EDT 100ml"),
("fragrances","Azzaro"):("Wanted EDT · $55","Bold, spicy fragrance lovers on a budget","The Most Wanted EDP"),
("fragrances","Davidoff"):("Cool Water EDT · $25","90s aquatic scent nostalgia — everyone's first designer","Cool Water EDT 125ml"),
("fragrances","Lacoste"):("L.12.12 Blanc EDT · $65","Clean, fresh fragrance seekers","L.12.12 Blanc EDT"),
("fragrances","Perry Ellis"):("360° EDT · $20","Budget guys who want something inoffensive","360° EDT"),
("fragrances","Kenneth Cole"):("Mankind EDT · $45","Department store fragrance counter browsers","Mankind EDT"),
("fragrances","Guess"):("Seductive EDT · $30","Young guys who want a date-night scent cheap","Seductive Homme EDT"),
("fragrances","Burberry"):("Burberry for Men EDT · $80","British heritage fragrance lovers","Burberry for Men EDT 100ml"),
("fragrances","Issey Miyake"):("L'Eau d'Issey EDT · $70","Minimalist aquatic scent lovers","L'Eau d'Issey pour Homme EDT"),
("fragrances","Jean Paul Gaultier"):("Le Male EDT · $80","Sweet scent lovers — barbershop vanilla vibe","Le Male EDT 125ml"),
("fragrances","John Varvatos"):("Artisan EDT · $70","Woody, artisanal scent seekers","Artisan EDT"),
("fragrances","Ralph Lauren"):("Polo Green EDT · $95","Preppy guys and green-fougère classic lovers","Polo Green EDT"),
("fragrances","Tommy Hilfiger"):("Tommy EDT · $55","All-American clean scent lovers","Tommy EDT"),
("fragrances","Dior"):("Sauvage EDP · $130","The most popular men's fragrance in the world — everyone","Sauvage EDP 100ml"),
("fragrances","Chanel"):("Bleu de Chanel EDP · $140","Sophisticated guys who want timeless French class","Bleu de Chanel EDP 100ml"),
("fragrances","Yves Saint Laurent"):("La Nuit de L'Homme EDT · $95","Date-night romantics who want something seductive","La Nuit de L'Homme EDT"),
("fragrances","Giorgio Armani"):("Acqua di Giò EDP · $100","Summer scent seekers — the original fresh aquatic","Acqua di Giò EDP 75ml"),
("fragrances","Prada"):("Luna Rossa Carbon · $95","Modern, metallic-fresh scent lovers","Luna Rossa Carbon EDT 100ml"),
("fragrances","Gucci"):("Guilty EDP · $105","Fashion-conscious guys who want a bold scent","Guilty pour Homme EDP"),
("fragrances","Valentino"):("Uomo Born in Roma · $100","Trendy young guys influenced by Italian fashion","Uomo Born in Roma EDT"),
("fragrances","Givenchy"):("Gentleman EDP · $100","French sophistication seekers with woody taste","Gentleman EDP"),
("fragrances","Hermès"):("Terre d'Hermès EDT · $110","Earthy, sophisticated niche-curious guys","Terre d'Hermès EDT 100ml"),
("fragrances","Tom Ford (Signature)"):("Ombre Leather EDP · $150","Leather scent lovers who want designer niche","Ombre Leather EDP 100ml"),
("fragrances","Bvlgari"):("Man in Black EDP · $95","Spicy-oriental scent lovers","Man in Black EDP"),
("fragrances","Carolina Herrera"):("Bad Boy EDT · $90","Confident guys who want attention-grabbing sweetness","Bad Boy EDT"),
("fragrances","Cartier"):("Declaration EDT · $80","French elegance fans seeking a refined daily scent","Declaration EDT"),
("fragrances","Tom Ford Private Blend"):("Tobacco Vanille EDP · $280","Rich-scent enthusiasts who want luxury niche","Tobacco Vanille EDP 50ml"),
("fragrances","Creed"):("Aventus EDP · $445","Fragrance enthusiasts chasing the ultimate power scent","Aventus EDP 100ml"),
("fragrances","Parfums de Marly"):("Layton EDP · $310","Sweet-spicy niche fragrance enthusiasts","Layton EDP 125ml"),
("fragrances","Le Labo"):("Santal 33 EDP · $310","NYC creatives and hotel-lobby-scent seekers","Santal 33 EDP 50ml"),
("fragrances","Byredo"):("Gypsy Water EDP · $280","Art-world minimalists with Scandinavian taste","Gypsy Water EDP 50ml"),
("fragrances","Maison Francis Kurkdjian"):("Baccarat Rouge 540 EDP · $325","TikTok viral fragrance enthusiasts and luxury seekers","Baccarat Rouge 540 EDP 70ml"),
("fragrances","Aesop"):("Hwyl EDP · $220","Design-conscious minimalists who shop Aesop for skincare too","Hwyl EDP 50ml"),
("fragrances","Diptyque"):("Tam Dao EDP · $175","French candle-brand lovers crossing into fragrance","Tam Dao EDP 75ml"),
("fragrances","Acqua di Parma"):("Colonia · $180","Italian gentlemen and Mediterranean lifestyle seekers","Colonia EDC 100ml"),
("fragrances","Jo Malone"):("Wood Sage & Sea Salt · $145","Layer-your-scent enthusiasts and gift-givers","Wood Sage & Sea Salt Cologne 100ml"),
("fragrances","Penhaligon's"):("Halfeti EDP · $265","British heritage fragrance collectors","Halfeti EDP 100ml"),
("fragrances","Kilian"):("Angels' Share EDP · $265","Cognac-and-cigar-bar guys who want indulgent sweetness","Angels' Share EDP 50ml"),
("fragrances","Maison Margiela REPLICA"):("By the Fireplace EDT · $140","Memory-scent seekers who want cozy and atmospheric","By the Fireplace EDT 100ml"),
("fragrances","Initio"):("Side Effect EDP · $310","Dark, boozy, club-night niche fragrance enthusiasts","Side Effect EDP 90ml"),
("fragrances","Floris London"):("No.89 EDT · $150","British royal-warrant heritage fragrance fans","No.89 EDT"),
("fragrances","Roja Parfums"):("Elysium Parfum · $350","Ultra-luxury British perfumery connoisseurs","Elysium Parfum Cologne 100ml"),
("fragrances","Xerjoff"):("Naxos EDP · $300","Italian artisanal perfumery collectors","Naxos EDP 100ml"),
("fragrances","Amouage"):("Interlude Man EDP · $280","Middle Eastern luxury fragrance connoisseurs","Interlude Man EDP 100ml"),
("fragrances","Clive Christian"):("No.1 · $800","Ultra-luxury crown-bottle collectors","No.1 Masculine Perfume"),
("fragrances","Frederic Malle"):("Portrait of a Lady · $325","Intellectual perfume lovers who follow master noses","Portrait of a Lady EDP 100ml"),
("fragrances","Nishane"):("Hacivat EDP · $200","Aventus-inspired niche seekers on a relative budget","Hacivat Extrait 100ml"),
("fragrances","Tiziana Terenzi"):("Kirke EDP · $280","Italian artisanal niche fragrance collectors","Kirke Extrait 100ml"),
("fragrances","Bond No. 9"):("Scent of Peace · $350","NYC borough-scent collectors","Scent of Peace for Him EDP"),
("fragrances","Louis Vuitton"):("Imagination EDP · $275","Luxury fashion house fragrance enthusiasts","Imagination EDP 100ml"),
("fragrances","Trudon"):("Bruma EDP · $330","French candle royalty fans who want haute parfumerie","Bruma EDP"),
("fragrances","Memo Paris"):("African Leather EDP · $280","Exotic travel-inspired niche collectors","African Leather EDP 75ml"),
("fragrances","Serge Lutens"):("Chergui EDP · $160","Intellectual French niche fragrance connoisseurs","Chergui EDP 50ml"),

# ═══════════════════════════════════════════
# SHOES (60 brands)
# ═══════════════════════════════════════════
("shoes","Converse"):("Chuck Taylor · $60","Everyone — the universal casual sneaker","Chuck Taylor All Star"),
("shoes","Vans"):("Old Skool · $70","Skaters, creatives, and casual cool wearers","Old Skool sneaker"),
("shoes","Skechers"):("Go Walk · $70","Comfort-first walkers and older demographics","Go Walk 7"),
("shoes","Aldo"):("Oxford shoe · $90","Guys buying affordable dress shoes for an event","Leather cap-toe oxford"),
("shoes","Steve Madden"):("Fenta sneaker · $80","Trendy young guys getting fashion-forward shoes cheap","Fenta slip-on sneaker"),
("shoes","Crocs"):("Classic Clog · $50","People who've fully embraced comfort over looks","Classic Clog"),
("shoes","Puma"):("Suede Classic · $75","Retro sneaker fans and casual sporty wearers","Suede Classic XXI"),
("shoes","Reebok"):("Club C 85 · $75","Retro tennis sneaker fans","Club C 85 Vintage"),
("shoes","FILA"):("Disruptor 2 · $65","Chunky sneaker enthusiasts and retro fans","Disruptor 2"),
("shoes","Hush Puppies"):("Jester oxford · $70","Comfort-seeking office workers","Jester Oxford"),
("shoes","Bruno Marc"):("Derby shoe · $40","Amazon budget dress-shoe buyers","Classic derby shoe"),
("shoes","Nike (Entry)"):("Air Force 1 · $110","Everyone — the most iconic sneaker silhouette","Air Force 1 '07"),
("shoes","Adidas (Entry)"):("Stan Smith · $100","Clean white sneaker seekers everywhere","Stan Smith"),
("shoes","Cole Haan"):("GrandPrø Topspin · $130","Business-casual guys who want sneaker comfort in a dress shoe","GrandPrø Topspin sneaker"),
("shoes","Clarks"):("Desert Boot · $140","Casual boot wearers who appreciate British heritage","Original Desert Boot"),
("shoes","Dr. Martens"):("1460 Boot · $170","Punk, grunge, and subculture wearers","1460 smooth leather boot"),
("shoes","New Balance"):("990v6 · $200","Dad-shoe enthusiasts and fashion-forward sneakerheads","990v6 Made in USA"),
("shoes","ECCO"):("ST.1 Hybrid · $200","European comfort-first walkers who need all-day wear","ST.1 Hybrid derby"),
("shoes","Johnston & Murphy"):("Conard cap-toe · $175","Corporate guys buying reliable office shoes","Conard cap-toe oxford"),
("shoes","Timberland"):("6-Inch Premium · $200","Hip-hop culture and rugged outdoor-casual wearers","6-Inch Premium waterproof boot"),
("shoes","Thursday Boots"):("Captain · $200","Boot enthusiasts who want real leather under $200","Captain lace-up boot"),
("shoes","Beckett Simonon"):("Dean oxford · $200","Patient shoppers who pre-order for factory-direct savings","Dean oxford"),
("shoes","Meermin"):("101198 oxford · $200","Budget Goodyear-welt enthusiasts","Mallorca-made cap-toe oxford"),
("shoes","Red Wing"):("Iron Ranger · $350","Heritage boot fans and workwear enthusiasts","Iron Ranger 8111"),
("shoes","Blundstone"):("Original 500 · $200","Pull-on boot lovers from tradespeople to hipsters","Original 500"),
("shoes","Birkenstock"):("Boston clog · $160","Comfort-first wearers and Normcore fashion adopters","Boston soft footbed clog"),
("shoes","ON Running"):("Cloudmonster · $170","Performance runners and athleisure crossover wearers","Cloudmonster running shoe"),
("shoes","HOKA"):("Bondi 8 · $165","Ultra-cushion runners and healthcare workers","Bondi 8"),
("shoes","Allbirds"):("Tree Runner · $98","Eco-conscious Silicon Valley types","Tree Runner"),
("shoes","Veja"):("Campo · $155","Eco-conscious European sneaker wearers","Campo Chromefree"),
("shoes","Nike (Premium)"):("Air Jordan 1 · $180","Sneaker collectors and basketball culture","Air Jordan 1 Retro High OG"),
("shoes","Allen Edmonds"):("Park Avenue · $395","American corporate executives and suit-wearers","Park Avenue cap-toe oxford"),
("shoes","Alden"):("403 Indy Boot · $650","Heritage menswear enthusiasts and Indiana Jones fans","403 Indy Boot"),
("shoes","Carmina"):("Adelaide oxford · $450","European Goodyear-welt enthusiasts","Adelaide wholecut oxford"),
("shoes","Grant Stone"):("Diesel boot · $360","Quality-obsessed boot enthusiasts who want value","Diesel boot"),
("shoes","Paraboot"):("Michael derby · $500","French chunky-sole fans — the original lug sole","Michael Lis Marron derby"),
("shoes","Tricker's"):("Stow boot · $650","British country boot fans and heritage enthusiasts","Stow brogue boot"),
("shoes","Grenson"):("Archie brogue · $400","British boot fans who want fashion-forward heritage","Archie brogue"),
("shoes","Viberg"):("Service Boot · $700","Boot-obsessed Reddit and forum guys","Service Boot 2030 last"),
("shoes","Common Projects"):("Achilles Low · $450","Minimalist sneaker purists who want THE white sneaker","Achilles Low in white"),
("shoes","Golden Goose"):("Superstar · $530","Distressed-luxury sneaker fans","Superstar sneaker"),
("shoes","Magnanni"):("Cap-toe oxford · $400","Spanish leather shoe enthusiasts","Cap-toe oxford"),
("shoes","Koio"):("Capri Triple White · $280","Common Projects alternative seekers at a lower price","Capri Triple White sneaker"),
("shoes","RM Williams"):("Craftsman boot · $500","Australian Chelsea boot devotees","Craftsman Chelsea boot"),
("shoes","Church's"):("Shannon derby · $700","British boardroom shoe wearers","Shannon derby"),
("shoes","Crockett & Jones"):("Hallam oxford · $750","English bench-made shoe connoisseurs","Hallam cap-toe oxford"),
("shoes","Santoni"):("Double monk · $900","Italian hand-finished shoe lovers","Double-buckle monk strap"),
("shoes","Salvatore Ferragamo"):("Gancini loafer · $750","Italian luxury shoe devotees","Gancini bit loafer"),
("shoes","Gucci"):("Horsebit loafer · $850","Fashion-forward luxury buyers and status symbol seekers","1953 Horsebit loafer"),
("shoes","Prada"):("Chocolate loafer · $1,100","Fashion-intellectual luxury shoe buyers","Chocolate brushed-leather loafer"),
("shoes","Tod's"):("Gommino driving shoe · $500","Italian casual-luxury guys — aperitivo crowd","Gommino driving shoe"),
("shoes","Bottega Veneta"):("Lug Chelsea boot · $1,200","Stealth-wealth fashion insiders","Lug Chelsea boot"),
("shoes","Christian Louboutin"):("Louis Junior · $950","Red-sole devotees and bold luxury dressers","Louis Junior flat sneaker"),
("shoes","John Lobb (RTW)"):("City II oxford · $1,600","English bench-made RTW connoisseurs","City II oxford"),
("shoes","Edward Green"):("Chelsea · $1,800","The pinnacle of English shoemaking — connoisseurs","Chelsea cap-toe oxford"),
("shoes","Gaziano & Girling"):("Deco oxford · $1,900","Bespoke-adjacent English shoe collectors","Deco wholecut oxford"),
("shoes","Berluti"):("Alessandro loafer · $2,000","Patina-art shoe collectors — Venetian leather","Alessandro Démesure loafer"),
("shoes","George Cleverley"):("Anthony loafer · $1,500","Bespoke English shoemaking purists","Anthony loafer"),
("shoes","John Lobb Bespoke"):("Bespoke oxford · $5,000+","Ultra-elite bespoke shoe collectors","Full bespoke oxford"),
("shoes","Stefano Bemer"):("Bespoke oxford · $4,000+","Florentine bespoke shoe connoisseurs","Full bespoke oxford"),

# ═══════════════════════════════════════════
# EYEWEAR (63 brands)
# ═══════════════════════════════════════════
("eyewear","Zenni Optical"):("Rectangle frame · $20","Budget online eyewear shoppers","Rectangle frame with blue-light filter"),
("eyewear","EyeBuyDirect"):("Classic acetate · $30","Value online shoppers who want variety","Classic acetate rectangle"),
("eyewear","Firmoo"):("Round frame · $25","First-time online glasses buyers","Round acetate frame"),
("eyewear","GlassesUSA"):("Full-rim frame · $35","Online deal hunters who want designer-look frames","Full-rim rectangle frame"),
("eyewear","Lenskart"):("Air Flex frame · $30","Budget-conscious shoppers in global markets","Air Flex rectangle frame"),
("eyewear","Warby Parker"):("Durand frame · $95","Millennial DTC brand loyalists who like trying on at home","Durand acetate frame"),
("eyewear","Pair Eyewear"):("Base frame + tops · $60","Fun-seeking glasses wearers who swap top frames","Base frame with interchangeable tops"),
("eyewear","ROKA"):("Barton titanium · $230","Athletes who need lightweight performance eyewear","Barton titanium frame"),
("eyewear","Felix Gray"):("Nash blue-light · $95","Screen workers concerned about blue light","Nash blue-light filtering glasses"),
("eyewear","Liingo Eyewear"):("Colby frame · $60","Budget-conscious online glasses shoppers","Colby acetate frame"),
("eyewear","Ray-Ban"):("Wayfarer · $170","Everyone — the most iconic sunglasses shape","Original Wayfarer Classic"),
("eyewear","Oakley"):("Holbrook · $170","Athletes and outdoor enthusiasts","Holbrook OO9102"),
("eyewear","Persol"):("PO3019S · $300","Italian-film-inspired style seekers — Steve McQueen vibes","PO3019S folding sunglasses"),
("eyewear","Oliver Peoples"):("O'Malley · $400","Hollywood-inspired sophisticated eyewear fans","O'Malley round frame"),
("eyewear","Tom Ford"):("FT5178 · $400","Luxury fashion eyewear seekers","FT5178 square frame"),
("eyewear","Maui Jim"):("Peahi · $280","Outdoor enthusiasts who want superior lens quality","Peahi wrap sunglasses"),
("eyewear","Montblanc"):("MB0101O · $300","Business professionals who want subtle luxury","MB0101O round frame"),
("eyewear","Cazal"):("Legends 607 · $500","Bold, maximalist eyewear fans — hip-hop heritage","Legends 607/3"),
("eyewear","ic! berlin"):("Sheet metal frame · $450","German engineering enthusiasts — screwless hinges","Sheet metal rectangle frame"),
("eyewear","Moscot"):("Lemtosh · $300","NYC heritage eyewear fans — Lower East Side since 1915","Lemtosh round frame"),
("eyewear","Garrett Leight"):("Kinney · $340","California-cool lifestyle eyewear seekers","Kinney round frame"),
("eyewear","Mr. Leight"):("Crosby · $450","LA luxury eyewear enthusiasts","Crosby C round frame"),
("eyewear","Barton Perreira"):("Ivy · $450","Handcrafted Japanese-made eyewear connoisseurs","Ivy round frame"),
("eyewear","Cutler and Gross"):("0772 · $450","British fashion-forward eyewear fans","0772 round frame"),
("eyewear","Mykita"):("Lite acetate · $600","German design-and-tech eyewear enthusiasts","Lite acetate round frame"),
("eyewear","Gentle Monster"):("Dreamer Hoff · $280","K-pop and Asian fashion-influenced eyewear fans","Dreamer Hoff sunglasses"),
("eyewear","DITA"):("Flight 006 · $700","Luxury titanium eyewear connoisseurs","Flight 006 aviator"),
("eyewear","Lindberg"):("Air Titanium · $600","Ultra-lightweight Danish design purists","Air Titanium rimless frame"),
("eyewear","Matsuda"):("M3058 · $800","Japanese artisanal eyewear collectors","M3058 round frame"),
("eyewear","Thom Browne"):("TB-011 · $700","Prep-meets-avant-garde fashion eyewear fans","TB-011 round frame"),
("eyewear","Cartier"):("Panthère · $900","Ultra-luxury status eyewear seekers","Panthère de Cartier frame"),
("eyewear","Chrome Hearts"):("Cross-motif frame · $1,200","Rock-and-roll luxury eyewear — Gothic excess","Cross-motif frame"),
("eyewear","Jacques Marie Mage"):("Zephirin · $900","Limited-edition eyewear collectors and fashion insiders","Zephirin 47 round frame"),
("eyewear","Maison Bonnet"):("Bespoke frame · $2,000+","Parisian bespoke eyewear — ultimate personalization","Bespoke acetate frame"),

# ═══════════════════════════════════════════
# BAGS & LUGGAGE (25 brands)
# ═══════════════════════════════════════════
("bags","Amazon Basics"):("Travel backpack · $35","Prime shoppers who want functional bags cheap","Travel laptop backpack"),
("bags","JanSport"):("Right Pack · $60","Students and casual daypack users","Right Pack backpack"),
("bags","Herschel Supply"):("Little America · $100","Urban commuters with retro-adventure aesthetic","Little America backpack"),
("bags","Fjällräven"):("Kånken · $80","Scandinavian-minimalist style adopters","Kånken Classic"),
("bags","North Face"):("Borealis · $100","Outdoor-adjacent students and commuters","Borealis backpack"),
("bags","Samsonite"):("Freeform 21\" · $170","Frequent travelers who want reliable luggage","Freeform 21\" carry-on spinner"),
("bags","Away"):("The Carry-On · $275","DTC-savvy millennial travelers","The Carry-On suitcase"),
("bags","Aer"):("Travel Pack 3 · $250","Digital nomads and one-bag travelers","Travel Pack 3"),
("bags","Bellroy"):("Classic Backpack · $150","Organized minimalists and EDC enthusiasts","Classic Backpack Plus"),
("bags","Peak Design"):("Everyday Backpack · $280","Photographers and tech workers who need modularity","Everyday Backpack 20L"),
("bags","Côte&Ciel"):("Isar backpack · $350","Design-forward urban commuters","Isar M rucksack"),
("bags","Filson"):("Original Briefcase · $350","Heritage workwear enthusiasts and rugged professionals","Original Briefcase"),
("bags","Tumi"):("Alpha Bravo · $500","Corporate road warriors and frequent flyers","Alpha Bravo Sheppard briefcase"),
("bags","Troubadour"):("Featherweight briefcase · $400","Modern professionals who want sleek, lightweight bags","Featherweight Briefcase"),
("bags","Rimowa"):("Original Cabin · $1,275","Luxury travelers and luggage connoisseurs","Original Cabin aluminum suitcase"),
("bags","Louis Vuitton"):("Keepall 50 · $2,100","Luxury travelers and monogram-culture enthusiasts","Keepall Bandoulière 50"),
("bags","Globe-Trotter"):("Original 20\" trolley · $1,200","Heritage luggage collectors — British-made since 1897","Original 20\" trolley case"),
("bags","Montblanc"):("Sartorial briefcase · $900","Luxury business professionals and pen-brand loyalists","Sartorial leather briefcase"),
("bags","Patagonia"):("Black Hole 25L · $100","Outdoor adventurers who need a tough daypack","Black Hole Pack 25L"),
("bags","Osprey"):("Farpoint 40 · $170","Backpackers and adventure travelers","Farpoint 40 travel pack"),
("bags","Coach"):("Charter backpack · $450","Accessible luxury shoppers and outlet deal hunters","Charter leather backpack"),
("bags","Briggs & Riley"):("Baseline carry-on · $600","Frequent business travelers who want lifetime warranty","Baseline domestic carry-on"),
("bags","Mystery Ranch"):("2-Day Assault · $200","Military and outdoor professionals","2-Day Assault Pack"),
("bags","Goyard"):("Boeing 55 · $3,500","Ultra-luxury travelers — old-money discreet status","Boeing 55 travel bag"),
("bags","Gucci"):("GG carry-on · $2,500","Fashion-forward luxury travelers and logo enthusiasts","GG Supreme carry-on"),

# ═══════════════════════════════════════════
# SKINCARE (20 brands)
# ═══════════════════════════════════════════
("skincare","CeraVe"):("Moisturizing Cream · $16","Dermatologist-recommended skincare beginners — everyone","Moisturizing Cream 16oz"),
("skincare","Cetaphil"):("Daily Facial Cleanser · $12","Sensitive-skin guys who want gentle basics","Daily Facial Cleanser"),
("skincare","Nivea"):("Men Creme · $5","European guys who want simple, affordable moisturizer","Men Creme tin"),
("skincare","The Ordinary"):("Niacinamide 10% · $6","Skincare nerds who want active ingredients cheap","Niacinamide 10% + Zinc 1% serum"),
("skincare","Paula's Choice"):("BHA Exfoliant · $33","Ingredient-educated skincare enthusiasts","2% BHA Liquid Exfoliant"),
("skincare","Bulldog"):("Original Moisturiser · $9","Guys who want a simple, no-fuss men's skincare line","Original Moisturiser"),
("skincare","Jack Black"):("Double-Duty Face Moisturizer · $33","Active guys who want SPF in their daily moisturizer","Double-Duty Face Moisturizer SPF 20"),
("skincare","Kiehl's"):("Facial Fuel · $35","Department store skincare shoppers who like heritage brands","Facial Fuel Energizing Moisturizer"),
("skincare","Clinique"):("For Men moisturizer · $38","Department store skincare buyers — clinical and reliable","Clinique For Men Maximum Hydrator"),
("skincare","SkinCeuticals"):("C E Ferulic · $182","Results-driven skincare obsessives who invest in serums","C E Ferulic vitamin C serum"),
("skincare","Aesop"):("Parsley Seed cleanser · $45","Design-conscious guys who want luxury minimalist skincare","Parsley Seed Facial Cleanser"),
("skincare","La Mer"):("Crème de la Mer · $200","Ultra-luxury skincare devotees and status buyers","Crème de la Mer moisturizer"),
("skincare","Lab Series"):("Daily Rescue Energizing Gel · $45","Men-specific skincare seekers at department stores","Daily Rescue Energizing Gel Cream"),
("skincare","Drunk Elephant"):("Protini Polypeptide · $68","Skincare ingredient geeks who want clean formulas","Protini Polypeptide Cream"),
("skincare","Harry's"):("Face Wash · $8","DTC shaving brand loyalists who add skincare","Face Wash with peppermint"),
("skincare","Dove Men+Care"):("Face Lotion · $8","Drugstore guys who want something better than nothing","Hydrate+ Face Lotion"),
("skincare","Lumin"):("Charcoal cleanser · $20","DTC-subscribing guys who want a simple men's routine","Dark Circle Defense Balm"),
("skincare","Duke Cannon"):("Standard Issue Face Lotion · $14","Masculine-branding guys who like military-themed grooming","Standard Issue Face Lotion"),
("skincare","Brickell"):("Daily Essential Face Moisturizer · $35","Natural-ingredient men's skincare seekers","Daily Essential Face Moisturizer"),
("skincare","Tom Ford"):("Exfoliating Energy Scrub · $62","Luxury grooming enthusiasts who want the Tom Ford touch","Exfoliating Energy Scrub"),

# ═══════════════════════════════════════════
# HAIRCARE (13 brands)
# ═══════════════════════════════════════════
("haircare","American Crew"):("Fiber · $18","Barbers' go-to recommendation for most men","Fiber styling cream"),
("haircare","Suavecito"):("Firme Hold Pomade · $14","Pompadour and slicked-back style enthusiasts","Firme Hold Pomade"),
("haircare","Baxter of California"):("Clay Pomade · $23","Style-conscious guys who want matte, natural hold","Clay Pomade"),
("haircare","Blind Barber"):("90 Proof Pomade · $22","Barbershop-culture enthusiasts — the bar-meets-barber brand","90 Proof Pomade"),
("haircare","Kevin Murphy"):("Night Rider · $39","Salon-referred men who want premium styling","Night.Rider matte texture paste"),
("haircare","Oribe"):("Dry Texturizing Spray · $48","Luxury salon devotees who want red-carpet hair","Dry Texturizing Spray"),
("haircare","Hanz de Fuko"):("Claymation · $23","High-hold, matte-finish seekers who like edgy branding","Claymation"),
("haircare","Aveda"):("Men Pure-Formance Pomade · $28","Eco-conscious salon shoppers","Men Pure-Formance Pomade"),
("haircare","Bumble and bumble"):("Sumotech · $32","Fashion-forward guys who shop at Sephora","Sumotech styling paste"),
("haircare","Redken"):("Brews Outplay Texture Pomade · $20","Salon-referred guys who want affordable professional quality","Brews Outplay Texture Pomade"),
("haircare","Layrite"):("Super Hold Pomade · $18","Classic barbershop regulars who want water-based hold","Super Hold Pomade"),
("haircare","Uppercut Deluxe"):("Matt Pomade · $22","Australian barbershop culture fans","Matt Pomade"),
("haircare","Reuzel"):("Fiber Pomade · $17","Old-school barber enthusiasts — Dutch barbershop heritage","Fiber Pomade"),

# ═══════════════════════════════════════════
# UNDERWEAR (27 brands)
# ═══════════════════════════════════════════
("underwear","Hanes"):("Comfort Flex boxer brief · $5","Everyone — the default American underwear","Comfort Flex boxer brief"),
("underwear","Calvin Klein"):("Cotton Stretch boxer brief · $22","Guys who want the iconic waistband","Cotton Stretch boxer brief 3-pack"),
("underwear","MeUndies"):("Boxer Brief · $24","DTC subscription fans who want fun prints","MicroModal boxer brief"),
("underwear","Tommy John"):("Cool Cotton boxer brief · $32","Guys tired of bunching and riding up","Cool Cotton boxer brief"),
("underwear","Saxx"):("Vibe boxer brief · $35","Active guys who want the BallPark Pouch","Vibe boxer brief"),
("underwear","Sunspel"):("Cotton boxer · $60","English-heritage luxury basics wearers","Sea Island Cotton boxer"),
("underwear","Pair of Thieves"):("SuperFit boxer brief · $13","Target shoppers who want quality at mass-market prices","SuperFit boxer brief"),
("underwear","Polo Ralph Lauren"):("Cotton classic brief · $20","Preppy guys who buy underwear at department stores","Classic cotton boxer brief"),
("underwear","Hugo Boss"):("Stretch cotton brief · $25","European brand-conscious guys buying basics","BOSS stretch cotton boxer brief 3-pack"),
("underwear","Lacoste"):("Casual cotton stretch · $20","Lacoste loyalists extending the brand to basics","Casual cotton stretch boxer brief"),
("underwear","Nike"):("Dri-FIT boxer brief · $18","Athletes who want moisture-wicking performance","Dri-FIT Essential boxer brief"),
("underwear","Tommy Hilfiger"):("Cotton Classics brief · $18","Guys who like American-prep branding on basics","Cotton Classics boxer brief 3-pack"),
("underwear","Under Armour"):("Tech Boxerjock · $20","Performance-focused athletes and gym-goers","Tech 6\" Boxerjock"),
("underwear","Jockey"):("Classic brief · $8","Traditional guys who've worn the same brand for decades","Classic brief"),
("underwear","2(X)IST"):("Essential Contour Pouch · $16","Fashion-forward underwear shoppers","Essential Contour Pouch brief"),
("underwear","Fruit of the Loom"):("Coolzone boxer brief · $4","Budget shoppers who buy multipacks at Walmart","Coolzone boxer brief 7-pack"),
("underwear","Emporio Armani"):("Cotton stretch trunk · $30","Designer underwear seekers — the eagle logo waistband","Cotton stretch trunk 3-pack"),
("underwear","Hanro"):("Cotton Essentials · $50","Swiss-made luxury basics devotees","Cotton Essentials boxer brief"),
("underwear","CDLP"):("Boxer Brief · $45","Scandinavian minimalist underwear — Lyocell fabric fans","Boxer Brief in Lyocell"),
("underwear","Mack Weldon"):("18-Hour Jersey brief · $28","DTC-buying guys who want premium basics","18-Hour Jersey boxer brief"),
("underwear","Lululemon"):("Always In Motion brief · $34","Athleisure guys who extend Lululemon to basics","Always In Motion boxer brief"),
("underwear","Uniqlo"):("AIRism boxer brief · $10","Minimalist guys who want Japanese tech fabric cheap","AIRism boxer brief"),
("underwear","HOM"):("HO1 boxer brief · $35","French luxury underwear enthusiasts","HO1 boxer brief"),
("underwear","Derek Rose"):("Jack stretch boxer · $65","English luxury loungewear connoisseurs","Jack 1 stretch modal boxer"),
("underwear","Perry Ellis"):("Luxe stretch boxer · $12","Department store basics buyers","Luxe stretch boxer brief 3-pack"),
("underwear","Rhone"):("Everyday boxer brief · $34","Performance-meets-comfort active professionals","Everyday boxer brief"),
("underwear","Organic Basics"):("Tencel boxer brief · $35","Eco-conscious minimalists who want sustainable basics","SilverTech boxer brief"),

# ═══════════════════════════════════════════
# SOCKS (19 brands)
# ═══════════════════════════════════════════
("socks","Kirkland Signature"):("Trail sock 4-pack · $12","Costco members who know the value hack","Merino wool trail sock 4-pack"),
("socks","Bombas"):("Ankle sock · $14","DTC sock enthusiasts — buy-one-give-one fans","Ankle sock with honeycomb support"),
("socks","Darn Tough"):("Hiker Micro Crew · $24","Lifetime-warranty believers and serious hikers","Hiker Micro Crew Cushion"),
("socks","Smartwool"):("Merino Sport crew · $20","Outdoor enthusiasts who want merino versatility","Merino Sport Crew"),
("socks","Falke"):("Airport sock · $30","European dress-sock connoisseurs — German quality","Airport merino wool sock"),
("socks","Pantherella"):("Laburnum merino · $30","British dress-sock enthusiasts and tailoring fans","Laburnum merino wool sock"),
("socks","Nike"):("Everyday Cushioned crew · $7","Athletes and athleisure wearers","Everyday Cushioned crew 6-pack"),
("socks","Adidas"):("Athletic Cushioned crew · $7","Sporty guys who want brand-matching basics","Athletic Cushioned crew 6-pack"),
("socks","Gold Toe"):("Dress flat-knit crew · $5","Office guys buying basic dress socks at the drugstore","Metropolitan dress crew"),
("socks","Stance"):("Icon crew · $16","Bold pattern and design lovers who like statement socks","Icon crew sock"),
("socks","Happy Socks"):("Pattern crew · $14","Guys who like colorful, playful socks as personality pieces","Pattern crew sock"),
("socks","Polo Ralph Lauren"):("Pony crew · $12","Preppy guys who want logo socks to match","Pony embroidered crew sock"),
("socks","Under Armour"):("Performance Tech crew · $7","Athletes who want moisture-wicking sports socks","Performance Tech crew 6-pack"),
("socks","Uniqlo"):("Supima Cotton crew · $4","Minimalist basics buyers on a budget","Supima Cotton crew sock"),
("socks","Hanes"):("ComfortBlend crew · $3","Budget multipack buyers at big-box stores","ComfortBlend crew 6-pack"),
("socks","Marcoliani"):("Pima cotton crew · $30","Italian luxury dress-sock collectors","Pima cotton mid-calf"),
("socks","Corgi"):("Welsh cashmere blend · $45","British heritage sock enthusiasts — Welsh-made","Welsh cashmere blend sock"),
("socks","Burlington"):("Edinburgh argyle · $22","Classic argyle and pattern sock wearers","Edinburgh argyle knee-high"),
("socks","Pair of Thieves"):("Cushion Crew · $7","Target shoppers who want performance at mass-market price","Cushion Crew sock"),
}

# ═══════════════════════════════════════════
# WINTER overrides (key brands only — 319 total, many are cross-listed)
# ═══════════════════════════════════════════
# Winter uses (guide, name, cat) for duplicates
WINTER = {
# Outerwear
("winter","The North Face","ow"):("Nuptse jacket · $280","Everyone who needs a warm puffer — from hikers to students","1996 Retro Nuptse jacket"),
("winter","Patagonia","ow"):("Nano Puff · $250","Outdoor enthusiasts and eco-conscious urbanites","Nano Puff jacket"),
("winter","Arc'teryx","ow"):("Beta AR jacket · $600","Mountain athletes and urban techwear fans","Beta AR Gore-Tex jacket"),
("winter","Canada Goose","ow"):("Expedition Parka · $1,350","Cold-climate city professionals and extreme-weather prep","Expedition Parka"),
("winter","Moncler","ow"):("Maya jacket · $1,500","Luxury après-ski crowd and fashion-forward city dwellers","Maya short down jacket"),
("winter","Columbia","ow"):("Bugaboo II jacket · $120","Budget outdoor families and casual winter dressers","Bugaboo II Interchange jacket"),
("winter","Woolrich","ow"):("Arctic Parka · $600","Heritage outerwear fans who want American-made warmth","Arctic Parka"),
("winter","Mackage","ow"):("Edward coat · $900","Cold-weather urbanites who want sharp tailored outerwear","Edward down coat"),
("winter","Barbour","ow"):("Beaufort waxed jacket · $500","British countryside types and anglophile city dwellers","Beaufort waxed jacket"),
("winter","Filson","ow"):("Mackinaw Cruiser · $450","Outdoorsmen and heritage workwear enthusiasts","Mackinaw Cruiser"),
("winter","Herno","ow"):("Laminar down jacket · $900","Italian luxury outerwear connoisseurs","Laminar Gore-Tex down jacket"),
("winter","Schott NYC","ow"):("N-3B parka · $400","Military jacket fans and cold-weather purists","N-3B Snorkel Parka"),
("winter","Alpha Industries","ow"):("N-3B parka · $200","Military-inspired fashion fans","N-3B Slim Fit parka"),
("winter","Stone Island","ow"):("Crinkle Reps jacket · $700","European football casuals and techwear fans","Crinkle Reps down jacket"),
("winter","Moose Knuckles","ow"):("3Q jacket · $900","Bold Canadian cold-weather flex","3Q jacket"),
("winter","Parajumpers","ow"):("Kodiak parka · $1,200","Cold-weather guys who want Italian-designed technical luxury","Kodiak masterpiece parka"),
("winter","Belstaff","ow"):("Trialmaster jacket · $1,100","British motorcycle heritage fans","Trialmaster waxed jacket"),
("winter","Nobis","ow"):("Heritage parka · $900","Canadian technical parka seekers","Heritage Yatesy parka"),
# Knitwear
("winter","Luca Faloni","kn"):("Cashmere crewneck · $290","Italian cashmere DTC fans who want value","Pure cashmere crewneck"),
("winter","John Smedley","kn"):("Lundy polo · $225","Fine-gauge English knitwear purists","Lundy cotton polo"),
("winter","Sunspel","kn"):("Merino crewneck · $200","English-heritage minimalists","Merino wool crewneck"),
("winter","Naadam","kn"):("Mongolian cashmere crewneck · $125","DTC cashmere seekers who want ethical sourcing","Essential $75 cashmere crewneck"),
("winter","Johnstons of Elgin","kn"):("Cashmere crewneck · $350","Scottish cashmere purists","Classic cashmere crewneck"),
# Boots
("winter","Sorel","bt"):("Caribou boot · $170","Cold-weather commuters who need waterproof warmth","Caribou waterproof boot"),
("winter","Blundstone","bt"):("Thermal boot · $230","Pull-on boot fans who want winter insulation","Thermal Chelsea boot"),
("winter","Timberland","bt"):("6-Inch Premium · $200","Rugged-casual winter boot wearers","6-Inch Premium waterproof boot"),
("winter","Red Wing Heritage","bt"):("Iron Ranger · $350","Heritage boot collectors who wear year-round","Iron Ranger 8111"),
("winter","Danner","bt"):("Bull Run · $230","Pacific Northwest hikers and work-boot enthusiasts","Bull Run Moc Toe"),
# Base layers
("winter","Smartwool","bl"):("250 Baselayer · $95","Outdoor athletes who want merino temperature regulation","Merino 250 Baselayer Crew"),
("winter","Icebreaker","bl"):("200 Oasis crew · $90","Merino purists from New Zealand wool","200 Oasis merino crew"),
# Accessories
("winter","Hestra","ac"):("Elk leather glove · $130","Swedish handcraft glove fans — alpine and urban","Elk leather glove"),
("winter","Dents","ac"):("Leather driving glove · $150","British heritage leather glove connoisseurs","Bath cashmere-lined glove"),
("winter","Drake's","ac"):("Wool scarf · $175","British Ivy menswear enthusiasts","Wool-cashmere scarf"),
# General winter overrides (by name only, no cat)
("winter","Eddie Bauer"):("StratusTherm Down Jacket · $200","Suburban families who need reliable, affordable warmth","StratusTherm Down Jacket"),
("winter","L.L.Bean"):("Bean Boot · $140","New England outdoorsy types — the original duck boot","Bean Boot"),
("winter","Carhartt WIP"):("Michigan Chore Coat · $250","Streetwear fans who want workwear with fashion cred","Michigan Chore Coat"),
("winter","J.Crew"):("Ludlow topcoat · $350","East Coast prepsters stepping up their winter game","Ludlow topcoat in wool-cashmere"),
("winter","COS"):("Oversized puffer · $200","Scandinavian-minimalist urban professionals","Oversized padded puffer"),
("winter","Brunello Cucinelli"):("Cashmere down parka · $5,000","Ultra-wealthy quiet luxury — Italian alpine chic","Cashmere-panel down parka"),
("winter","Loro Piana"):("Storm System jacket · $3,500","Ultra-elite cold-weather luxury — Italian cashmere outdoors","Storm System cashmere jacket"),
("winter","Zegna"):("Oasi cashmere jacket · $3,000","Italian luxury cold-weather business travelers","Oasi cashmere padded jacket"),
("winter","Burberry"):("Quilted barn jacket · $1,400","British heritage luxury cold-weather dressers","Quilted barn jacket"),
}

# ═══════════════════════════════════════════
# KNITWEAR overrides (key brands — 186 total)
# ═══════════════════════════════════════════
KNITWEAR = {
("knitwear","Luca Faloni"):("Cashmere crewneck · $290","Italian DTC cashmere fans who want artisanal quality at fair prices","Pure cashmere crewneck sweater"),
("knitwear","Gran Sasso"):("Merino polo · $200","Italian knitwear connoisseurs — factory supplies luxury houses","Merino wool polo sweater"),
("knitwear","Drumohr"):("Cashmere crewneck · $400","Heritage Italian knitwear fans — since 1770","Cashmere crewneck"),
("knitwear","Fedeli"):("Cashmere-silk blend · $500","Ultra-fine Italian cashmere devotees","Cashmere-silk crewneck"),
("knitwear","Malo"):("Cashmere turtleneck · $600","Italian cashmere purists who want the softest fibers","Cashmere turtleneck"),
("knitwear","Johnstons of Elgin"):("Cashmere crewneck · $350","Scottish heritage cashmere purists","Classic cashmere crewneck"),
("knitwear","John Smedley"):("Lundy polo · $225","Fine-gauge English knitwear devotees since 1784","Lundy long-sleeve polo"),
("knitwear","William Lockie"):("Lambswool crewneck · $200","Scottish lambswool and cashmere traditionalists","Lambswool crewneck"),
("knitwear","N.Peal"):("007 crew · $300","James Bond cashmere fans — the actual Bond supplier","007 cashmere crewneck"),
("knitwear","Begg x Co"):("Cashmere scarf · $200","Scottish cashmere accessory connoisseurs","Cashmere scarf"),
("knitwear","Barrie"):("Cashmere cardigan · $600","Chanel's cashmere supplier — Scottish ultra-luxury","Cashmere V-neck cardigan"),
("knitwear","Pringle of Scotland"):("Argyle sweater · $300","Scottish heritage knitwear fans — invented the argyle","Argyle intarsia crewneck"),
("knitwear","Brora"):("Cashmere jumper · $250","Scottish Highlands cashmere fans","Cashmere crewneck jumper"),
("knitwear","Sunspel"):("Merino crewneck · $200","English-heritage minimalists who want fine-gauge basics","Fine-gauge merino crewneck"),
("knitwear","Inis Meáin"):("Aran cardigan · $400","Artisanal Irish knitwear collectors — from the Aran Islands","Aran cable-knit cardigan"),
("knitwear","Dale of Norway"):("Setesdal sweater · $250","Norwegian pattern knitting enthusiasts","Setesdal unisex sweater"),
("knitwear","Devold"):("Nansen sweater · $200","Norwegian outdoor heritage fans","Nansen wool crew sweater"),
("knitwear","Loro Piana"):("Baby Cashmere crewneck · $2,000","Ultra-elite cashmere connoisseurs — the finest fibers exist","Baby Cashmere crewneck"),
("knitwear","Brunello Cucinelli"):("Cashmere crewneck · $1,500","Quiet luxury tech billionaires and old money","Cashmere crewneck sweater"),
("knitwear","Theory"):("Wool crewneck · $200","NYC professionals who want clean office-ready knits","Crewneck in wool"),
("knitwear","Reiss"):("Merino zip-neck · $175","London-influenced professionals","Merino zip-neck sweater"),
("knitwear","Todd Snyder"):("Italian merino polo · $198","American menswear enthusiasts who read blogs","Italian merino polo sweater"),
("knitwear","Vince"):("Cashmere crewneck · $345","Quiet luxury devotees in coastal cities","Cashmere crewneck"),
("knitwear","A.P.C."):("Merino crewneck · $230","Parisian minimalists who want clean, unfussy knits","Merino wool crewneck"),
("knitwear","AMI Paris"):("Ami de Coeur sweater · $350","Parisian guys who want friendly, non-intimidating luxury","Ami de Coeur embroidered crewneck"),
("knitwear","Acne Studios"):("Face patch sweater · $350","Stockholm art-school grads","Face patch wool crewneck"),
("knitwear","Norse Projects"):("Sigfred lambswool · $175","Scandinavian design fans","Sigfred lambswool crewneck"),
("knitwear","COS"):("Merino crewneck · $89","Minimalists who want clean knitwear at accessible prices","Pure merino crewneck"),
("knitwear","Polo Ralph Lauren"):("Cable-knit cotton sweater · $125","Preppy Americana guys","Cable-knit cotton crewneck"),
("knitwear","BOSS"):("Wool-blend crewneck · $150","European corporate professionals","Slim-fit wool crewneck"),
("knitwear","Brooks Brothers"):("Supima cotton V-neck · $90","Traditional American dressers","Supima cotton V-neck sweater"),
("knitwear","Uniqlo"):("Extra Fine Merino crewneck · $40","Budget-conscious guys who want merino wool cheap","Extra Fine Merino crewneck"),
("knitwear","J.Crew"):("Cashmere crewneck · $120","East Coast prepsters","Everyday cashmere crewneck"),
("knitwear","Banana Republic"):("Merino V-neck · $80","Young professionals building a wardrobe","Italian merino V-neck"),
("knitwear","Club Monaco"):("Cashmere crewneck · $200","Young professionals who want quiet, refined basics","Cashmere crewneck"),
("knitwear","AllSaints"):("Mode merino crew · $130","British rock-edgy guys","Mode merino crewneck"),
("knitwear","Massimo Dutti"):("Wool-blend cardigan · $100","European-leaning professionals","Wool-blend shawl cardigan"),
("knitwear","Stone Island"):("Compass badge sweater · $350","European football casuals and techwear fans","Compass badge wool crewneck"),
("knitwear","Missoni"):("Zigzag knit polo · $600","Italian pattern-maximalist fashion insiders","Zigzag-knit polo"),
("knitwear","Thom Browne"):("4-Bar cardigan · $1,200","Prep-meets-avant-garde fashion insiders","4-Bar classic cardigan"),
("knitwear","Prada"):("Re-Nylon knit polo · $1,200","Fashion intellectuals and Italian luxury minimalists","Re-Nylon triangle logo knit"),
("knitwear","Gucci"):("GG jacquard sweater · $1,500","Logo-culture luxury enthusiasts","GG jacquard wool crewneck"),
("knitwear","Zara"):("Wool-blend crewneck · $40","Budget-conscious trend followers","Wool-blend crewneck sweater"),
("knitwear","H&M"):("Fine-knit polo · $20","Students who want cheap knitwear basics","Fine-knit polo sweater"),
("knitwear","Gap"):("Cotton crewneck · $35","Casual American basics shoppers","Cotton crewneck sweater"),
("knitwear","NAADAM"):("Mongolian cashmere crew · $125","DTC cashmere seekers who want ethical sourcing","Essential cashmere crewneck"),
("knitwear","Quince"):("Mongolian cashmere crew · $50","Value-driven DTC shoppers who want luxury fabrics cheap","Mongolian cashmere crewneck"),
("knitwear","Falconeri"):("Cashmere V-neck · $200","Italian DTC cashmere fans","Ultrafine cashmere V-neck"),
("knitwear","Asket"):("Merino sweater · $125","Sustainable-fashion minimalists who want one-of-each","Merino sweater"),
("knitwear","Drake's"):("Shaggy Dog · $325","British Ivy menswear enthusiasts","Shaggy Dog Shetland crewneck"),
("knitwear","Filson"):("Guide Sweater · $175","Heritage workwear enthusiasts","Guide Sweater"),
("knitwear","Pendleton"):("Shetland crewneck · $100","Pacific NW heritage fans","Shetland crewneck sweater"),
("knitwear","Barbour"):("Tisbury crewneck · $130","British countryside types","Tisbury crewneck sweater"),
("knitwear","Armor-Lux"):("Breton stripe · $80","French naval heritage fans","Breton stripe marinière"),
("knitwear","Saint James"):("Guildo breton · $90","French coastal heritage fans — the original Breton","Guildo breton stripe"),
("knitwear","Iron Heart"):("Heavy knit crew · $250","Japanese denim heads who want indestructible knits","Heavy knit crewneck"),
("knitwear","Fred Perry"):("Classic merino crew · $130","Mod-influenced British casual dressers","Classic merino crewneck"),
("knitwear","Lacoste"):("Wool V-neck · $125","Tennis fans and European smart-casual dressers","Wool V-neck sweater"),
}

# ═══════════════════════════════════════════
# AUTO-GENERATION TEMPLATES
# ═══════════════════════════════════════════

# Default items by guide + category
DEFAULT_ITEMS = {
    "clothing": "Core piece",
    "watches": "Signature watch",
    "fragrances": "Signature scent",
    "shoes": "Signature shoe",
    "eyewear": "Signature frame",
    "bags": "Signature bag",
    "skincare": "Hero product",
    "haircare": "Best-selling product",
    "underwear": "Core brief",
    "socks": "Core sock",
}

WINTER_CAT_ITEMS = {
    "kn": "Core knit",
    "ow": "Signature jacket",
    "ac": "Winter accessory",
    "bt": "Winter boot",
    "tr": "Cold-weather trouser",
    "bl": "Base layer piece",
}

KNIT_CAT_ITEMS = {
    "ip": "Signature knit",
    "sb": "Heritage knit",
    "ul": "Luxury knit",
    "pc": "Core knit",
    "ct": "Tailored knit",
    "hr": "Heritage knit",
    "nw": "Nordic knit",
    "cd": "Cashmere piece",
    "ma": "Core knit",
    "dl": "Designer knit",
}

# Price midpoints by guide + tier
PRICE_MID = {
    ("clothing",1): 35, ("clothing",2): 90, ("clothing",3): 250, ("clothing",4): 550, ("clothing",5): 1200,
    ("watches",1): 100, ("watches",2): 500, ("watches",3): 2500, ("watches",4): 10000, ("watches",5): 40000,
    ("fragrances",1): 15, ("fragrances",2): 65, ("fragrances",3): 110, ("fragrances",4): 250, ("fragrances",5): 450,
    ("shoes",1): 65, ("shoes",2): 180, ("shoes",3): 400, ("shoes",4): 900, ("shoes",5): 2500,
    ("eyewear",1): 50, ("eyewear",2): 250, ("eyewear",3): 450, ("eyewear",4): 700, ("eyewear",5): 1500,
    ("winter",1): 40, ("winter",2): 120, ("winter",3): 300, ("winter",4): 700, ("winter",5): 2000,
    ("bags",1): 35, ("bags",2): 100, ("bags",3): 250, ("bags",4): 500, ("bags",5): 1500,
    ("skincare",1): 12, ("skincare",2): 25, ("skincare",3): 40, ("skincare",4): 100, ("skincare",5): 150,
    ("haircare",1): 10, ("haircare",2): 18, ("haircare",3): 25, ("haircare",4): 35, ("haircare",5): 48,
    ("underwear",1): 8, ("underwear",2): 22, ("underwear",3): 35, ("underwear",4): 50, ("underwear",5): 65,
    ("socks",1): 5, ("socks",2): 14, ("socks",3): 22, ("socks",4): 30, ("socks",5): 45,
    ("knitwear",1): 30, ("knitwear",2): 100, ("knitwear",3): 250, ("knitwear",4): 450, ("knitwear",5): 1200,
}

# Who-wears templates by tier
TIER_WHO = {
    1: "Budget-conscious everyday shoppers",
    2: "Quality-seeking mid-range buyers",
    3: "Style-conscious professionals stepping up",
    4: "Luxury-aware connoisseurs",
    5: "Ultra-luxury collectors and connoisseurs",
}


def auto_price(guide_id, brand, cat):
    """Generate price anchor from tier and category."""
    price = PRICE_MID.get((guide_id, brand["tier"]), 100)
    if guide_id == "winter":
        item = WINTER_CAT_ITEMS.get(cat, "Winter piece")
    elif guide_id == "knitwear":
        item = KNIT_CAT_ITEMS.get(cat, "Core knit")
    else:
        item = DEFAULT_ITEMS.get(guide_id, "Core piece")
    return f"{item} · ${price:,}"


def auto_who(brand, guide_id):
    """Generate who_wears from audience field."""
    aud = brand.get("audience", "")
    if aud:
        # Shorten audience — take first clause
        parts = aud.split(";")
        short = parts[0].strip()
        if len(short) > 60:
            # Take up to first comma
            comma = short.find(",", 25)
            if comma > 0:
                short = short[:comma].strip()
        return short
    return TIER_WHO.get(brand["tier"], "Style-conscious buyers")


def auto_entry(brand, guide_id, cat):
    """Generate entry_point from known field."""
    known = brand.get("known", "")
    if known:
        # Extract first product mention — often first few words
        # Clean up "Known for" type prefixes
        k = known.strip()
        if len(k) > 50:
            # Truncate at logical break
            for sep in [";", ",", "."]:
                idx = k.find(sep, 15)
                if 0 < idx < 50:
                    k = k[:idx].strip()
                    break
            else:
                k = k[:50].strip()
        return k
    if guide_id == "winter":
        return WINTER_CAT_ITEMS.get(cat, "Winter essential")
    elif guide_id == "knitwear":
        return KNIT_CAT_ITEMS.get(cat, "Signature knit")
    return DEFAULT_ITEMS.get(guide_id, "Core piece")


def get_override(guide_id, name, cat):
    """Look up manual override, checking multiple keys."""
    # Check guide-specific dicts first
    if guide_id == "winter":
        key3 = ("winter", name, cat)
        if key3 in WINTER:
            return WINTER[key3]
        key2 = ("winter", name)
        if key2 in WINTER:
            return WINTER[key2]
    elif guide_id == "knitwear":
        key2 = ("knitwear", name)
        if key2 in KNITWEAR:
            return KNITWEAR[key2]
    # Check main overrides
    key = (guide_id, name)
    if key in O:
        return O[key]
    return None


def main():
    html = open("prism.html", "r").read()
    m = re.search(r'<script id="guides" type="application/json">(.*?)</script>', html, re.DOTALL)
    if not m:
        print("ERROR: Could not find guides JSON")
        sys.exit(1)

    guides = json.loads(m.group(1))

    changes = 0
    manual = 0
    auto = 0

    for g in guides:
        gid = g["id"]
        for b in g["brands"]:
            name = b["name"]
            cat = b.get("cat", "")

            override = get_override(gid, name, cat)
            if override:
                b["price_anchor"] = override[0]
                b["who_wears"] = override[1]
                b["entry_point"] = override[2]
                manual += 1
            else:
                b["price_anchor"] = auto_price(gid, b, cat)
                b["who_wears"] = auto_who(b, gid)
                b["entry_point"] = auto_entry(b, gid, cat)
                auto += 1
            changes += 1

    # Update JSON in HTML
    new_json = json.dumps(guides, ensure_ascii=False)
    html = html[:m.start(1)] + new_json + html[m.end(1):]

    # Update detail panel to show new fields
    old_detail = """'<div class="meta-grid">' +
      '<div class="meta-item"><div class="label">Known For</div><div class="value">' + esc(b.known) + '</div></div>' +
      '<div class="meta-item"><div class="label">Country</div><div class="value">' + esc(b.country) + '</div></div>' +
      '<div class="meta-item"><div class="label">Distribution</div><div class="value">' + esc(b.dist) + '</div></div>' +
      '<div class="meta-item"><div class="label">Target Audience</div><div class="value">' + esc(b.audience || "") + '</div></div>' +
      '<div class="meta-item"><div class="label">Points of Parity</div><div class="value">' + esc(b.pop) + '</div></div>' +
      '<div class="meta-item"><div class="label">Points of Difference</div><div class="value">' + esc(b.pod) + '</div></div>' +
    '</div>'"""

    new_detail = """'<div class="new-fields">' +
      (b.price_anchor ? '<div class="nf-item"><span class="nf-icon">💰</span><div><div class="nf-label">Price Anchor</div><div class="nf-val">' + esc(b.price_anchor) + '</div></div></div>' : '') +
      (b.who_wears ? '<div class="nf-item"><span class="nf-icon">👤</span><div><div class="nf-label">Who Actually Wears This</div><div class="nf-val">' + esc(b.who_wears) + '</div></div></div>' : '') +
      (b.entry_point ? '<div class="nf-item"><span class="nf-icon">🎯</span><div><div class="nf-label">Best Entry Point</div><div class="nf-val">' + esc(b.entry_point) + '</div></div></div>' : '') +
    '</div>' +
    '<div class="meta-grid">' +
      '<div class="meta-item"><div class="label">Known For</div><div class="value">' + esc(b.known) + '</div></div>' +
      '<div class="meta-item"><div class="label">Country</div><div class="value">' + esc(b.country) + '</div></div>' +
      '<div class="meta-item"><div class="label">Distribution</div><div class="value">' + esc(b.dist) + '</div></div>' +
      '<div class="meta-item"><div class="label">Target Audience</div><div class="value">' + esc(b.audience || "") + '</div></div>' +
      '<div class="meta-item"><div class="label">Points of Parity</div><div class="value">' + esc(b.pop) + '</div></div>' +
      '<div class="meta-item"><div class="label">Points of Difference</div><div class="value">' + esc(b.pod) + '</div></div>' +
    '</div>'"""

    if old_detail not in html:
        print("WARNING: Could not find detail panel code — trying flexible match")
        # Try a more flexible approach
        old_pattern = "'<div class=\"meta-grid\">' +"
        if old_pattern in html:
            idx = html.index(old_pattern)
            # Find the start of the line before
            line_start = html.rfind('\n', 0, idx)
            # Find the end of the meta-grid block
            end_marker = "    '</div>';"
            end_idx = html.index(end_marker, idx) + len(end_marker)
            old_block = html[line_start+1:end_idx]
            new_block = new_detail + ";"
            html = html[:line_start+1] + "    " + new_block + html[end_idx:]
            print("Used flexible match for detail panel")
        else:
            print("ERROR: Cannot find detail panel to update")
            sys.exit(1)
    else:
        html = html.replace(old_detail, new_detail)

    # Add CSS for new fields
    new_css = """
.new-fields{display:flex;flex-direction:column;gap:8px;margin:12px 0 16px;padding:12px;background:var(--bg2);border-radius:8px;}
.nf-item{display:flex;align-items:flex-start;gap:8px;}
.nf-icon{font-size:1rem;line-height:1.3;flex-shrink:0;}
.nf-label{font-size:.6rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--fg3);margin-bottom:1px;}
.nf-val{font-size:.8rem;color:var(--fg);line-height:1.4;}"""

    # Insert before the closing </style>
    style_end = html.rfind("</style>")
    html = html[:style_end] + new_css + "\n" + html[style_end:]

    open("prism.html", "w").write(html)
    print(f"Done! {changes} brands updated ({manual} manual, {auto} auto-generated)")


if __name__ == "__main__":
    main()
