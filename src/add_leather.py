#!/usr/bin/env python3
"""Add Leather Goods category to prism.html"""
import json, re

LEATHER_GUIDE = {
    "id": "leather",
    "label": "Leather Goods",
    "source": "leather.html",
    "cats": [
        {"id": "w", "name": "Wallets"},
        {"id": "b", "name": "Belts"},
        {"id": "c", "name": "Card Holders"},
        {"id": "a", "name": "All Leather Goods"}
    ],
    "tiers": [
        {"n": 1, "name": "Mass Market / Fast Fashion", "price": "$15–$50",
         "note": "<b>Functional filler.</b> Generic wallets and belts from fast-fashion chains and Amazon house brands. Bonded leather or synthetic materials that crack and peel within a year. You buy these because you need something in your pocket or through your belt loops — zero emotional attachment."},
        {"n": 2, "name": "Solid Everyday Brands", "price": "$40–$120",
         "note": "<b>Real leather, real brand.</b> Genuine leather from recognizable names. A Tommy Hilfiger wallet or a Fossil belt says you care enough to pick something decent. Quality lasts 2–3 years with daily use. The sweet spot for most men who want something presentable without overthinking it."},
        {"n": 3, "name": "Contemporary / Elevated", "price": "$80–$300",
         "note": "<b>Craft-forward design.</b> Full-grain leather, thoughtful construction, and brands built specifically around leather goods. Bellroy redesigned the wallet category with slim profiles. Shinola brings American manufacturing heritage. Each piece is a considered purchase you'll use for years."},
        {"n": 4, "name": "Premium Contemporary", "price": "$200–$600",
         "note": "<b>Artisan territory.</b> Italian tanneries, hand-stitched edges, and heritage workshops that have been working leather for generations. Ettinger supplies the British Royal Family. Il Bisonte has been hand-dying leather in Florence since 1970. These are buy-once, keep-forever pieces."},
        {"n": 5, "name": "Designer / Luxury", "price": "$400–$1,500+",
         "note": "<b>Status meets craft.</b> Two plays: stealth wealth (Bottega Veneta's intrecciato, Berluti's patina leather — zero logos, insane craftsmanship) and status signaling (Gucci's GG buckle, Louis Vuitton's monogram — the belt or wallet IS the flex). At this tier, you're paying for the house's identity as much as the leather."}
    ],
    "brands": [
        # ── Tier 1: Mass Market ──
        {"name": "Amazon Essentials", "tier": 1, "cat": "a", "desc": "Bare minimum leather goods. Generic wallets and belts delivered tomorrow with zero design intent. Bonded leather that cracks within months. Buy when you literally need something by Friday.",
         "known": "Cheapest option that ships overnight", "pop": "Hanes, Walmart house brand — commodity accessories",
         "pod": "Next-day delivery convenience; zero design but maximum availability",
         "audience": "All ages · Anyone who needs a wallet or belt tomorrow and doesn't care about brand",
         "star": False, "country": "🇺🇸 USA", "dist": "Amazon only",
         "tags": ["commodity", "convenient"], "fame": 1,
         "price_anchor": "Leather bifold · $12", "who_wears": "Convenience buyers", "entry_point": "Leather bifold wallet"},

        {"name": "Dockers", "tier": 1, "cat": "b", "desc": "Basic dress belts from the khaki brand. Genuine leather construction that holds up for a year or two of daily wear. The belt you buy at Kohl's because you forgot you needed one.",
         "known": "Reliable budget dress belts", "pop": "Levi's belts, Gap, Dickies — workwear-adjacent basics",
         "pod": "Strongest budget dress belt presence; available everywhere belts are sold",
         "audience": "30–50 · Men buying a belt at the same time as their pants",
         "star": False, "country": "🇺🇸 USA", "dist": "Amazon · Macy's · Kohl's · Multi-retailer",
         "tags": ["affordable", "dress-belt"], "fame": 1,
         "price_anchor": "Braided belt · $22", "who_wears": "Office workers needing a basic belt", "entry_point": "Braided dress belt"},

        {"name": "Levi's", "tier": 1, "cat": "b", "desc": "Denim brand that also makes solid casual leather belts. Nothing fancy — thick leather, simple buckle, works with jeans. The belt equivalent of a 501: reliable, unpretentious, classic.",
         "known": "Casual belts that match the jeans", "pop": "Dockers, Dickies, Wrangler — workwear basics",
         "pod": "Denim heritage extends naturally to casual leather belts; pairs authentically with Levi's jeans",
         "audience": "25–45 · Levi's jeans wearers who want a matching belt",
         "star": False, "country": "🇺🇸 USA", "dist": "Own stores · Amazon · Macy's · Multi-retailer",
         "tags": ["casual", "heritage"], "fame": 1,
         "price_anchor": "Casual leather belt · $30", "who_wears": "Denim wearers who don't overthink belts", "entry_point": "Casual leather belt"},

        {"name": "GAP", "tier": 1, "cat": "b", "desc": "Basic leather belts from the American casual giant. Clean, no-logo designs that work with chinos and jeans. Quality is fine for the price — genuine leather that won't embarrass you.",
         "known": "Clean basics at mall prices", "pop": "Banana Republic, Old Navy, Dockers — American casual accessories",
         "pod": "Clean no-logo aesthetic in belts; simple designs that blend into any casual outfit",
         "audience": "25–40 · Mall shoppers picking up a belt with their jeans",
         "star": False, "country": "🇺🇸 USA", "dist": "Own stores · Own website",
         "tags": ["casual", "affordable"], "fame": 1,
         "price_anchor": "Leather belt · $30", "who_wears": "Casual American dressers", "entry_point": "Classic leather belt"},

        {"name": "H&M", "tier": 1, "cat": "a", "desc": "Fast-fashion belts and wallets that look fine in photos but deteriorate fast. Synthetic and bonded leather that cracks at the fold points. Good for experimenting with a style you're not sure about.",
         "known": "Fast-fashion accessories that photograph well", "pop": "Zara, ASOS — fast-fashion accessories",
         "pod": "Trend-forward designs at rock-bottom prices; best for trying a style before committing",
         "audience": "18–28 · Budget-conscious trend followers who replace accessories seasonally",
         "star": False, "country": "🇸🇪 Sweden", "dist": "Own stores · Own website",
         "tags": ["fast-fashion", "trend-forward"], "fame": 1,
         "price_anchor": "Faux-leather belt · $15", "who_wears": "Young trend chasers", "entry_point": "Faux-leather belt"},

        {"name": "Timberland", "tier": 1, "cat": "b", "desc": "Rugged leather belts from the boot brand. Thick, durable leather with a workwear sensibility. The belt version of their Yellow Boot — built tough, slightly clunky, undeniably solid.",
         "known": "Boot-brand durability in belt form", "pop": "Dickies, Carhartt, Red Wing — workwear-adjacent leather",
         "pod": "Boot-heritage credibility translates to tough, durable leather belts",
         "audience": "25–40 · Timberland boot wearers who want their belt to match",
         "star": False, "country": "🇺🇸 USA", "dist": "Own stores · Amazon · Macy's · Multi-retailer",
         "tags": ["rugged", "durable"], "fame": 1,
         "price_anchor": "Classic belt · $28", "who_wears": "Rugged-casual dressers", "entry_point": "Classic leather belt"},

        # ── Tier 2: Solid Everyday ──
        {"name": "Tommy Hilfiger", "tier": 2, "cat": "a", "desc": "Preppy American leather goods with clean designs and recognizable branding. Wallets are a consistent best-seller — real leather, decent stitching, and the flag logo adds just enough identity. The belt equivalent of a polo shirt.",
         "known": "Best-selling wallets in the department store", "pop": "Calvin Klein, Fossil, Coach — recognizable brand wallets at mid-range prices",
         "pod": "Preppy American identity in leather; wallets are a perennial gift-giving best-seller",
         "audience": "25–45 · Men who want a recognizable brand wallet without luxury pricing",
         "star": False, "country": "🇺🇸 USA", "dist": "Own stores · Macy's · Nordstrom · Amazon",
         "tags": ["preppy", "classic-American"], "fame": 3,
         "price_anchor": "Leather bifold · $35", "who_wears": "Classic American dressers", "entry_point": "Leather passcase wallet"},

        {"name": "Calvin Klein", "tier": 2, "cat": "a", "desc": "Minimalist leather goods with clean lines and subtle CK branding. Wallets and belts are slim, modern, and understated. Good quality for the price — a step above the mass market without reaching for luxury.",
         "known": "Minimalist leather with subtle CK branding", "pop": "Tommy Hilfiger, Hugo Boss, Coach — branded leather goods",
         "pod": "Strongest minimalist aesthetic at the mid-range price point; slim profiles and clean design",
         "audience": "25–40 · Modern minimalists who want clean leather goods with a recognized name",
         "star": False, "country": "🇺🇸 USA", "dist": "Own stores · Macy's · Nordstrom · Amazon",
         "tags": ["minimalist", "modern"], "fame": 2,
         "price_anchor": "Slim bifold · $40", "who_wears": "Modern minimalists", "entry_point": "Leather slim bifold"},

        {"name": "Fossil", "tier": 2, "cat": "w", "desc": "The watch brand that also makes genuinely good wallets. Soft leather, thoughtful card layouts, and designs that feel more premium than the price suggests. A reliable upgrade from generic wallets.",
         "known": "Surprisingly good wallets from a watch brand", "pop": "Tommy Hilfiger, Herschel, Coach — mid-range leather wallets",
         "pod": "Watch-brand credibility extends to wallets; soft leather and thoughtful layouts overdeliver for the price",
         "audience": "25–40 · Men upgrading from a generic wallet to something with character",
         "star": False, "country": "🇺🇸 USA", "dist": "Own stores · Macy's · Nordstrom · Amazon",
         "tags": ["crafted", "accessible-luxury"], "fame": 2,
         "price_anchor": "Bifold wallet · $48", "who_wears": "Watch enthusiasts and practical upgraders", "entry_point": "Derrick leather bifold"},

        {"name": "Herschel", "tier": 2, "cat": "w", "desc": "The backpack brand that made wallets cool for millennials. Canvas-and-leather combos with signature striped lining. Charlie cardholder is their icon — slim, cheap, and instantly recognizable.",
         "known": "The Charlie cardholder", "pop": "Fossil, Bellroy, Fjällräven — lifestyle brand wallets",
         "pod": "Made wallets a style statement for millennials; signature striped lining is instantly recognizable",
         "audience": "18–30 · Millennials and Gen Z who see wallets as an extension of their personal style",
         "star": False, "country": "🇨🇦 Canada", "dist": "Own stores · Nordstrom · Amazon · Multi-retailer",
         "tags": ["lifestyle", "millennial-icon"], "fame": 2,
         "price_anchor": "Charlie wallet · $35", "who_wears": "Millennial backpack crowd", "entry_point": "Charlie cardholder"},

        {"name": "Coach", "tier": 2, "cat": "a", "desc": "American leather house that sits between accessible and luxury. Outlet strategy diluted the brand, but their mainline wallets and belts use genuinely excellent leather. Best value in the accessible luxury space.",
         "known": "Best leather quality in accessible luxury", "pop": "Kate Spade, Michael Kors, Tory Burch — accessible luxury leather",
         "pod": "Best leather quality at the accessible luxury price point; full-grain leather others use PU for",
         "audience": "25–45 · Men who want luxury leather quality without the luxury house price tag",
         "star": True, "country": "🇺🇸 USA", "dist": "Own stores · Nordstrom · Macy's · Saks",
         "tags": ["accessible-luxury", "heritage"], "fame": 3,
         "price_anchor": "Compact ID wallet · $128", "who_wears": "Value-conscious leather goods buyers", "entry_point": "3-In-1 Wallet"},

        {"name": "Hugo Boss", "tier": 2, "cat": "b", "desc": "German precision in belts. Clean, corporate-ready designs with excellent hardware. Boss belts are a staple of business dress — the kind of belt that disappears into a suit the right way.",
         "known": "Corporate-grade dress belts", "pop": "Ralph Lauren, Calvin Klein, Tommy Hilfiger — business-ready accessories",
         "pod": "German engineering applied to dress belts; corporate standard for business dress",
         "audience": "30–50 · Corporate professionals who need polished accessories for suits",
         "star": False, "country": "🇩🇪 Germany", "dist": "Own stores · Nordstrom · Bloomingdale's · Multi-retailer",
         "tags": ["corporate", "polished"], "fame": 2,
         "price_anchor": "Pin-buckle belt · $98", "who_wears": "Suit wearers and corporate professionals", "entry_point": "Smooth leather pin-buckle belt"},

        {"name": "Ralph Lauren", "tier": 2, "cat": "a", "desc": "Full range of leather goods across the Polo and Lauren lines. Wallets and belts carry the same preppy American identity as the clothing. Quality varies by sub-line — Polo is solid, Purple Label is exceptional.",
         "known": "Preppy leather goods that match the wardrobe", "pop": "Tommy Hilfiger, Brooks Brothers, Calvin Klein — classic American leather",
         "pod": "Full lifestyle brand; leather goods carry the same preppy American identity as the clothing",
         "audience": "30–55 · Ralph Lauren clothing wearers who want their accessories to match",
         "star": False, "country": "🇺🇸 USA", "dist": "Own stores · Nordstrom · Macy's · Bloomingdale's",
         "tags": ["preppy", "classic-American", "lifestyle"], "fame": 3,
         "price_anchor": "Polo bifold wallet · $75", "who_wears": "Polo-wearing American classic dressers", "entry_point": "Polo leather bifold"},

        {"name": "Cole Haan", "tier": 2, "cat": "b", "desc": "Shoe brand with a strong sideline in dress belts. Known for combining traditional leather craft with modern comfort tech. Belts are well-made, slightly dressy, and pair perfectly with their shoes.",
         "known": "Dress belts from the comfort-shoe brand", "pop": "Hugo Boss, Allen Edmonds, Brooks Brothers — business dress accessories",
         "pod": "Shoe-brand credibility extends to dress belts; traditional craft with modern comfort details",
         "audience": "30–50 · Cole Haan shoe wearers who want matching belts",
         "star": False, "country": "🇺🇸 USA", "dist": "Own stores · Nordstrom · Macy's",
         "tags": ["dress-belt", "classic"], "fame": 1,
         "price_anchor": "32mm leather belt · $68", "who_wears": "Business-casual professionals", "entry_point": "32mm smooth leather belt"},

        {"name": "Banana Republic", "tier": 2, "cat": "b", "desc": "Gap's upscale sibling makes clean, elegant belts for business casual. Italian leather, simple buckles, no logos. Excellent value — the belt equivalent of their stretch chinos.",
         "known": "Clean, elegant basics for business casual", "pop": "J.Crew, Gap, Club Monaco — business-casual brands with leather accessories",
         "pod": "Italian leather belts at mid-range prices; zero-logo aesthetic is perfect for business casual",
         "audience": "28–45 · Business-casual professionals who want polished belts without brand logos",
         "star": False, "country": "🇺🇸 USA", "dist": "Own stores · Own website",
         "tags": ["business-casual", "clean"], "fame": 1,
         "price_anchor": "Italian leather belt · $60", "who_wears": "Business-casual office workers", "entry_point": "Italian leather dress belt"},

        {"name": "The Ridge", "tier": 2, "cat": "w", "desc": "The wallet for men who hate wallets. Aluminum and titanium cardholders that reject leather entirely. Slim, RFID-blocking, and built like a tank. The polar opposite of a traditional bifold.",
         "known": "Metal slim wallet for minimalists", "pop": "Ekster, Secrid, Bellroy — slim/minimalist wallets",
         "pod": "Metal construction rejects leather entirely; the most extreme slim wallet with RFID blocking",
         "audience": "25–40 · Tech-forward minimalists who want the slimmest possible carry",
         "star": False, "country": "🇺🇸 USA", "dist": "Own website · Amazon",
         "tags": ["minimalist", "tech-forward", "metal"], "fame": 2,
         "price_anchor": "Aluminum wallet · $95", "who_wears": "Tech-savvy minimalists", "entry_point": "Aluminum wallet"},

        {"name": "Ekster", "tier": 2, "cat": "w", "desc": "Dutch brand that reinvented the wallet with a card-ejection mechanism and solar-powered GPS tracker. Smart features wrapped in genuine leather. The wallet for men who want the latest gadget in their pocket.",
         "known": "Smart wallet with card-ejection and tracking", "pop": "The Ridge, Bellroy, Secrid — tech-forward slim wallets",
         "pod": "Card-ejection mechanism and optional GPS tracker; highest-tech wallet on the market",
         "audience": "25–40 · Gadget lovers who want their wallet to be as smart as their phone",
         "star": False, "country": "🇳🇱 Netherlands", "dist": "Own website · Amazon",
         "tags": ["smart-tech", "innovative"], "fame": 2,
         "price_anchor": "Parliament wallet · $89", "who_wears": "Tech enthusiasts and gadget lovers", "entry_point": "Parliament smart wallet"},

        # ── Tier 3: Contemporary / Elevated ──
        {"name": "Bellroy", "tier": 3, "cat": "w", "desc": "Australian brand that redesigned the wallet from scratch. Slim profiles, clever hidden pockets, premium leather, and sustainability focus. The Note Sleeve is one of the best-designed wallets ever made — holds everything in half the bulk.",
         "known": "Redesigned the wallet category with slim engineering", "pop": "Secrid, The Ridge, Ekster — premium slim wallets",
         "pod": "Industrial design approach to wallets; Note Sleeve holds everything in half the bulk of a traditional bifold",
         "audience": "28–45 · Design-conscious professionals who want a slim, well-engineered wallet",
         "star": True, "country": "🇦🇺 Australia", "dist": "Own website · Nordstrom · Amazon",
         "tags": ["design-led", "slim", "sustainable"], "fame": 3,
         "price_anchor": "Note Sleeve · $89", "who_wears": "Design-conscious minimalists", "entry_point": "Note Sleeve wallet"},

        {"name": "Shinola", "tier": 3, "cat": "a", "desc": "Detroit-made leather goods with an American manufacturing story. Full-grain leather, hand-burnished edges, and the kind of quality you can feel immediately. Wallets and belts develop a beautiful patina over time.",
         "known": "Detroit-made leather with an American story", "pop": "Filson, Tanner Goods, Ghurka — American-made leather goods",
         "pod": "Detroit manufacturing story; full-grain leather with hand-burnished edges develops beautiful patina",
         "audience": "30–50 · Buyers who value American manufacturing and want leather that ages beautifully",
         "star": False, "country": "🇺🇸 USA", "dist": "Own stores · Nordstrom · Bloomingdale's",
         "tags": ["American-made", "heritage", "patina"], "fame": 2,
         "price_anchor": "Bifold wallet · $175", "who_wears": "American-made advocates", "entry_point": "Slim bifold wallet"},

        {"name": "Montblanc", "tier": 3, "cat": "a", "desc": "The pen brand that became a leather goods powerhouse. Meisterstück leather line uses European full-grain leather with impeccable construction. The snowcap logo is subtle corporate luxury at its finest.",
         "known": "Pen-brand prestige in leather goods", "pop": "Dunhill, S.T. Dupont, Smythson — European corporate luxury",
         "pod": "Pen heritage lends intellectual luxury cachet; Meisterstück leather is impeccable corporate accessory",
         "audience": "35–55 · Corporate executives who want quiet luxury in every pocket detail",
         "star": True, "country": "🇩🇪 Germany", "dist": "Own boutiques · Nordstrom · Saks · Neiman Marcus",
         "tags": ["corporate-luxury", "heritage", "refined"], "fame": 3,
         "price_anchor": "Meisterstück wallet · $350", "who_wears": "Executives and business professionals", "entry_point": "Meisterstück 6cc wallet"},

        {"name": "A.P.C.", "tier": 3, "cat": "a", "desc": "French minimalism applied to leather goods. Clean lines, vegetable-tanned leather, zero unnecessary details. The belts develop beautiful patina. The wallet is as understated as the brand — no logo, no fuss, just excellent leather.",
         "known": "French minimalism in leather", "pop": "Acne Studios, Lemaire, AMI — French contemporary leather",
         "pod": "Vegetable-tanned leather with zero unnecessary details; develops the best patina at this price",
         "audience": "25–40 · French-minimalism enthusiasts who want leather goods to match their aesthetic",
         "star": False, "country": "🇫🇷 France", "dist": "Own stores · Nordstrom · Mr Porter · Ssense",
         "tags": ["minimalist", "French", "patina"], "fame": 2,
         "price_anchor": "Paris belt · $195", "who_wears": "French-minimalism devotees", "entry_point": "Paris leather belt"},

        {"name": "Luca Faloni", "tier": 3, "cat": "b", "desc": "Italian brand using leather from artisan tanneries in Bergamo. Each belt is handcrafted with distinctive detail elements. Reversible calf leather belts offer two looks in one — smart business move at this price point.",
         "known": "Best overall men's belt — Italian artisan quality", "pop": "Loro Piana basics, Brunello Cucinelli entry — Italian artisan leather",
         "pod": "Handcrafted in Bergamo from artisan-tannery leather; reversible belts double the wardrobe value",
         "audience": "30–50 · Men who appreciate Italian craftsmanship without luxury house pricing",
         "star": True, "country": "🇮🇹 Italy", "dist": "Own website",
         "tags": ["Italian-artisan", "handcrafted"], "fame": 2,
         "price_anchor": "Reversible belt · $195", "who_wears": "Italian-quality seekers", "entry_point": "Reversible calf leather belt"},

        {"name": "Secrid", "tier": 3, "cat": "c", "desc": "Dutch cardprotector brand with a patented card-slide mechanism in an aluminum core. Leather shell wraps around a metal card case. The card-ejection is satisfying and practical — cards fan out with one lever pull.",
         "known": "Patented card-slide mechanism", "pop": "Bellroy, Ekster, The Ridge — premium card-focused wallets",
         "pod": "Patented aluminum card case with one-lever fan-out; most satisfying card access in any wallet",
         "audience": "28–40 · Card-carry-focused men who want fast, organized card access",
         "star": False, "country": "🇳🇱 Netherlands", "dist": "Own website · Specialty retailers",
         "tags": ["innovative", "card-focused"], "fame": 2,
         "price_anchor": "Miniwallet · $100", "who_wears": "Card-focused minimalists", "entry_point": "Miniwallet"},

        {"name": "Tanner Goods", "tier": 3, "cat": "a", "desc": "Portland-based leather workshop making wallets and belts from vegetable-tanned English bridle leather. Everything develops rich patina over years. The kind of brand where you can visit the workshop and see your belt being made.",
         "known": "Portland leather workshop with bridle leather patina", "pop": "Shinola, Filson, Orion — American-made leather goods",
         "pod": "English bridle leather develops the richest patina; workshop-to-customer transparency",
         "audience": "28–45 · Buy-it-for-life advocates who want to watch leather age beautifully",
         "star": False, "country": "🇺🇸 USA", "dist": "Own store · Own website · Huckberry",
         "tags": ["artisan", "patina", "American-made"], "fame": 1,
         "price_anchor": "Standard belt · $105", "who_wears": "BIFL leather enthusiasts in the PNW", "entry_point": "Standard belt"},

        {"name": "Carl Friedrik", "tier": 3, "cat": "w", "desc": "British brand specializing in Italian vegetable-tanned leather. Wallets are slim, elegant, and designed for the modern professional. The Walden vertical bifold is their standout — a wallet designed to fit front pockets.",
         "known": "Best luxury vertical bifold", "pop": "Bellroy, Montblanc, Smythson — premium professional wallets",
         "pod": "Italian veg-tan leather in British-designed slim profiles; Walden vertical bifold leads the category",
         "audience": "30–45 · Professionals who want Italian leather quality in a modern slim format",
         "star": False, "country": "🇬🇧 UK", "dist": "Own website · Mr Porter",
         "tags": ["British-design", "Italian-leather", "slim"], "fame": 1,
         "price_anchor": "Walden wallet · $165", "who_wears": "Slim-wallet professionals", "entry_point": "Walden vertical bifold"},

        {"name": "Aspinal of London", "tier": 3, "cat": "a", "desc": "British leather house with a focus on travel accessories and wallets. Italian calf leather with signature shield logo. Known especially for passport covers and travel wallets — the brand for men who fly frequently.",
         "known": "Best luxury travel wallet and passport cover", "pop": "Smythson, Ettinger, Carl Friedrik — British luxury leather",
         "pod": "Best-in-class travel wallets and passport covers; Italian calf leather with British design",
         "audience": "30–50 · Frequent travelers who want premium leather travel accessories",
         "star": False, "country": "🇬🇧 UK", "dist": "Own website · Own stores",
         "tags": ["travel-leather", "British-luxury"], "fame": 1,
         "price_anchor": "Zipped travel wallet · $225", "who_wears": "Frequent travelers and globetrotters", "entry_point": "Zipped travel wallet"},

        {"name": "Allen Edmonds", "tier": 3, "cat": "b", "desc": "The American dress shoe icon also makes excellent belts. Full-grain calfskin leather belts designed to match their shoe collection. If you're wearing AE shoes, the matching belt is a no-brainer.",
         "known": "Dress belts that match their iconic shoes", "pop": "Cole Haan, Brooks Brothers, Johnston & Murphy — American dress accessories",
         "pod": "Belt-to-shoe matching system; every shoe style has a matching belt in the same leather and color",
         "audience": "35–55 · Allen Edmonds shoe owners who want their belt to match exactly",
         "star": False, "country": "🇺🇸 USA", "dist": "Own stores · Nordstrom · Amazon",
         "tags": ["dress-belt", "shoe-matching", "heritage"], "fame": 2,
         "price_anchor": "Manistee belt · $125", "who_wears": "Classic American dress-shoe wearers", "entry_point": "Manistee leather belt"},

        {"name": "Anderson's", "tier": 3, "cat": "b", "desc": "Italian belt specialist from Parma, making belts since 1966. Known for braided leather and elastic woven belts that stretch with you. The kind of belt that makes you rethink what a belt can be.",
         "known": "Italian braided and woven belt masters", "pop": "Luca Faloni, Canali, Orciani — Italian artisan belts",
         "pod": "60+ years of belt specialization; braided and elastic woven belts that move with you",
         "audience": "30–50 · Men who want an Italian-made belt with more character than a plain strap",
         "star": False, "country": "🇮🇹 Italy", "dist": "Mr Porter · End Clothing · Specialty retailers",
         "tags": ["Italian-artisan", "braided", "woven"], "fame": 1,
         "price_anchor": "Braided leather belt · $155", "who_wears": "Italian-style enthusiasts", "entry_point": "Braided leather belt"},

        # ── Tier 4: Premium Contemporary ──
        {"name": "Ettinger", "tier": 4, "cat": "w", "desc": "Royal Warrant holder supplying the British Royal Family with leather goods since 1934. Bridle leather exteriors, purple-dyed interiors are their signature. The most understated flex in the wallet world — nobody sees the purple until you open it.",
         "known": "Royal Warrant holder with signature purple interiors", "pop": "Smythson, Aspinal, Dunhill — British luxury leather",
         "pod": "Royal Warrant holder since 1934; signature purple-dyed interior is the most understated flex in wallets",
         "audience": "35–55 · Anglophiles and quiet-luxury buyers who value heritage and subtlety",
         "star": True, "country": "🇬🇧 UK", "dist": "Own website · Own store · Selfridges",
         "tags": ["Royal-Warrant", "bridle-leather", "stealth-luxury"], "fame": 1,
         "price_anchor": "Bridle Hide billfold · $280", "who_wears": "British heritage enthusiasts", "entry_point": "Bridle Hide billfold"},

        {"name": "Il Bisonte", "tier": 4, "cat": "a", "desc": "Florentine leather house hand-dying cowhide since 1970. Their leather is thick, natural, and develops the most dramatic patina of any brand at any price. Wallets arrive stiff and pale, then become buttery and rich with use.",
         "known": "Best patina development in leather goods, bar none", "pop": "Mismo, Filson, Tanner Goods — artisan leather that ages beautifully",
         "pod": "Natural vegetable-tanned leather develops the most dramatic patina in the industry",
         "audience": "30–50 · Leather patina obsessives who want to watch their wallet transform over years",
         "star": True, "country": "🇮🇹 Italy", "dist": "Own stores · Nordstrom · Ssense · Mr Porter",
         "tags": ["Florentine", "patina", "artisan"], "fame": 2,
         "price_anchor": "Bifold wallet · $240", "who_wears": "Patina enthusiasts and leather lovers", "entry_point": "Cowhide bifold wallet"},

        {"name": "Smythson", "tier": 4, "cat": "w", "desc": "Bond Street leather house since 1887. Known for featherweight calf leather and crossgrain textures. Their wallets are thinner than any competitor — the Panama wallet holds everything but feels like nothing.",
         "known": "Featherweight luxury wallets from Bond Street", "pop": "Ettinger, Dunhill, Aspinal — British luxury leather",
         "pod": "Lightest luxury wallets in the market; crossgrain calf leather achieves impossible thinness",
         "audience": "35–55 · Suit wearers who need a wallet that disappears into a jacket pocket",
         "star": False, "country": "🇬🇧 UK", "dist": "Own stores · Own website · Selfridges · Net-a-Porter",
         "tags": ["featherweight", "British-luxury", "refined"], "fame": 1,
         "price_anchor": "Panama slim wallet · $295", "who_wears": "Suit pocket connoisseurs", "entry_point": "Panama 6-card wallet"},

        {"name": "Dunhill", "tier": 4, "cat": "a", "desc": "British luxury house with roots in automotive accessories for gentlemen drivers. Cadogan and Duke lines use exceptional leather with art-deco-inspired hardware. Belts are engineered with a precision other luxury houses lack.",
         "known": "British gentleman's luxury with automotive heritage", "pop": "Montblanc, Ettinger, Smythson — British/European corporate luxury",
         "pod": "Automotive-heritage luxury; belts and wallets engineered with precision other houses lack",
         "audience": "40–60 · Corporate executives who want luxury leather with gentleman's-club heritage",
         "star": False, "country": "🇬🇧 UK", "dist": "Own boutiques · Selfridges · Saks · Neiman Marcus",
         "tags": ["British-luxury", "heritage", "engineered"], "fame": 1,
         "price_anchor": "Cadogan wallet · $350", "who_wears": "Gentleman-aesthetic professionals", "entry_point": "Cadogan 8-card billfold"},

        {"name": "Salvatore Ferragamo", "tier": 4, "cat": "b", "desc": "The Gancini buckle belt is one of the most recognized accessories in menswear. Italian craftsmanship, reversible designs, and hardware that doubles as a subtle status symbol. The belt that says you've arrived without shouting.",
         "known": "The Gancini buckle — a subtle status symbol", "pop": "Gucci belt, Hermès H, Bottega Veneta — recognizable luxury belts",
         "pod": "Gancini buckle is iconic but tasteful; reversible designs double the value proposition",
         "audience": "30–50 · Professionals who want a recognizable luxury belt that's more subtle than Gucci",
         "star": True, "country": "🇮🇹 Italy", "dist": "Own boutiques · Nordstrom · Saks · Neiman Marcus · Bloomingdale's",
         "tags": ["iconic-buckle", "Italian-luxury", "reversible"], "fame": 3,
         "price_anchor": "Gancini belt · $450", "who_wears": "Polished professionals who want quiet status", "entry_point": "Reversible Gancini buckle belt"},

        # ── Tier 5: Designer / Luxury ──
        {"name": "Louis Vuitton", "tier": 5, "cat": "a", "desc": "The LV monogram on a belt or wallet is pure status signaling. Quality is excellent, but you're paying primarily for the logo. The Damier pattern is the grown-up's choice — same quality, less obvious flex.",
         "known": "The monogram IS the product", "pop": "Gucci, Hermès, Dior — logo-driven luxury leather",
         "pod": "Most recognized luxury monogram in the world; Damier offers the same quality with less obvious signaling",
         "audience": "25–50 · Status-conscious buyers who want the world's most recognizable luxury brand",
         "star": False, "country": "🇫🇷 France", "dist": "Own boutiques only",
         "tags": ["logo-luxury", "status-symbol", "monogram"], "fame": 3,
         "price_anchor": "Multiple wallet · $650", "who_wears": "Luxury logo enthusiasts", "entry_point": "Multiple wallet in Damier"},

        {"name": "Gucci", "tier": 5, "cat": "a", "desc": "The GG Marmont belt is probably the single most searched-for luxury accessory in menswear. Status signaling at its most unapologetic. Quality is genuine, but you're buying the double G. The wallet market is similarly logo-forward.",
         "known": "GG belt — most searched luxury accessory in menswear", "pop": "Louis Vuitton, Versace, Fendi — logo-luxury accessories",
         "pod": "GG Marmont belt is the single most searched luxury accessory; maximum status signaling per dollar",
         "audience": "22–40 · Status-driven buyers who want the most recognizable luxury belt on the market",
         "star": False, "country": "🇮🇹 Italy", "dist": "Own boutiques · Nordstrom · Saks · Neiman Marcus",
         "tags": ["logo-luxury", "status-symbol", "maximalist"], "fame": 3,
         "price_anchor": "GG Marmont belt · $490", "who_wears": "Maximalist luxury enthusiasts", "entry_point": "GG Marmont leather belt"},

        {"name": "Hermès", "tier": 5, "cat": "b", "desc": "The H buckle belt is one of fashion's most coveted accessories. Made from the same leather as their legendary bags. Reversible, with interchangeable buckles, so one belt becomes many. The ultimate quiet-meets-recognizable luxury.",
         "known": "The H buckle — one of fashion's most coveted pieces", "pop": "Gucci belt, Louis Vuitton belt, Bottega Veneta — pinnacle luxury belts",
         "pod": "Same leather as Birkin bags; interchangeable buckles make one belt system last a lifetime",
         "audience": "35–60 · Ultra-luxury buyers who collect Hermès across categories",
         "star": True, "country": "🇫🇷 France", "dist": "Own boutiques only",
         "tags": ["ultra-luxury", "iconic-buckle", "heritage"], "fame": 3,
         "price_anchor": "H buckle belt · $950", "who_wears": "Hermès collectors and ultra-luxury connoisseurs", "entry_point": "H buckle reversible belt"},

        {"name": "Bottega Veneta", "tier": 5, "cat": "a", "desc": "The intrecciato weave is Bottega's logo — no actual logo needed. Hand-woven leather that's instantly recognizable to those who know, invisible to those who don't. The ultimate stealth-wealth leather good.",
         "known": "Intrecciato weave — a logo without a logo", "pop": "Hermès, Berluti, Loro Piana — stealth-wealth luxury leather",
         "pod": "Intrecciato weave is the ultimate stealth-wealth signifier; recognizable without any logo",
         "audience": "30–55 · Stealth-wealth buyers who want the most recognizable no-logo luxury in the world",
         "star": True, "country": "🇮🇹 Italy", "dist": "Own boutiques · Nordstrom · Saks · Neiman Marcus",
         "tags": ["stealth-wealth", "intrecciato", "artisan"], "fame": 3,
         "price_anchor": "Intrecciato bifold · $580", "who_wears": "Stealth-wealth connoisseurs", "entry_point": "Intrecciato bifold wallet"},

        {"name": "Berluti", "tier": 5, "cat": "a", "desc": "LVMH's leather artisan house, legendary for Venezia leather with hand-patinated color. Each piece is dyed by hand, meaning no two are exactly alike. The most artistic leather goods in existence — wearable fine art.",
         "known": "Hand-patinated Venezia leather — wearable art", "pop": "Bottega Veneta, John Lobb, Hermès — pinnacle leather craft",
         "pod": "Hand-patinated Venezia leather creates unique color on every piece; the most artistic leather goods made",
         "audience": "40–60 · Art-minded luxury collectors who want completely unique, hand-finished leather",
         "star": False, "country": "🇫🇷 France", "dist": "Own boutiques · Selfridges · Select department stores",
         "tags": ["patina-art", "bespoke-feel", "ultra-luxury"], "fame": 1,
         "price_anchor": "Venezia wallet · $780", "who_wears": "Artistic luxury collectors", "entry_point": "Itauba Venezia leather wallet"},

        {"name": "Goyard", "tier": 5, "cat": "w", "desc": "Older than Louis Vuitton and far more exclusive. No online store, no advertising, just hand-painted canvas and leather in a handful of boutiques worldwide. The wallet for people who think LV is too mainstream.",
         "known": "More exclusive than LV — no ads, no e-commerce", "pop": "Louis Vuitton, Moynat, Delvaux — heritage French luxury",
         "pod": "Older and more exclusive than Louis Vuitton; hand-painted Goyardine canvas; zero advertising",
         "audience": "35–55 · Ultra-luxury buyers who value exclusivity over recognition",
         "star": False, "country": "🇫🇷 France", "dist": "Own boutiques only (no e-commerce)",
         "tags": ["ultra-exclusive", "heritage", "hand-painted"], "fame": 2,
         "price_anchor": "Saint Sulpice wallet · $900", "who_wears": "IYKYK luxury insiders", "entry_point": "Saint Sulpice card wallet"},

        {"name": "Prada", "tier": 5, "cat": "a", "desc": "Saffiano leather is Prada's signature — heat-stamped crosshatch texture that resists scratches and water. Practical luxury. Wallets and card holders are some of their best-selling men's accessories.",
         "known": "Saffiano leather — practical luxury texture", "pop": "Gucci, Louis Vuitton, Fendi — Italian luxury accessories",
         "pod": "Saffiano crosshatch is the most durable luxury leather texture; resists scratches and water",
         "audience": "28–45 · Luxury buyers who want durability with their status",
         "star": False, "country": "🇮🇹 Italy", "dist": "Own boutiques · Nordstrom · Saks · Neiman Marcus",
         "tags": ["Saffiano", "practical-luxury"], "fame": 2,
         "price_anchor": "Saffiano card holder · $395", "who_wears": "Practical luxury buyers", "entry_point": "Saffiano leather card holder"},

        {"name": "Saint Laurent", "tier": 5, "cat": "a", "desc": "Slim, rock-and-roll-inflected leather goods. YSL cassandre logo on wallets and belts is instantly recognizable. The brand for men who want luxury that feels edgy rather than corporate.",
         "known": "Rock-and-roll luxury leather", "pop": "Gucci, Celine, Prada — fashion-house luxury accessories",
         "pod": "Rock-and-roll attitude in luxury leather; YSL cassandre logo feels edgy rather than corporate",
         "audience": "25–40 · Fashion-forward men who want luxury leather with an edge",
         "star": False, "country": "🇫🇷 France", "dist": "Own boutiques · Nordstrom · Saks · Mr Porter",
         "tags": ["rock-luxury", "fashion-forward"], "fame": 2,
         "price_anchor": "YSL card case · $295", "who_wears": "Fashion-forward luxury buyers", "entry_point": "YSL Cassandre card case"},

        {"name": "Dior", "tier": 5, "cat": "a", "desc": "Dior men's leather goods hit their stride under Kim Jones. The Saddle bag influence flows into wallets and card holders with Oblique canvas and calfskin. Refined, slightly artistic, never loud.",
         "known": "Oblique canvas meets refined leather", "pop": "Louis Vuitton, Gucci, Fendi — luxury house leather",
         "pod": "Kim Jones era brought artistic refinement to men's leather; Oblique canvas is signature without shouting",
         "audience": "28–45 · Art-aware luxury buyers who want something more refined than logo-heavy competitors",
         "star": False, "country": "🇫🇷 France", "dist": "Own boutiques · Selfridges · Harrods · Saks",
         "tags": ["artistic-luxury", "Oblique-canvas"], "fame": 2,
         "price_anchor": "Oblique card holder · $450", "who_wears": "Art-aware luxury enthusiasts", "entry_point": "Dior Oblique card holder"},

        {"name": "Fendi", "tier": 5, "cat": "a", "desc": "Italian luxury with a playful edge. The FF logo and Bag Bugs monster eyes bring humor to luxury leather goods. Wallets and card holders are well-made with a personality other luxury houses lack.",
         "known": "Playful luxury — Bag Bugs and FF logo", "pop": "Gucci, Prada, Louis Vuitton — Italian luxury accessories",
         "pod": "Only luxury house that brings genuine humor and playfulness to leather goods design",
         "audience": "25–40 · Luxury buyers who want personality and fun in their accessories",
         "star": False, "country": "🇮🇹 Italy", "dist": "Own boutiques · Nordstrom · Saks · Neiman Marcus",
         "tags": ["playful-luxury", "Italian"], "fame": 2,
         "price_anchor": "FF bifold · $520", "who_wears": "Personality-driven luxury buyers", "entry_point": "FF logo bifold wallet"},
    ]
}

# Read prism.html
with open('src/prism.html', 'r') as f:
    html = f.read()

# Parse JSON
start_marker = '<script id="guides" type="application/json">'
start = html.index(start_marker) + len(start_marker)
end = html.index('</script>', start)
guides = json.loads(html[start:end])

# Add leather guide
guides.append(LEATHER_GUIDE)

# Replace JSON in HTML
new_json = json.dumps(guides, ensure_ascii=False)
html = html[:start] + new_json + html[end:]

# Update category group: add "leather" to accessories
html = html.replace(
    'var accessories = ["watches","shoes","eyewear","bags"]',
    'var accessories = ["watches","shoes","eyewear","bags","leather"]'
)

# Write back
with open('src/prism.html', 'w') as f:
    f.write(html)

# Count
total = sum(len(g['brands']) for g in guides)
leather_count = len(LEATHER_GUIDE['brands'])
print(f"Added Leather Goods: {leather_count} brands")
print(f"Total brands now: {total}")
print(f"Total guides: {len(guides)}")
