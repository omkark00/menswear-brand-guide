#!/usr/bin/env python3
"""Generate the interactive men's watch brand explorer page."""

import json, re

# Categories for watches
# d = Dress/Classic, s = Sport/Diver, t = Tool/Field, l = Luxury Sport, c = Casual/Fashion, i = Independent/Micro
CATS = {
    "d": ["Dress & Classic", "--m", "--m-bg"],
    "s": ["Sport & Diver", "--s", "--s-bg"],
    "t": ["Tool & Field", "--h", "--h-bg"],
    "l": ["Luxury Sport", "--t", "--t-bg"],
    "c": ["Casual & Fashion", "--a", "--a-bg"],
    "i": ["Independent", "--g", "--g-bg"],
}

TIERS = {
    1: {"name": "Entry Level", "price": "$20–$200",
        "mktg": "<b>Your first watch.</b> Quartz movements, mass production, and brand names you find at any department store. These are starter watches — functional, affordable, and easily replaceable. The standout here is Casio, whose G-Shock line delivers genuinely impressive engineering at prices that make Swiss brands nervous. Seiko's lower-end automatics also punch absurdly above their weight."},
    2: {"name": "Enthusiast", "price": "$200–$1,000",
        "mktg": "<b>Where the hobby begins.</b> This is where automatic movements, sapphire crystals, and genuine craftsmanship enter the picture. You start caring about movement specs and case finishing. Seiko and Orient dominate the lower end; Hamilton, Tissot, and the microbrands offer Swiss and in-house movements that rival watches at 3× the price. Best value tier in watchmaking."},
    3: {"name": "Mid-Luxury", "price": "$1,000–$5,000",
        "mktg": "<b>Serious horology.</b> In-house movements become common, finishing quality jumps dramatically, and brand heritage starts carrying real weight. TAG Heuer and Tudor anchor the entry, while NOMOS and Sinn offer independent credibility. Grand Seiko's Zaratsu polishing at this price is genuinely world-class. This tier has the widest range of compelling options."},
    4: {"name": "Luxury", "price": "$5,000–$20,000",
        "mktg": "<b>Investment territory.</b> Every watch here is a considered purchase you'll own for decades. In-house movements are the norm, finishing is exceptional, and you're buying into centuries of heritage. Omega's Speedmaster went to the moon. Cartier defined the wristwatch. These brands command respect in any room."},
    5: {"name": "Ultra-Luxury / Haute Horlogerie", "price": "$20,000+",
        "mktg": "<b>Three distinct worlds:</b> cultural icons with waitlists (Rolex, Patek Philippe — practical luxury that holds value), haute horlogerie (A. Lange & Söhne, Vacheron Constantin — pure watchmaking art), and statement wealth (Richard Mille — engineering excess as a lifestyle signal). The price includes heritage, exclusivity, and significant resale value."},
}

# [name, tier, cat, description, knownFor, POP, POD, target, star, country, distribution]
BRANDS = [
    # ═══ TIER 1 ═══
    ["Casio", 1, "t", "The most versatile watch brand at any price. G-Shock is genuinely indestructible — military and law enforcement use them daily. The $10 F-91W is the best-selling digital watch in history. Casio proves that great watchmaking isn't about price.", "G-Shock and the $10 F-91W", "Timex, Swatch, Citizen quartz — affordable quartz watches", "G-Shock's near-indestructible engineering is unmatched at any price; the F-91W is iconic", "All ages · Everyone from soldiers to streetwear enthusiasts", 1, "🇯🇵 Japan", "Everywhere — Amazon, Macy's, own stores, multi-retailer"],
    ["Timex", 1, "c", "American watchmaking since 1854. The Weekender is the entry point for every watch collection — clean, affordable, and you can swap NATO straps endlessly. Indiglo backlight is genuinely useful. Not exciting, but always reliable.", "The Weekender and Indiglo", "Casio, Fossil, Citizen quartz — affordable everyday watches", "Indiglo backlight is a genuine differentiator; the Weekender is the most recommended starter watch", "18–45 · First-watch buyers and strap-swap enthusiasts", 0, "🇺🇸 USA", "Amazon · Nordstrom · Macy's · own website"],
    ["Fossil", 1, "c", "Fashion watch brand that prioritizes looks over movement quality. Decent designs at low prices, but you're getting Chinese quartz movements in stylish cases. Good for fashion, not for watchmaking.", "Fashion-forward designs at low prices", "MVMT, Skagen, Guess watches — fashion-first affordable watches", "Strongest fashion watch design language; owns Skagen, Michele, and Zodiac brands", "18–30 · Fashion-conscious buyers who want style over horological substance", 0, "🇺🇸 USA", "Own stores · Nordstrom · Macy's · Amazon"],
    ["MVMT", 1, "c", "Instagram-era DTC watch brand. Minimal dials, low prices, and aggressive social media marketing. Bought by Movado in 2018. Fine as a fashion accessory, but no horological substance whatsoever.", "Instagram-era minimalism", "Daniel Wellington, Vincero, Fossil — social media fashion watches", "DTC model pioneered social-media-first watch marketing; cleanest minimal aesthetic at the price", "18–28 · Social media-influenced buyers who want a clean look at a low price", 0, "🇺🇸 USA", "Own website · Nordstrom · Amazon"],
    ["Daniel Wellington", 1, "c", "The original influencer watch. Thin case, NATO or leather strap, clean dial. Mass-produced in China with a $5 movement in a $150 case. The brand tax is enormous. Buy a Timex instead.", "The original influencer watch", "MVMT, Skagen, Nordgreen — minimalist fashion watches", "Pioneered influencer marketing for watches; the thin rose-gold case became instantly recognizable", "18–28 · Social media followers who want a recognizable 'minimal watch' aesthetic", 0, "🇸🇪 Sweden", "Own stores · own website · Nordstrom · Amazon"],
    ["Swatch", 1, "c", "Swiss-made plastic watches that democratized Swiss watchmaking in the 1980s and literally saved the Swiss watch industry. The MoonSwatch collab with Omega is the most hyped affordable watch in years. Fun, colorful, legitimately Swiss.", "Saved the Swiss watch industry. The MoonSwatch.", "Casio, Timex, Fossil — affordable watches with personality", "Only genuine Swiss-made watch under $100; the MoonSwatch collab brought Omega to the masses", "16–35 · Collectors and casual buyers who want Swiss credibility at accessible prices", 0, "🇨🇭 Switzerland", "Own stores · own website · select retailers"],
    ["Seiko 5", 1, "s", "The gateway drug to mechanical watches. Automatic movement, exhibition caseback, day-date complication — all for under $200. The 5 Sports line offers genuine diving capability. No other brand gives you this much watch for the money.", "Best automatic watch under $200", "Orient, Citizen, Invicta — budget automatic watches", "Seiko's in-house automatic movement in a sub-$200 package is unmatched value in horology", "20–40 · Aspiring watch enthusiasts entering the mechanical watch world", 1, "🇯🇵 Japan", "Amazon · Macy's · authorized dealers"],
    ["Invicta", 1, "s", "Controversial brand that sells massive, flashy watches at extremely low prices. The Pro Diver is a shameless Rolex Submariner homage for $50. Build quality is inconsistent, but specs-per-dollar is off the charts.", "The $50 Submariner homage", "Casio diver, Seiko 5, Stuhrling — budget dive watches", "Maximum specs for minimum cost; shameless luxury homages at a fraction of the price", "20–35 · Budget buyers who want the dive watch look without the investment", 0, "🇺🇸 USA", "Amazon · own website · Costco"],
    ["Citizen Quartz", 1, "t", "Eco-Drive technology means the watch is solar-powered and never needs a battery. Genuinely impressive engineering at accessible prices. The Promaster line offers serious tool watch capability. Reliable, practical, and underappreciated.", "Eco-Drive solar — never change a battery", "Seiko quartz, Casio, Timex — reliable affordable quartz", "Eco-Drive solar technology eliminates battery changes; genuine tool watch capability at entry prices", "25–50 · Practical buyers who want set-it-and-forget-it reliability", 0, "🇯🇵 Japan", "Amazon · Macy's · Nordstrom · authorized dealers"],
    ["Nixon", 1, "c", "Action sports watch brand — surf, skate, snowboard culture. Bold designs that work as accessories but aren't serious timepieces. Good if you need a beater watch for active lifestyles.", "Action sports lifestyle watches", "G-Shock, Freestyle, Rip Curl — action sports watches", "Strongest surf/skate/snow positioning; bold designs built for active lifestyles", "18–30 · Action sports enthusiasts who want a watch matching their lifestyle", 0, "🇺🇸 USA", "Own stores · Nordstrom · surf/skate shops"],
    ["Skagen", 1, "c", "Danish minimalism — ultra-thin cases, mesh bracelets, and clean dials. Owned by Fossil. Very stylish for the price, but like all Fossil-group watches, the movement is nothing special.", "Ultra-thin Danish minimalism", "Daniel Wellington, MVMT, Nordgreen — minimalist fashion watches", "Thinnest cases in the affordable segment; genuine Danish design language", "22–35 · Minimalism enthusiasts who want the thinnest possible profile on wrist", 0, "🇩🇰 Denmark", "Own website · Nordstrom · Amazon"],
    ["Bulova", 1, "d", "American heritage brand owned by Citizen since 2008. The Precisionist line uses a 262kHz quartz movement — the smoothest sweeping second hand in any quartz watch. The Lunar Pilot was worn on the moon during Apollo 15.", "Precisionist movement and Apollo 15 heritage", "Citizen, Seiko, Hamilton entry — heritage American watches at accessible prices", "262kHz Precisionist movement offers the smoothest quartz sweep; genuine NASA space heritage", "25–50 · Heritage-minded buyers who want American watchmaking history at accessible prices", 0, "🇺🇸 USA", "Amazon · Macy's · Nordstrom · authorized dealers"],
    ["Garmin", 1, "t", "The best GPS and fitness smartwatches, period. Fenix and Instinct lines are the gold standard for outdoor athletes. Not a traditional watch, but if you need a tool on your wrist, nothing beats Garmin.", "Best GPS/fitness smartwatches", "Apple Watch, Suunto, Coros — GPS sport smartwatches", "Best-in-class GPS accuracy and battery life; the gold standard for serious outdoor athletes", "25–50 · Runners, hikers, triathletes who need serious fitness tracking", 0, "🇺🇸 USA", "Own website · REI · Best Buy · Amazon"],
    ["Apple Watch", 1, "t", "The best-selling watch in the world. Period. It killed the fashion watch market and redefined what a wristwatch does. If you want notifications, health tracking, and seamless iPhone integration, nothing else comes close.", "Best-selling watch in the world", "Samsung Galaxy Watch, Garmin, Fitbit — smartwatches", "Seamless Apple ecosystem integration; best health tracking and notification experience", "All ages · iPhone users who want health tracking and notifications on their wrist", 0, "🇺🇸 USA", "Apple stores · Best Buy · Amazon · carriers"],
    ["G-Shock", 1, "t", "Casio's indestructible sub-brand deserves its own entry. 200m water resistance, shock resistance, and 10-year battery life for under $100. Military, emergency services, and outdoor enthusiasts swear by them. The DW-5600 is a modern classic.", "Indestructible. The DW-5600 is iconic.", "Luminox, Suunto, Garmin — tactical/outdoor watches", "Near-indestructible construction proven by military and emergency services worldwide", "18–45 · Military, first responders, outdoor enthusiasts who need bulletproof reliability", 1, "🇯🇵 Japan", "Everywhere — Amazon, Macy's, own stores"],
    ["Mondaine", 1, "d", "Licensed design from the Swiss Federal Railways clock — that iconic red second hand sweeping a clean white dial. It's a design classic, though the watches themselves are basic quartz. You're buying the design, not the movement.", "The Swiss railway clock on your wrist", "Braun, Junghans Max Bill, Skagen — design-icon minimalist watches", "Licensed Swiss railway clock design is one of the most recognized clock faces in the world", "25–45 · Design enthusiasts who appreciate iconic industrial design", 0, "🇨🇭 Switzerland", "Own website · Nordstrom · Amazon"],

    # ═══ TIER 2 ═══
    ["Seiko Presage", 2, "d", "Seiko's dress watch line with stunning dial craftsmanship — enamel, textured, and cocktail-inspired designs that rival watches at 5× the price. The 4R and 6R movements are reliable workhorses. The best-looking affordable dress watch you can buy.", "Cocktail dials that rival luxury finishing", "Orient Star, Tissot, Hamilton — $200–$500 dress automatics", "Dial craftsmanship (enamel, textured, cocktail-inspired) rivals watches costing 5× more", "25–45 · Dress watch enthusiasts who appreciate fine dial work at accessible prices", 1, "🇯🇵 Japan", "Amazon · authorized dealers · own boutiques"],
    ["Orient", 2, "d", "Seiko's sister brand that offers in-house automatic movements at absurdly low prices. The Bambino dress watch is the best-looking automatic under $200. The Kamasu diver competes with watches at triple the price.", "In-house movements at impossible prices", "Seiko 5, Citizen automatic, Invicta — budget automatics", "In-house movements at the lowest prices in the industry; the Bambino is the best dress watch under $200", "20–40 · Value-focused watch enthusiasts who want in-house movements without the price", 0, "🇯🇵 Japan", "Amazon · Orient website · authorized dealers"],
    ["Hamilton", 2, "t", "Swiss-made watches with strong American heritage and massive Hollywood presence — worn in over 500 films including Interstellar, The Martian, and Tenet. The Khaki Field is the definitive modern field watch. Incredible value for a Swiss automatic.", "Hollywood's favorite watch brand. The Khaki Field.", "Tissot, Certina, Mido — Swiss automatics $300–$800", "Strongest Hollywood presence of any watch brand (500+ films); the Khaki Field defines modern field watches", "25–45 · Film enthusiasts and field watch lovers who want Swiss credibility at honest prices", 1, "🇺🇸 USA/🇨🇭 Swiss", "Nordstrom · Macy's · authorized dealers · own boutiques"],
    ["Tissot", 2, "s", "The gateway to Swiss watchmaking. Owned by Swatch Group with access to ETA movements. The PRX is the hottest affordable watch of the decade — Gerald Genta-inspired design for under $700. Genuine Swiss pedigree at accessible prices.", "The PRX — hottest affordable watch of the decade", "Hamilton, Certina, Mido — Swiss entry-luxury", "Oldest accessible Swiss brand (est. 1853); the PRX revived affordable luxury sports watch design", "22–40 · First Swiss watch buyers who want legitimate horological pedigree", 0, "🇨🇭 Switzerland", "Own boutiques · Nordstrom · Macy's · authorized dealers"],
    ["Certina", 2, "s", "Swatch Group's hidden gem — Swiss-made divers and sport watches with 80-hour power reserves at prices that make TAG Heuer uncomfortable. The DS Action Diver is a genuine bargain. Barely marketed, quietly excellent.", "Swiss divers that embarrass pricier brands", "Tissot, Hamilton, Mido — Swatch Group Swiss mid-range", "80-hour power reserve and DS (Double Security) case technology at prices below the competition", "25–45 · Value hunters who want Swiss sport watch specs without the marketing tax", 0, "🇨🇭 Switzerland", "Authorized dealers · own website"],
    ["Mido", 2, "d", "Another Swatch Group sleeper brand. The Baroncelli and Ocean Star lines offer Swiss craftsmanship with 80-hour power reserves. Less recognizable than Tissot or Hamilton, which keeps prices honest.", "Swiss craftsmanship, no brand tax", "Tissot, Hamilton, Certina — Swatch Group Swiss mid-range", "80-hour power reserves and architecture-inspired designs without the brand recognition premium", "25–45 · Under-the-radar Swiss watch buyers who value substance over name recognition", 0, "🇨🇭 Switzerland", "Authorized dealers · own website"],
    ["Frederique Constant", 2, "d", "Swiss manufacture that democratized in-house movements in the under-$1,000 range. Elegant dress watches with a classical aesthetic. Slight overdesign on some models, but genuine watchmaking ambition.", "Democratized in-house movements under $1K", "Tissot, Raymond Weil, Baume & Mercier — elegant Swiss dress watches", "In-house manufacture movements available under $1,000 — genuine horological ambition at accessible prices", "30–50 · Dress watch buyers who want manufacture movement bragging rights", 0, "🇨🇭 Switzerland", "Authorized dealers · own website · Nordstrom"],
    ["Raymond Weil", 2, "d", "Independent Swiss brand with strong music industry ties — the Freelancer and Maestro lines are named after musical terms. Good Swiss dress watches at mid-range prices. Not exciting, but consistently solid.", "Music-inspired Swiss dress watches", "Frederique Constant, Tissot, Baume & Mercier — Swiss dress watches $500–$1,500", "Independent Swiss status with strong music industry branding; Freelancer line is their best value", "30–55 · Music-loving professionals who want an independent Swiss dress watch", 0, "🇨🇭 Switzerland", "Authorized dealers · Nordstrom · own website"],
    ["Junghans", 2, "d", "German Bauhaus design icon. The Max Bill line is one of the most recognized watch designs in history — licensed from the legendary Bauhaus artist. Pure, functional minimalism executed perfectly.", "The Max Bill — Bauhaus design icon", "NOMOS, Braun, Mondaine — minimalist design-icon watches", "Licensed Max Bill Bauhaus design is one of the most iconic watch faces ever created", "25–50 · Design purists and Bauhaus enthusiasts who want form-follows-function perfection", 0, "🇩🇪 Germany", "Authorized dealers · own website"],
    ["Christopher Ward", 2, "i", "British microbrand that outgrew the label. In-house SH21 movement, Swiss assembly, and 60-day returns at prices that embarrass established Swiss brands. The C63 Sealander is the best all-rounder under $1,000.", "The microbrand that grew up", "Baltic, Monta, Farer — premium microbrands", "In-house SH21 movement at microbrand prices; 60-day returns and 5-year warranty show genuine confidence", "25–45 · Watch enthusiasts who want manufacture credibility without established-brand markup", 0, "🇬🇧 UK", "Own website only (DTC)"],
    ["Baltic", 2, "i", "French microbrand with stunning mid-century vintage aesthetics. The Aquascaphe diver is a fan favorite — retro styling, solid specs, and prices that make it an easy recommendation. Every model looks like it costs 3× more.", "French vintage aesthetics that look 3× the price", "Christopher Ward, Lorier, Farer — premium microbrands", "Mid-century design language executed with obsessive attention to detail at accessible prices", "25–40 · Vintage-aesthetic enthusiasts who want retro design without vintage reliability concerns", 0, "🇫🇷 France", "Own website only (DTC)"],
    ["Lorier", 2, "i", "Brooklyn-based microbrand with a strict $499 flat pricing model. Vintage-inspired designs with serious specs — sapphire, bracelet, and automatic movement at an honest price. Limited runs sell out fast.", "$499 flat pricing. Vintage charm.", "Baltic, Christopher Ward, Halios — $400–$600 microbrands", "Strict $499 flat pricing eliminates decision fatigue; vintage-inspired designs with modern specs", "25–40 · Value-conscious collectors who appreciate limited-run vintage aesthetics", 0, "🇺🇸 USA", "Own website only (DTC) · limited drops"],
    ["Luminox", 2, "t", "Swiss-made military watches with self-powered tritium gas tube illumination that glows for 25 years without charging. Navy SEALs adopted them, and the brand never lets you forget it.", "Navy SEAL watches with 25-year glow", "G-Shock, Marathon, Suunto — tactical military watches", "Tritium gas tube illumination glows for 25 years without any light source; genuine military adoption", "25–45 · Military enthusiasts and tactical gear fans who want always-visible lume", 0, "🇨🇭 Switzerland", "Own website · Amazon · tactical retailers"],
    ["Victorinox", 2, "t", "The Swiss Army knife company makes equally reliable watches. Well-built, practical, and unpretentious. The I.N.O.X. survived a tank driving over it in testing. If you want Swiss quality without fuss, Victorinox delivers.", "Swiss Army knife reliability in watch form", "Hamilton, Tissot, Citizen Promaster — reliable Swiss/Japanese tool watches", "Swiss Army knife brand equity extends to watches; I.N.O.X. survived extreme durability testing", "25–50 · Practical buyers who want Swiss reliability without pretension", 0, "🇨🇭 Switzerland", "Own stores · Nordstrom · Amazon · authorized dealers"],
    ["Movado", 2, "d", "Known for exactly one design: the Museum Watch with its single dot at 12 o'clock, designed by Nathan George Horwitt in 1947. It's in MoMA's permanent collection. Beyond that signature, the brand is unremarkable fashion-watch territory.", "The Museum Watch — one dot, MoMA collection", "Rado, Gucci watch, Citizen — design-forward mid-range", "The Museum dial is in MoMA's permanent collection; one of the most recognized watch designs ever", "28–50 · Design-conscious professionals who want a recognized conversation piece", 0, "🇺🇸 USA", "Own stores · Nordstrom · Macy's · Bloomingdale's"],
    ["Glycine", 2, "s", "Swiss pilot watch specialist with roots going back to 1914. The Airman was the first 24-hour dial watch for pilots. Acquired by Invicta in 2016, which made purists nervous, but quality has held up.", "The Airman — first 24-hour pilot watch", "Hamilton pilot, Tissot, Citizen Promaster Sky — pilot watches under $1,000", "Genuine pilot watch heritage since 1914; the Airman's 24-hour dial is a horological innovation", "30–50 · Aviation enthusiasts and pilot watch collectors who value heritage", 0, "🇨🇭 Switzerland", "Amazon · own website · authorized dealers"],
    ["Farer", 2, "i", "British brand with distinctively colorful dials and strong Bauhaus influence. Every watch pops on the wrist — their use of color is unmatched in the microbrand world. Swiss movements at honest prices.", "The most colorful dials in watchmaking", "Baltic, Christopher Ward, Halios — colorful microbrands", "Boldest use of color in the watch world; every dial is a design statement", "25–40 · Style-conscious collectors who want watches that double as wearable art", 0, "🇬🇧 UK", "Own website only (DTC)"],
    ["Marathon", 2, "t", "Genuine military-issue watches — currently supplied to the US, Canadian, and Israeli armed forces. No-nonsense tool watches built to actual military specifications. Tritium illumination, extreme durability.", "Actually issued to military forces worldwide", "Luminox, G-Shock, Suunto — tactical military watches", "Genuine government-issue military watches — not 'military-inspired,' actually supplied to armed forces", "25–50 · Military professionals and authenticity-focused collectors", 0, "🇨🇦 Canada", "Own website · authorized dealers"],
    ["Brew", 2, "i", "NYC-based microbrand that makes watches inspired by coffee culture. Sounds gimmicky, but the execution is gorgeous — retrograde dials, metric scales, and designs that reference espresso machines. Genuinely creative.", "Coffee-culture-inspired watchmaking", "Baltic, Lorier, Studio Underd0g — creative microbrands", "Most creative thematic approach in the microbrand world; coffee culture references executed with genuine artistry", "25–40 · Coffee enthusiasts and design lovers who appreciate thematic watchmaking", 0, "🇺🇸 USA", "Own website only (DTC) · limited drops"],
    ["Halios", 2, "i", "Vancouver-based microbrand that produces small-batch dive watches. The Seaforth is their icon — clean diver design with a rotating bezel that feels like it costs 3× more. Sells out within minutes of each drop.", "Small-batch dive watches that sell out in minutes", "Baltic, Lorier, Christopher Ward — premium microbrands", "Extreme scarcity (minutes-long sellouts) with clean dive watch design that punches way above its price", "25–40 · Dive watch enthusiasts willing to camp for a drop", 0, "🇨🇦 Canada", "Own website only (DTC) · limited drops"],
    ["Zodiac", 2, "s", "Heritage Swiss brand resurrected by Fossil Group. The Super Sea Wolf is a legitimately cool vintage-inspired diver with serious specs. One of the few Fossil-owned brands with real horological credibility.", "Super Sea Wolf — vintage diver with real cred", "Tissot, Certina, Hamilton diver — Swiss divers $500–$1,000", "Genuine 1960s dive watch heritage now revived; the Super Sea Wolf design has cult following", "25–40 · Vintage dive watch enthusiasts who want retro aesthetics with modern reliability", 0, "🇨🇭 Switzerland", "Nordstrom · own website · authorized dealers"],

    # ═══ TIER 3 ═══
    ["TAG Heuer", 3, "s", "The entry point to luxury Swiss watchmaking and the gateway drug for many collectors. The Carrera chronograph and Aquaracer diver are solid, well-known models. Historically innovative — they invented the oscillating pinion for chronographs. Owned by LVMH.", "Carrera and Aquaracer — gateway to luxury Swiss", "Omega Seamaster, Tudor, Longines — entry luxury sport watches $1,500–$4,000", "Strongest motorsport heritage (Monaco, Formula 1); most recognized entry luxury sports watch brand", "25–45 · Aspiring luxury watch buyers making their first serious investment", 0, "🇨🇭 Switzerland", "Own boutiques · Nordstrom · Bloomingdale's · authorized dealers"],
    ["Longines", 3, "d", "The elegant elder of the Swatch Group with a heritage dating to 1832. The Master Collection and Heritage line are beautifully executed classical watches. Incredible value at their price point — Longines arguably offers the best finishing under $3,000.", "Best classical finishing under $3,000", "Omega, Tudor, TAG Heuer — entry luxury $1,500–$3,000", "Longest continuous use of a logo in watchmaking (winged hourglass since 1889); exceptional finishing-to-price ratio", "30–55 · Classical watch enthusiasts who want refinement over sportiness", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers · Bloomingdale's"],
    ["Tudor", 3, "s", "Rolex's sister brand, designed to offer Rolex DNA at accessible prices. The Black Bay diver is a modern classic — in-house movement, stunning design, and Rolex-level build quality for a fraction of the price. The best value proposition in this tier.", "Rolex DNA at half the price. The Black Bay.", "TAG Heuer, Omega entry, Longines — entry luxury sport watches", "Rolex sister brand with shared manufacturing quality; the Black Bay offers Rolex DNA at accessible prices", "25–45 · Aspiring Rolex buyers and dive watch enthusiasts who want real quality without waitlists", 1, "🇨🇭 Switzerland", "Tudor boutiques · authorized dealers"],
    ["Oris", 3, "s", "Independent Swiss brand — one of the last — with a strong ocean conservation mission. The Aquis diver and Big Crown pilot are excellent value. Being independent means no corporate compromises on design.", "Independent Swiss with ocean conservation", "Tudor, Longines, TAG Heuer — Swiss sport watches $1,500–$3,000", "One of the last independent Swiss brands; genuine ocean conservation commitment funds real marine research", "28–50 · Environmentally conscious collectors who value Swiss independence", 0, "🇨🇭 Switzerland", "Authorized dealers · own boutiques"],
    ["Sinn", 3, "t", "German tool watch specialist based in Frankfurt, originally making instruments for the German Air Force. Their watches are engineered for extreme conditions — dehumidifying technology, submarine steel, and cases tested to 12,000m. Serious tools, not jewelry.", "German precision tool watches for extreme conditions", "Luminox, Tutima, Damasko — military/tool watch specialists", "Proprietary technologies (Ar-dehumidifying, Tegiment hardening, submarine steel) no competitor offers", "30–50 · Pilots, military professionals, and engineering-minded collectors", 0, "🇩🇪 Germany", "Authorized dealers · own website"],
    ["NOMOS Glashütte", 3, "d", "German Bauhaus-inspired watchmaking with in-house movements — a remarkable achievement for their price point. The Tangente and Club are design icons. Manufacturing in Glashütte gives them access to Germany's most prestigious watchmaking tradition.", "Bauhaus design with in-house German movements", "Junghans, Sinn, Stowa — German design-driven watchmaking", "In-house movements at this price point is a genuine rarity; Bauhaus minimalism executed with manufacture credibility", "25–45 · Design purists and German engineering enthusiasts who want in-house manufacture", 1, "🇩🇪 Germany", "Authorized dealers · own boutiques · own website"],
    ["Bell & Ross", 3, "t", "Aviation-instrument-inspired watches — literally designed to look like cockpit instruments. The BR 03 square case is their signature. Very specific aesthetic that you either love or hate. Quality is good, design is polarizing.", "Cockpit instruments for the wrist", "IWC Pilot entry, Breitling entry, Sinn — aviation watches", "Cockpit instrument design is the most literal aviation reference in watchmaking; square case is iconic", "28–45 · Aviation enthusiasts and design lovers who want an unconventional case shape", 0, "🇫🇷 France", "Own boutiques · authorized dealers · Bloomingdale's"],
    ["Rado", 3, "d", "Ceramics pioneer — Rado has been making scratch-proof ceramic watches since the 1960s. The True Square and Captain Cook are their best current models. If you hate scratches on your watch, Rado solved that problem decades ago.", "Scratch-proof ceramics pioneer", "TAG Heuer, Longines, Tissot PRX — Swiss mid-luxury", "Pioneered ceramic watchcases in the 1960s; most expertise in scratch-proof watch materials", "30–50 · Practical luxury buyers who hate scratches and want material innovation", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers · Nordstrom"],
    ["Baume & Mercier", 3, "d", "Underappreciated Swiss luxury brand with a 190-year heritage. The Riviera and Classima lines offer genuine Swiss luxury finishing at prices that undercut competitors. Perpetually overlooked, perpetually solid.", "Underappreciated Swiss luxury at honest prices", "Longines, TAG Heuer, Raymond Weil — Swiss luxury dress watches", "190-year heritage with genuine luxury finishing at prices below similarly positioned competitors", "30–55 · Understated luxury buyers who don't need brand recognition", 0, "🇨🇭 Switzerland", "Authorized dealers · Nordstrom · Bloomingdale's"],
    ["Grand Seiko (entry)", 3, "l", "Japan's answer to Swiss luxury — Zaratsu mirror polishing, Spring Drive movement, and the most perfect dials in watchmaking. At this tier, the entry-level models already showcase finishing that rivals watches at 3× the price. The Snowflake dial texture is legendary.", "Zaratsu polishing and the Snowflake dial", "Omega, Tudor, Longines — entry luxury at $3,000–$5,000", "Zaratsu polishing and dial textures are unmatched at any price; Spring Drive is a movement category unto itself", "30–55 · Finishing enthusiasts who value craftsmanship over brand recognition", 1, "🇯🇵 Japan", "Grand Seiko boutiques · authorized dealers · Nordstrom"],
    ["Montblanc", 3, "d", "The pen company's watch division is better than you'd expect. Their Minerva-based chronographs offer genuine manufacture movements. The 1858 and Heritage lines are well-executed, though you'll always fight the 'it's a pen brand' perception.", "Pen brand with legitimate manufacture movements", "Longines, TAG Heuer, Baume & Mercier — luxury brands branching into watches", "Acquired Minerva manufacture (est. 1858) for genuine chronograph expertise; more than a pen brand", "30–55 · Montblanc brand loyalists and buyers who value manufacture chronographs", 0, "🇩🇪 Germany", "Own boutiques · Nordstrom · Bloomingdale's · Saks"],
    ["Monta", 3, "i", "American brand assembling Swiss-made watches in St. Louis. Obsessive attention to bracelet quality — their clasps and micro-adjust systems rival watches at 3–4× the price. The Oceanking diver and Noble dress watch are outstanding.", "Best bracelet quality in the independent world", "Christopher Ward, Oris, Sinn — premium independent/Swiss $1,500–$2,500", "Bracelet and clasp quality obsession rivals luxury brands; American-assembled Swiss watches", "30–50 · Bracelet enthusiasts and collectors who want Swiss specs without Swiss brand tax", 0, "🇺🇸 USA/🇨🇭 Swiss", "Own website only (DTC)"],
    ["Maurice Lacroix", 3, "s", "The Aikon is their comeback story — a Gerald Genta-inspired steel sports watch that became a hit. Swiss-made with solid finishing. The brand lacks the heritage of its competitors but compensates with strong design.", "The Aikon — a steel sports watch hit", "Tissot PRX, TAG Heuer, Oris — Swiss steel sports watches", "The Aikon offers Gerald Genta-inspired design at a more accessible price than the Royal Oak lineage", "25–40 · Sports watch enthusiasts who want integrated-bracelet design without ultra-luxury pricing", 0, "🇨🇭 Switzerland", "Authorized dealers · own website"],
    ["Tutima", 3, "t", "German watchmaker that was the official supplier to the Luftwaffe and NATO. Genuine military heritage with modern engineering. Under-the-radar brand that delivers serious tool watch capability.", "Official NATO and Luftwaffe supplier", "Sinn, Bell & Ross, IWC Pilot — military aviation watches", "Genuine Luftwaffe and NATO contract heritage — not marketed heritage, actual military contracts", "30–50 · Military watch collectors who value authentic provenance", 0, "🇩🇪 Germany", "Authorized dealers · own website"],
    ["Stowa", 3, "t", "German watchmaker producing Flieger pilot watches and marine chronometers since 1927. Original supplier for the Luftwaffe's B-Uhr specification. Quiet brand with genuine historical significance.", "Original Luftwaffe B-Uhr pilot watches", "Sinn, Laco, Tutima — German military pilot watches", "One of only five brands that produced the original WWII B-Uhr specification pilot watches", "30–50 · Pilot watch purists and German watchmaking history enthusiasts", 0, "🇩🇪 Germany", "Own website only (DTC)"],
    ["Doxa", 3, "s", "Orange-dialed dive watch pioneer that invented the helium escape valve with Rolex. Jacques Cousteau wore one. The SUB line is a cult classic among dive watch collectors. Recently revived with strong retro designs.", "Orange-dial pioneer. Cousteau wore one.", "Oris Aquis, Tudor Black Bay, Sinn U-series — heritage dive watches", "Pioneered the helium escape valve with Rolex; orange dive dial is their signature; Cousteau connection", "30–50 · Dive watch history enthusiasts and vintage aesthetics collectors", 0, "🇨🇭 Switzerland", "Authorized dealers · own website"],
    ["Laco", 3, "t", "Another original B-Uhr producer for the Luftwaffe in WWII. German-made pilot watches with impeccable heritage. The Augsburg and Aachen models faithfully reproduce the original WWII designs.", "Original WWII B-Uhr pilot watch heritage", "Stowa, Sinn, IWC Pilot — German pilot watches", "One of five original WWII B-Uhr producers; Augsburg and Aachen models faithfully reproduce history", "30–50 · Aviation history enthusiasts and pilot watch collectors", 0, "🇩🇪 Germany", "Own website · authorized dealers"],

    # ═══ TIER 4 ═══
    ["Omega", 4, "l", "The Speedmaster went to the moon in 1969 — the only watch flight-qualified by NASA for all manned space missions. The Seamaster is James Bond's watch. The Planet Ocean is a serious dive instrument. These aren't just watches, they're cultural artifacts with impeccable horological credentials.", "Moonwatch. James Bond. Cultural icon.", "Rolex, Breitling, IWC — luxury sport watches $5,000–$12,000", "Only watch on the moon (NASA flight-qualified); James Bond since 1995; co-axial escapement innovation", "28–60 · Status-aware professionals and collectors who want proven luxury with cultural significance", 1, "🇨🇭 Switzerland", "Own boutiques · authorized dealers · Nordstrom · Bloomingdale's"],
    ["Breitling", 4, "s", "Aviation chronograph specialist with a cockpit-instrument aesthetic. The Navitimer's slide rule bezel is an aviation icon. Recently redesigned under CEO Georges Kern with cleaner, more modern styling. Strong pilot heritage, slightly polarizing design.", "The Navitimer — aviation's signature chronograph", "Omega, IWC, TAG Heuer — luxury pilot/sport chronographs", "Slide rule bezel on the Navitimer is the most iconic aviation complication in watchmaking", "30–55 · Aviation professionals and enthusiasts; chrono collectors", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers · Nordstrom · Bloomingdale's"],
    ["IWC Schaffhausen", 4, "l", "German engineering precision meets Swiss watchmaking tradition. The Portugieser and Pilot's Watch are their flagships — understated, perfectly proportioned, and whisper-quiet luxury. If Omega is extroverted, IWC is the quiet intellectual.", "Understated engineering perfection. The Portugieser.", "Omega, Breitling, Panerai — luxury sport watches", "German engineering precision in Swiss tradition; the Portugieser's proportions are studied by designers worldwide", "30–55 · Understated luxury buyers who prefer intellectual over flashy", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers"],
    ["Cartier", 4, "l", "Invented the modern wristwatch — the Santos was designed for aviator Alberto Santos-Dumont in 1904. The Tank is one of the most iconic watch designs ever. Cartier approaches watches as jewelry and art, not instruments.", "Invented the wristwatch. The Tank and Santos.", "Omega, Rolex Datejust, IWC — luxury design icons", "Literally invented the modern wristwatch (Santos, 1904); the Tank is one of the most copied designs in history", "28–60 · Design-conscious luxury buyers who value jewelry craftsmanship as much as horology", 1, "🇫🇷 France", "Own boutiques · Saks · Neiman Marcus · authorized dealers"],
    ["Panerai", 4, "s", "Italian design, Swiss movements, oversized cases, and a devoted cult following. Originally made diving instruments for the Italian Navy. The Luminor's crown-protecting bridge is instantly recognizable. You love the big case or you don't — there's no middle ground.", "Italian Navy dive heritage. The Luminor bridge.", "Omega Seamaster, IWC, Breitling — luxury dive/sport watches", "Italian Navy military heritage is genuine; the Luminor crown bridge is one of the most recognizable design elements in watches", "30–50 · Large-wristed collectors and Italian design enthusiasts with a taste for bold proportions", 0, "🇮🇹 Italy/🇨🇭 Swiss", "Own boutiques · authorized dealers"],
    ["Zenith", 4, "l", "Home of the El Primero — the first automatic chronograph movement, introduced in 1969 at 36,000 vibrations per hour. Rolex used the El Primero in the Daytona for decades. A watchmaker's watchmaker, perpetually undervalued.", "El Primero — first automatic chronograph", "Omega, IWC, Breitling — luxury chronographs", "El Primero was the first automatic chronograph (1969); 36,000 vph remains the benchmark for smooth chronograph seconds", "30–55 · Movement enthusiasts and chronograph purists who value horological innovation", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers"],
    ["Grand Seiko", 4, "l", "At this tier, Grand Seiko is a full luxury contender. Spring Drive is a movement technology unique to Seiko — combining mechanical and electronic regulation for the smoothest sweep in watchmaking. The finishing, the dials, the cases — everything is immaculate.", "Spring Drive — the smoothest sweep in watchmaking", "Omega, Rolex, JLC — luxury watches $5,000–$10,000", "Spring Drive movement technology exists nowhere else; Zaratsu polishing and dial artistry rival any Swiss brand", "30–60 · Connoisseur collectors who value craftsmanship and technology over brand politics", 1, "🇯🇵 Japan", "Grand Seiko boutiques · authorized dealers"],
    ["Hublot", 4, "l", "Love it or hate it — the Big Bang is impossible to ignore. Hublot pioneered mixing rubber straps with gold cases and uses exotic materials like carbon fiber and ceramic. Under LVMH, it's become the flashiest watch in any room. Acquired taste.", "The Big Bang — impossible to ignore", "Omega, Breitling, Panerai — bold luxury sport watches", "Pioneered luxury rubber-strap concept; most aggressive use of exotic materials (carbon, sapphire, ceramic)", "28–45 · Statement-making individuals and athletes who want their watch to announce itself", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers · Saks · Neiman Marcus"],
    ["Chopard", 4, "l", "Swiss luxury house known equally for jewelry and watches. The Alpine Eagle is their modern sports watch, and the L.U.C. line houses genuine manufacture movements with exceptional finishing. Also sponsors the Cannes Film Festival.", "Alpine Eagle and L.U.C. manufacture movements", "Omega, IWC, Blancpain — luxury manufacture watches", "Dual expertise in jewelry and watchmaking; L.U.C. movements are genuinely exceptional", "30–55 · Luxury buyers who appreciate the intersection of jewelry and horology", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers · Neiman Marcus"],
    ["Blancpain", 4, "l", "The world's oldest watch brand (est. 1735) and creators of the Fifty Fathoms — the original modern dive watch that predates the Rolex Submariner. The Villeret dress watches are classically stunning. Owned by Swatch Group.", "Fifty Fathoms — the original modern dive watch", "Omega Seamaster, Rolex Submariner, IWC — luxury dive watches", "Oldest watch brand in the world (est. 1735); Fifty Fathoms created the modern dive watch category before Rolex", "35–60 · History-conscious collectors who value provenance and classical watchmaking", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers"],
    ["Jaeger-LeCoultre", 4, "l", "The 'watchmaker's watchmaker' — JLC has created over 1,400 calibres and supplies movements to other luxury brands including Audemars Piguet and Patek Philippe. The Reverso's swiveling case is a design masterpiece. Perpetually underpriced for its pedigree.", "The Reverso. 1,400+ calibres. Supplies the industry.", "Omega, Cartier, Blancpain — luxury manufacture watches", "Created 1,400+ calibres; supplied movements to Patek and AP; the Reverso's flip case is a design icon", "30–60 · Informed collectors who appreciate that JLC is the backbone of Swiss luxury watchmaking", 1, "🇨🇭 Switzerland", "Own boutiques · authorized dealers · Saks"],

    # ═══ TIER 5 ═══
    ["Rolex", 5, "l", "The most recognized watch brand on Earth and the definition of aspirational luxury. The Submariner, Daytona, and GMT-Master are cultural icons with multi-year waitlists. Rolex watches hold value better than almost any luxury good. The brand IS the luxury watch industry in the public imagination.", "The definitive luxury watch. Submariner. Daytona. GMT.", "Omega, Patek Philippe, AP — the pinnacle of watchmaking", "Most recognized luxury watch brand globally; strongest value retention; cultural icon status across every demographic", "30–70 · Status-conscious professionals, collectors, and anyone who views a watch as a life milestone", 1, "🇨🇭 Switzerland", "Authorized dealers only (strict distribution)"],
    ["Patek Philippe", 5, "l", "You never actually own a Patek Philippe — you merely look after it for the next generation. The most prestigious watchmaker in the world. The Nautilus and Calatrava are beyond watches — they're heirlooms. Resale values can exceed retail by multiples.", "The most prestigious watch brand in the world", "Rolex, AP, Vacheron Constantin — the Holy Trinity of watchmaking", "Highest prestige in watchmaking; perpetual calendars and minute repeaters represent the pinnacle of complications", "35–70+ · Generational wealth holders, serious collectors, and connoisseurs of the absolute finest", 1, "🇨🇭 Switzerland", "Authorized salons only (extremely selective)"],
    ["Audemars Piguet", 5, "l", "The Royal Oak, designed by Gerald Genta in 1972, literally invented the luxury steel sports watch category. AP defined an entire aesthetic — the octagonal bezel, exposed screws, and tapisserie dial are now copied by everyone. Owned by the founding families to this day.", "The Royal Oak invented the luxury sports watch", "Patek Philippe, Rolex, Vacheron Constantin — the Holy Trinity", "The Royal Oak created the luxury steel sports watch category; still family-owned after 148 years", "30–60 · Bold collectors and trendsetters who want the most architecturally distinctive luxury watch", 1, "🇨🇭 Switzerland", "AP boutiques · authorized dealers (very selective)"],
    ["Vacheron Constantin", 5, "l", "The oldest continuously operating watch manufacturer (est. 1755). The Overseas, Patrimony, and Historiques lines represent the absolute pinnacle of classical watchmaking. Less flashy than Rolex or AP, more refined, more exclusive. The Geneva Seal is their quality standard.", "Oldest continuous manufacturer. The pinnacle of refinement.", "Patek Philippe, AP, A. Lange & Söhne — ultra-luxury manufacture", "Oldest continuously operating watchmaker (1755); Geneva Seal quality standard represents absolute finishing excellence", "40–70+ · Ultra-high-net-worth collectors who prefer discretion over recognition", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers (very selective)"],
    ["A. Lange & Söhne", 5, "d", "The best of German watchmaking — based in Glashütte, Saxony. Every movement is assembled twice (disassembled, cleaned, then reassembled) and hand-finished with German silver plates. The Lange 1's off-center dial and outsized date are instantly recognizable. Perhaps the finest finishing in all of watchmaking.", "Finest finishing in watchmaking. Assembled twice.", "Patek Philippe, Vacheron Constantin, Breguet — ultra-luxury dress watches", "Every movement assembled twice; German silver plates and hand-finishing represent arguably the finest finishing anywhere", "35–70+ · Finishing connoisseurs and German engineering devotees who value craft above all else", 0, "🇩🇪 Germany", "Own boutiques · authorized dealers (very selective)"],
    ["Richard Mille", 5, "l", "The most expensive watches in regular production — most pieces start at $150,000+. Tonneau-shaped cases in exotic materials (carbon TPT, sapphire, graphene) with skeletonized movements. Worn by Rafael Nadal, Drake, and Jay-Z. The brand is essentially engineering excess as a lifestyle signal.", "Engineering excess. $150K+ starting price.", "Audemars Piguet, Hublot, Jacob & Co. — ultra-luxury statement watches", "Most expensive regular production watches; exotic materials and tonneau cases worn by global athletes and entertainers", "25–50 · Ultra-high-net-worth individuals who want the most visible wealth signal in watchmaking", 0, "🇨🇭 Switzerland", "Own boutiques only (invitation required for some models)"],
    ["Breguet", 5, "d", "Abraham-Louis Breguet invented the tourbillon, the perpetual calendar, and the first wristwatch (for the Queen of Naples in 1810). Half of modern watchmaking exists because of Breguet. The coin-edge case, guilloché dials, and Breguet numerals are timeless.", "Invented the tourbillon. Half of modern horology.", "Patek Philippe, A. Lange & Söhne, Vacheron Constantin — ultra-luxury classical", "Invented the tourbillon, perpetual calendar, and first wristwatch; more innovations than arguably any other brand", "40–70+ · Horological historians and collectors who buy based on invention and innovation heritage", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers"],
    ["F.P. Journe", 5, "d", "The most collectible independent watchmaker alive. François-Paul Journe produces roughly 900 watches per year — each with movements in solid gold. The Chronomètre Bleu and Resonance are grail pieces. Resale values have exploded.", "900 watches/year. Solid gold movements. Grail status.", "A. Lange & Söhne, Patek Philippe, De Bethune — ultra-luxury independents", "Only 900 pieces per year with solid gold movements; highest appreciation rate in modern watchmaking", "35–65 · Ultra-serious collectors who view watches as both art and investment", 0, "🇫🇷 France/🇨🇭 Swiss", "Own boutiques (Paris, Tokyo, Miami, Hong Kong)"],
    ["H. Moser & Cie", 5, "d", "Known for the fumé (smoked) dials — gradient color effects achieved through traditional lacquering techniques. The Endeavour and Streamliner lines are strikingly modern for a heritage brand. Also known for provocative marketing stunts.", "Fumé dials — the most beautiful gradient in watches", "A. Lange & Söhne, F.P. Journe, Vacheron Constantin — ultra-luxury independents", "Fumé dial technique produces the most mesmerizing color gradients in watchmaking; provocative brand personality", "30–55 · Modern luxury collectors who want traditional craftsmanship with contemporary attitude", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers"],
    ["Piaget", 5, "d", "Ultra-thin watchmaking specialist — Piaget has held the record for the world's thinnest watch multiple times. The Altiplano line is impossibly slim. Also a major jewelry brand, so their gem-set pieces are exceptional.", "World's thinnest watches — the Altiplano", "Patek Philippe Calatrava, JLC, Vacheron Constantin — ultra-luxury dress watches", "Holds multiple ultra-thin records; strongest intersection of haute horlogerie and high jewelry", "35–60 · Slim-profile enthusiasts and jewelry-watch crossover collectors", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers · Neiman Marcus"],
    ["Girard-Perregaux", 5, "l", "Home of the Laureato (a 1975 Gerald Genta design) and the Three Bridges tourbillon — one of the most architecturally striking movements ever made. 230+ years of heritage. Perpetually undervalued by the market.", "Three Bridges tourbillon — architectural movement art", "AP Royal Oak, Vacheron Constantin, Patek Philippe — luxury sports and complications", "Three Bridges tourbillon is one of the most visually striking movements ever; 230+ years of heritage", "35–60 · Movement architecture enthusiasts and collectors who seek undervalued Swiss heritage", 0, "🇨🇭 Switzerland", "Own boutiques · authorized dealers"],
    ["MB&F", 5, "l", "Maximilian Büsser and Friends create watches that look like spaceships, insects, and robots. Each 'Horological Machine' is a wearable kinetic sculpture. This is watchmaking as avant-garde art — the most creative brand in the industry.", "Horological Machines — watches as kinetic sculpture", "Richard Mille, Urwerk, De Bethune — avant-garde luxury", "Most creatively uninhibited brand in watchmaking; every piece is a wearable kinetic sculpture", "30–55 · Art collectors and avant-garde enthusiasts who want wearable sculptural art", 0, "🇨🇭 Switzerland", "Own M.A.D. Gallery · select authorized dealers"],
]

# Template matches existing brand_cosmos.html exactly
def gen_html():
    tier_counts = {1:0,2:0,3:0,4:0,5:0}
    for b in BRANDS:
        tier_counts[b[1]] += 1
    total = len(BRANDS)

    cat_js = "const CAT={" + ",".join(f'{k}:["{v[0]}","{v[1]}","{v[2]}"]' for k,v in CATS.items()) + "};"
    tiers_js_parts = []
    for t, info in TIERS.items():
        tiers_js_parts.append(f'{t}:{{name:"{info["name"]}",price:"{info["price"]}",\n  mktg:"{info["mktg"]}"}}')
    tiers_js = "const TIERS={" + ",\n".join(tiers_js_parts) + "};"

    brands_js = "const B=[\n"
    for b in BRANDS:
        parts = [json.dumps(b[0]), str(b[1]), json.dumps(b[2])]
        for i in range(3, 8):
            parts.append(json.dumps(b[i]) if b[i] else '""')
        parts.append(str(b[8]))  # star
        parts.append(json.dumps(b[9]) if b[9] else '""')  # country
        parts.append(json.dumps(b[10]) if b[10] else '""')  # distribution
        brands_js += "[" + ",".join(parts) + "],\n"
    brands_js += "];"

    return f'''<title>Men's watch brand tiers</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;500;600;700;800&family=Outfit:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
:root{{
  --bg:#0B1120;--bg2:#111A2E;--card:#172033;--card-h:#1D2840;
  --fg:#E8ECF2;--fg2:#94A3B8;--fg3:#64748B;--line:#1E293B;
  --m:#60A5FA;--h:#FBBF24;--s:#34D399;--t:#A78BFA;--a:#F472B6;--g:#94A3B8;
  --m-bg:rgba(96,165,250,.12);--h-bg:rgba(251,191,36,.1);--s-bg:rgba(52,211,153,.1);
  --t-bg:rgba(167,139,250,.1);--a-bg:rgba(244,114,182,.1);--g-bg:rgba(148,163,184,.07);
  --t1:#64748B;--t2:#3B82F6;--t3:#F59E0B;--t4:#8B5CF6;--t5:#EC4899;
  --fd:'Bricolage Grotesque',system-ui,sans-serif;
  --fb:'Outfit',system-ui,sans-serif;
  color-scheme:dark;
}}
@media(prefers-color-scheme:light){{:root:not([data-theme="dark"]){{
  --bg:#F8FAFC;--bg2:#F1F5F9;--card:#FFF;--card-h:#F8FAFC;
  --fg:#0F172A;--fg2:#475569;--fg3:#94A3B8;--line:#E2E8F0;
  --m:#2563EB;--h:#D97706;--s:#059669;--t:#7C3AED;--a:#DB2777;--g:#64748B;
  --m-bg:rgba(37,99,235,.07);--h-bg:rgba(217,119,6,.07);--s-bg:rgba(5,150,105,.07);
  --t-bg:rgba(124,58,237,.07);--a-bg:rgba(219,39,119,.07);--g-bg:rgba(100,116,139,.05);
  --t1:#94A3B8;--t2:#60A5FA;--t3:#F59E0B;--t4:#A78BFA;--t5:#F472B6;
  color-scheme:light;
}}}}
:root[data-theme="light"]{{
  --bg:#F8FAFC;--bg2:#F1F5F9;--card:#FFF;--card-h:#F8FAFC;
  --fg:#0F172A;--fg2:#475569;--fg3:#94A3B8;--line:#E2E8F0;
  --m:#2563EB;--h:#D97706;--s:#059669;--t:#7C3AED;--a:#DB2777;--g:#64748B;
  --m-bg:rgba(37,99,235,.07);--h-bg:rgba(217,119,6,.07);--s-bg:rgba(5,150,105,.07);
  --t-bg:rgba(124,58,237,.07);--a-bg:rgba(219,39,119,.07);--g-bg:rgba(100,116,139,.05);
  --t1:#94A3B8;--t2:#60A5FA;--t3:#F59E0B;--t4:#A78BFA;--t5:#F472B6;
  color-scheme:light;
}}
*{{box-sizing:border-box;margin:0}}
html{{scroll-behavior:smooth}}
body{{background:var(--bg);color:var(--fg);font:400 15px/1.6 var(--fb);
  padding-left:max(16px,env(safe-area-inset-left,0px));
  padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:0;min-height:100vh}}
@media(prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition-duration:0s!important}}}}
.wrap{{max-width:960px;margin:0 auto;padding:40px 0 80px}}
h1,h2,h3{{font-family:var(--fd);text-wrap:balance}}
.hero{{padding:40px 0 24px;text-align:center}}
.hero .kicker{{font:600 11px/1 var(--fd);letter-spacing:.2em;text-transform:uppercase;color:var(--fg3);margin-bottom:16px}}
.hero h1{{font-size:clamp(28px,6vw,48px);font-weight:800;line-height:1.08;letter-spacing:-.03em}}
.hero h1 em{{font-style:normal;background:linear-gradient(135deg,var(--t3),var(--t5),var(--t2));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}}
.hero p{{margin:14px auto 0;color:var(--fg2);max-width:48ch;font-size:15px;line-height:1.65}}
.stats{{display:flex;justify-content:center;flex-wrap:wrap;gap:28px;margin-top:28px}}
.stat b{{font:700 26px/1 var(--fd);display:block}}
.stat small{{font:500 11px/1 var(--fb);color:var(--fg3);text-transform:uppercase;letter-spacing:.06em;margin-top:4px;display:block}}
.pyramid{{display:flex;flex-direction:column;align-items:center;gap:5px;padding:32px 0 16px}}
.pyramid.out{{opacity:0;transform:scale(.96);pointer-events:none;position:absolute}}
.pyr-tier{{display:flex;align-items:center;gap:12px;padding:14px 22px;border-radius:12px;cursor:pointer;border:1px solid transparent;transition:all .35s ease;position:relative;overflow:visible}}
.pyr-tier::before{{content:"";position:absolute;inset:0;border-radius:12px;opacity:0;transition:opacity .3s}}
.pyr-tier:hover{{transform:scale(1.03)}}.pyr-tier:hover::before{{opacity:1}}
.pyr-tier .tn{{font:800 22px/1 var(--fd);opacity:.5;min-width:28px}}
.pyr-tier .tname{{font:600 14px/1.2 var(--fd);flex:1;min-width:0}}
.pyr-tier .tprice{{font:400 12px/1 var(--fb);color:var(--fg2)}}
.pyr-tier .tcount{{font:500 12px/1 var(--fb);color:var(--fg3);white-space:nowrap}}
.pyr-tier[data-t="5"]{{width:28%;background:rgba(236,72,153,.08);border-color:rgba(236,72,153,.2)}}
.pyr-tier[data-t="5"]::before{{background:rgba(236,72,153,.12)}}.pyr-tier[data-t="5"] .tn{{color:var(--t5)}}
.pyr-tier[data-t="4"]{{width:40%;background:rgba(139,92,246,.08);border-color:rgba(139,92,246,.2)}}
.pyr-tier[data-t="4"]::before{{background:rgba(139,92,246,.12)}}.pyr-tier[data-t="4"] .tn{{color:var(--t4)}}
.pyr-tier[data-t="3"]{{width:54%;background:rgba(245,158,11,.1);border-color:rgba(245,158,11,.25)}}
.pyr-tier[data-t="3"]::before{{background:rgba(245,158,11,.14)}}.pyr-tier[data-t="3"] .tn{{color:var(--t3)}}
.pyr-tier[data-t="2"]{{width:70%;background:rgba(59,130,246,.07);border-color:rgba(59,130,246,.18)}}
.pyr-tier[data-t="2"]::before{{background:rgba(59,130,246,.1)}}.pyr-tier[data-t="2"] .tn{{color:var(--t2)}}
.pyr-tier[data-t="1"]{{width:88%;background:rgba(100,116,139,.07);border-color:rgba(100,116,139,.18)}}
.pyr-tier[data-t="1"]::before{{background:rgba(100,116,139,.1)}}.pyr-tier[data-t="1"] .tn{{color:var(--t1)}}
.pyr-hint{{text-align:center;color:var(--fg3);font-size:13px;margin-top:12px;font-style:italic}}
.star-legend{{font-size:13px;color:var(--fg3);margin-top:8px;letter-spacing:.02em;background:linear-gradient(90deg,transparent,var(--bg2),transparent);display:inline-block;padding:4px 16px;border-radius:99px}}
.field-legend{{text-align:center;color:var(--fg3);font-size:12px;padding:8px 0;border-top:1px solid var(--line);margin-top:4px}}
.global-search{{max-width:420px;margin:24px auto 0;position:relative}}
.gsearch{{width:100%;padding:12px 16px;font-size:15px;border-radius:12px}}
.gs-results{{display:flex;flex-wrap:wrap;gap:6px;padding:12px 0;min-height:0}}
.gs-results:empty{{padding:0}}
.gs-node{{display:inline-flex;align-items:center;gap:6px;padding:7px 12px;border-radius:10px;background:var(--cat-bg);border:1px solid transparent;font:500 13px/1.2 var(--fb);color:var(--fg);cursor:pointer;transition:all .25s ease;animation:popIn .35s cubic-bezier(.34,1.56,.64,1) forwards;opacity:0;transform:scale(0)}}
.gs-node .cd{{width:8px;height:8px;border-radius:50%;flex-shrink:0;box-shadow:0 0 6px var(--cat-c)}}
.gs-node .star{{font-size:10px;color:var(--cat-c);margin-left:1px}}
.gs-node .tbadge{{font:600 10px/1 var(--fd);padding:2px 6px;border-radius:4px;margin-left:4px;opacity:.7}}
.gs-node:hover{{border-color:var(--cat-c);background:var(--card-h);transform:scale(1.06)}}
.expanded{{display:none;animation:fadeIn .35s ease}}.expanded.show{{display:block}}
@keyframes fadeIn{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:translateY(0)}}}}
.exp-top{{display:flex;align-items:center;gap:12px;margin-bottom:20px;flex-wrap:wrap}}
.back-btn{{background:var(--card);border:1px solid var(--line);border-radius:8px;color:var(--fg2);font:500 13px var(--fb);padding:7px 14px;cursor:pointer;transition:all .2s}}
.back-btn:hover{{color:var(--fg);border-color:var(--fg3)}}
.tier-tabs{{display:flex;gap:4px;flex:1;justify-content:flex-end}}
.tier-tab{{width:34px;height:34px;border-radius:8px;border:1px solid var(--line);background:transparent;color:var(--fg3);font:700 14px var(--fd);cursor:pointer;transition:all .2s;display:flex;align-items:center;justify-content:center}}
.tier-tab:hover{{color:var(--fg);border-color:var(--fg2)}}
.tier-tab.on{{color:#fff;border-color:transparent}}
.tier-tab[data-t="1"].on{{background:var(--t1)}}.tier-tab[data-t="2"].on{{background:var(--t2)}}
.tier-tab[data-t="3"].on{{background:var(--t3)}}.tier-tab[data-t="4"].on{{background:var(--t4)}}
.tier-tab[data-t="5"].on{{background:var(--t5)}}
.exp-header{{margin-bottom:20px}}
.exp-header h2{{font-size:clamp(22px,4vw,32px);font-weight:800;letter-spacing:-.02em}}
.exp-header .price-tag{{font:500 14px var(--fb);color:var(--fg2);margin-top:4px}}
.exp-header .mktg{{margin-top:14px;padding:14px 18px;border-radius:10px;background:var(--bg2);border-left:3px solid var(--tier-c,var(--fg3));font-size:14px;color:var(--fg2);line-height:1.65}}
.exp-header .mktg b{{color:var(--fg);font-weight:600;font-family:var(--fd)}}
.exp-controls{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px;position:sticky;top:env(safe-area-inset-top,0px);z-index:10;background:var(--bg);padding:10px 0;border-bottom:1px solid var(--line)}}
body::before{{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:11;background:var(--bg)}}
.search-box{{flex:1;min-width:160px;max-width:260px;padding:7px 12px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--fg);font:400 13px var(--fb);outline:none;transition:border .2s}}
.search-box:focus{{border-color:var(--m)}}.search-box::placeholder{{color:var(--fg3)}}
.pill{{display:inline-flex;align-items:center;gap:5px;padding:5px 12px;border:1px solid var(--line);border-radius:99px;background:transparent;color:var(--fg2);font:500 12px var(--fb);cursor:pointer;transition:all .2s;white-space:nowrap}}
.pill:hover{{border-color:var(--fg3);color:var(--fg)}}
.pill .dot{{width:7px;height:7px;border-radius:50%}}
.pill.on{{border-color:transparent;color:#fff}}
.pill[data-c="all"].on{{background:var(--fg);color:var(--bg)}}
.pill[data-c="d"].on{{background:var(--m)}}.pill[data-c="t"].on{{background:var(--h);color:#000}}
.pill[data-c="s"].on{{background:var(--s);color:#000}}.pill[data-c="l"].on{{background:var(--t)}}
.pill[data-c="c"].on{{background:var(--a)}}.pill[data-c="i"].on{{background:var(--g)}}
.brand-field{{display:flex;flex-wrap:wrap;gap:7px;padding:8px 0 24px;min-height:120px}}
.bnode{{display:inline-flex;align-items:center;gap:6px;padding:8px 14px;border-radius:10px;background:var(--cat-bg);border:1px solid transparent;font:500 13px/1.2 var(--fb);color:var(--fg);cursor:pointer;transition:all .25s ease;opacity:0;transform:scale(0)}}
.bnode.pop{{animation:popIn .4s cubic-bezier(.34,1.56,.64,1) forwards}}
.bnode .cd{{width:8px;height:8px;border-radius:50%;flex-shrink:0;box-shadow:0 0 6px var(--cat-c)}}
.bnode .star{{font-size:10px;color:var(--cat-c);margin-left:1px}}
.bnode:hover{{border-color:var(--cat-c);background:var(--card-h);transform:scale(1.06);box-shadow:0 0 16px rgba(0,0,0,.3)}}
@keyframes popIn{{0%{{opacity:0;transform:scale(0)}}70%{{opacity:1;transform:scale(1.12)}}100%{{opacity:1;transform:scale(1)}}}}
.d-overlay{{position:fixed;inset:0;z-index:50;background:rgba(0,0,0,.55);backdrop-filter:blur(6px);opacity:0;pointer-events:none;transition:opacity .25s}}
.d-overlay.show{{opacity:1;pointer-events:auto}}
.d-panel{{position:fixed;bottom:0;left:0;right:0;z-index:51;max-height:75vh;overflow-y:auto;background:var(--card);border-top:1px solid var(--line);border-radius:18px 18px 0 0;padding:28px max(20px,env(safe-area-inset-left,0px)) max(28px,env(safe-area-inset-bottom,0px));transform:translateY(100%);transition:transform .3s ease}}
.d-overlay.show .d-panel{{transform:translateY(0)}}
@media(min-width:640px){{.d-panel{{position:fixed;top:50%;left:50%;bottom:auto;right:auto;transform:translate(-50%,-50%) scale(.92);max-width:520px;width:calc(100% - 48px);max-height:80vh;border-radius:18px;border:1px solid var(--line);padding:32px}}.d-overlay.show .d-panel{{transform:translate(-50%,-50%) scale(1)}}}}
.d-panel .xbtn{{position:absolute;top:14px;right:14px;width:32px;height:32px;border:none;background:var(--bg2);border-radius:8px;color:var(--fg2);font:500 18px var(--fb);cursor:pointer;display:flex;align-items:center;justify-content:center}}
.d-panel .xbtn:hover{{background:var(--line);color:var(--fg)}}
.dp-cat{{display:inline-flex;align-items:center;gap:6px;font:600 11px/1 var(--fd);letter-spacing:.12em;text-transform:uppercase;color:var(--fg2);margin-bottom:12px}}
.dp-cat .cd{{width:9px;height:9px;border-radius:50%}}
.dp-name{{font:800 26px/1.1 var(--fd);letter-spacing:-.02em}}
.dp-tier{{font:500 13px/1 var(--fb);color:var(--fg3);margin-top:6px}}
.dp-desc{{margin-top:18px;color:var(--fg2);line-height:1.75;font-size:15px}}
.dp-known{{margin-top:18px;padding:14px 16px;border-radius:10px;background:var(--bg2);border-left:3px solid var(--cat-c,var(--fg3))}}
.dp-known .kl{{font:600 10px/1 var(--fd);letter-spacing:.1em;text-transform:uppercase;color:var(--fg3);margin-bottom:5px}}
.dp-known p{{color:var(--fg);font-size:14px;line-height:1.5}}
.dp-pop,.dp-pod,.dp-aud{{margin-top:14px;padding:12px 14px;border-radius:10px;background:var(--bg2);font-size:14px;line-height:1.6}}
.dp-pop .kl,.dp-pod .kl,.dp-aud .kl{{font:600 10px/1 var(--fd);letter-spacing:.1em;text-transform:uppercase;color:var(--fg3);margin-bottom:5px}}
.dp-pop p,.dp-pod p,.dp-aud p{{color:var(--fg2)}}
.dp-dist{{margin-top:14px;padding:12px 14px;border-radius:10px;background:var(--bg2);font-size:14px;line-height:1.6;border-left:3px solid var(--m)}}
.dp-dist .kl{{font:600 10px/1 var(--fd);letter-spacing:.1em;text-transform:uppercase;color:var(--fg3);margin-bottom:5px}}
.dp-dist p{{color:var(--fg2)}}
.dp-pod{{border-left:3px solid var(--cat-c,var(--fg3))}}
.dp-aud{{border-left:3px solid var(--fg3);opacity:.85}}.dp-aud p{{font-size:13px}}
.foot{{margin-top:48px;padding:20px 0;border-top:1px solid var(--line);color:var(--fg3);font-size:12px;text-align:center}}
@media(max-width:600px){{
  .hero h1{{font-size:24px}}.stat b{{font-size:20px}}
  .pyr-tier{{padding:10px 14px}}.pyr-tier .tn{{font-size:18px}}.pyr-tier .tname{{font-size:12px}}.pyr-tier .tcount{{display:none}}
  .pyr-tier[data-t="5"]{{width:55%}}.pyr-tier[data-t="4"]{{width:65%}}.pyr-tier[data-t="3"]{{width:76%}}.pyr-tier[data-t="2"]{{width:88%}}.pyr-tier[data-t="1"]{{width:100%}}
  .brand-field{{gap:5px}}.bnode{{padding:6px 10px;font-size:12px}}.tier-tabs{{justify-content:center}}
}}
</style>

<div class="wrap">
<header class="hero">
  <div class="kicker">{total}+ brands · 5 tiers · no sugarcoating</div>
  <h1>The honest guide to<br><em>men's watches</em></h1>
  <p>Every watch brand worth knowing, from Casio to Patek Philippe, mapped by quality, price, and positioning. Click a tier to explore.</p>
  <p class="star-legend">★ = Omkar's personal picks</p>
  <div class="stats"><div class="stat"><b id="cnt">0</b><small>Brands</small></div><div class="stat"><b>5</b><small>Tiers</small></div><div class="stat"><b>$20 – $200k+</b><small>Range</small></div></div>
</header>

<div class="pyramid" id="pyramid">
  <div class="pyr-tier" data-t="5"><span class="tn">5</span><span class="tname">Ultra-Luxury / Haute Horlogerie</span><span class="tprice">$20k+</span><span class="tcount" id="c5"></span></div>
  <div class="pyr-tier" data-t="4"><span class="tn">4</span><span class="tname">Luxury</span><span class="tprice">$5k–$20k</span><span class="tcount" id="c4"></span></div>
  <div class="pyr-tier" data-t="3"><span class="tn">3</span><span class="tname">Mid-Luxury</span><span class="tprice">$1k–$5k</span><span class="tcount" id="c3"></span></div>
  <div class="pyr-tier" data-t="2"><span class="tn">2</span><span class="tname">Enthusiast</span><span class="tprice">$200–$1k</span><span class="tcount" id="c2"></span></div>
  <div class="pyr-tier" data-t="1"><span class="tn">1</span><span class="tname">Entry Level</span><span class="tprice">$20–$200</span><span class="tcount" id="c1"></span></div>
  <div class="pyr-hint">↑ Click a tier to explore brands</div>
  <div class="global-search" id="gsWrap">
    <input type="search" class="search-box gsearch" id="gsrch" placeholder="Search all {total} watch brands…" autocomplete="off">
    <div class="gs-results" id="gsResults"></div>
  </div>
</div>

<div class="expanded" id="exp">
  <div class="exp-top">
    <button class="back-btn" id="backBtn">← Pyramid</button>
    <div class="tier-tabs" id="tierTabs"></div>
  </div>
  <div class="exp-header" id="expHead"></div>
  <div class="exp-controls" id="expCtrl"></div>
  <div class="brand-field" id="field"></div>
  <div class="field-legend"><span class="star" style="color:var(--m)">★</span> = Omkar's personal picks · 🇨🇭 = Country of origin</div>
</div>

<footer class="foot">Personalized for Omkar · Honest watch brand guide</footer>
</div>

<div class="d-overlay" id="dov">
  <div class="d-panel"><button class="xbtn" id="xbtn">×</button><div id="dc"></div></div>
</div>

<script>
{cat_js}
const TC={{"1":"--t1","2":"--t2","3":"--t3","4":"--t4","5":"--t5"}};
{tiers_js}
{brands_js}

function $(id){{return document.getElementById(id)}}
function esc(s){{if(!s)return"";const d=document.createElement("div");d.textContent=s;return d.innerHTML}}
let curTier=0,activeF="all",searchT="";
const counts={{1:0,2:0,3:0,4:0,5:0}};
B.forEach(b=>counts[b[1]]++);
for(let t=1;t<=5;t++){{const el=$("c"+t);if(el)el.textContent=counts[t]+" brands"}}
$("cnt").textContent=B.length;

/* GLOBAL SEARCH */
const gsrch=$("gsrch"),gsResults=$("gsResults");
const tierColors={{"1":"var(--t1)","2":"var(--t2)","3":"var(--t3)","4":"var(--t4)","5":"var(--t5)"}};
const tierNames={{"1":"T1","2":"T2","3":"T3","4":"T4","5":"T5"}};
if(gsrch) gsrch.addEventListener("input",e=>{{
  const q=e.target.value.toLowerCase().trim();
  gsResults.innerHTML="";
  if(!q||q.length<1) return;
  const matches=B.filter(b=>b[0].toLowerCase().includes(q));
  matches.forEach((b,i)=>{{
    const c=b[2],ci=CAT[c],t=b[1];
    const el=document.createElement("span");
    el.className="gs-node";
    el.style.setProperty("--cat-c","var("+ci[1]+")");
    el.style.setProperty("--cat-bg","var("+ci[2]+")");
    el.style.animationDelay=(i*40)+"ms";
    el.innerHTML=`<span class="cd" style="background:var(${{ci[1]}})"></span>${{b[9]?b[9].split(" ")[0]+" ":""}}${{esc(b[0])}}${{b[8]?'<span class="star">★</span>':""}}<span class="tbadge" style="background:${{tierColors[t]}};color:#fff">${{tierNames[t]}}</span>`;
    el.addEventListener("click",()=>showDetail(b));
    gsResults.appendChild(el);
  }});
}});

/* PYRAMID CLICKS */
document.querySelectorAll(".pyr-tier").forEach(el=>{{
  el.addEventListener("click",()=>openTier(+el.dataset.t));
}});

function openTier(t){{
  curTier=t;activeF="all";searchT="";
  $("pyramid").classList.add("out");
  const exp=$("exp");exp.classList.add("show");
  const info=TIERS[t];
  const tierC="var("+TC[t]+")";
  $("expHead").innerHTML=`<h2 style="color:${{tierC}}">Tier ${{t}}: ${{info.name}}</h2><div class="price-tag">${{info.price}}</div><div class="mktg" style="--tier-c:${{tierC}}">${{info.mktg}}</div>`;
  let tabs="";for(let i=5;i>=1;i--)tabs+=`<button class="tier-tab${{i===t?" on":""}}" data-t="${{i}}">${{i}}</button>`;
  $("tierTabs").innerHTML=tabs;
  $("tierTabs").querySelectorAll(".tier-tab").forEach(btn=>btn.addEventListener("click",()=>openTier(+btn.dataset.t)));
  buildControls();renderBrands();
  window.scrollTo({{top:0,behavior:"smooth"}});
}}

$("backBtn").addEventListener("click",()=>{{
  $("exp").classList.remove("show");$("pyramid").classList.remove("out");
}});

function buildControls(){{
  let html=`<input type="search" class="search-box" id="srch" placeholder="Search tier ${{curTier}}…" autocomplete="off">`;
  html+=`<button class="pill on" data-c="all">All</button>`;
  for(const[k,v] of Object.entries(CAT)){{
    html+=`<button class="pill" data-c="${{k}}"><span class="dot" style="background:var(${{v[1]}})"></span>${{v[0]}}</button>`;
  }}
  $("expCtrl").innerHTML=html;
  $("srch").addEventListener("input",e=>{{searchT=e.target.value.toLowerCase().trim();applyFilters()}});
  $("expCtrl").querySelectorAll(".pill").forEach(p=>p.addEventListener("click",()=>{{
    $("expCtrl").querySelectorAll(".pill").forEach(x=>x.classList.remove("on"));p.classList.add("on");
    activeF=p.dataset.c;applyFilters();
  }}));
}}

function renderBrands(){{
  const field=$("field");field.innerHTML="";
  const tb=B.filter(b=>b[1]===curTier);
  tb.forEach((b,i)=>{{
    const c=b[2],ci=CAT[c];
    const el=document.createElement("span");
    el.className="bnode";el.dataset.cat=c;el.dataset.name=b[0].toLowerCase();
    el.style.setProperty("--cat-c","var("+ci[1]+")");
    el.style.setProperty("--cat-bg","var("+ci[2]+")");
    el.innerHTML=`<span class="cd" style="background:var(${{ci[1]}})"></span>${{b[9]?b[9].split(" ")[0]+" ":""}}${{esc(b[0])}}${{b[8]?'<span class="star">★</span>':""}}`;
    el.addEventListener("click",()=>showDetail(b));
    field.appendChild(el);
    requestAnimationFrame(()=>setTimeout(()=>el.classList.add("pop"),i*35));
  }});
}}

function applyFilters(){{
  document.querySelectorAll(".bnode").forEach(el=>{{
    const c=el.dataset.cat,n=el.dataset.name;
    const catOk=activeF==="all"||c===activeF;
    const sOk=!searchT||n.includes(searchT);
    el.style.display=(catOk&&sOk)?"":"none";
  }});
}}

function showDetail(b){{
  const c=b[2],ci=CAT[c];
  const dov=$("dov");dov.classList.add("show");
  $("dc").innerHTML=`<div class="dp-cat"><span class="cd" style="background:var(${{ci[1]}})"></span>${{ci[0]}}</div><div class="dp-name">${{b[9]?b[9].split(" ")[0]+" ":""}}${{esc(b[0])}}</div><div class="dp-tier">Tier ${{b[1]}} · ${{esc(TIERS[b[1]].price)}}${{b[9]?" · "+esc(b[9])+"":""}}</div><div class="dp-desc">${{esc(b[3])}}</div>${{b[4]?`<div class="dp-known"><div class="kl">Known for</div><p>${{esc(b[4])}}</p></div>`:""}}${{b[10]?`<div class="dp-dist"><div class="kl">Where to buy</div><p>${{esc(b[10])}}</p></div>`:""}}${{b[5]?`<div class="dp-pop"><div class="kl">Points of Parity</div><p>${{esc(b[5])}}</p></div>`:""}}${{b[6]?`<div class="dp-pod"><div class="kl">Points of Differentiation</div><p>${{esc(b[6])}}</p></div>`:""}}${{b[7]?`<div class="dp-aud"><div class="kl">Target Audience</div><p>${{esc(b[7])}}</p></div>`:""`}}`;
  document.body.style.overflow="hidden";
}}

$("dov").addEventListener("click",e=>{{if(e.target===$("dov"))closeDetail()}});
$("xbtn").addEventListener("click",closeDetail);
document.addEventListener("keydown",e=>{{if(e.key==="Escape")closeDetail()}});
function closeDetail(){{$("dov").classList.remove("show");document.body.style.overflow=""}}
</script>'''

if __name__ == "__main__":
    html = gen_html()
    with open("/home/claude/menswear-brand-guide/src/watches.html", "w") as f:
        f.write(html)
    print(f"Generated watches.html with {len(BRANDS)} brands")
