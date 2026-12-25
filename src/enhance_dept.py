#!/usr/bin/env python3
"""Enhance dept store section: rich store data, click-to-detail panel, fix flags, responsive CSS."""
import re

with open("prism.html") as f:
    html = f.read()

# ============================================================
# 1. Replace DEPT_DATA with enriched version
# ============================================================
OLD_DEPT_START = "var DEPT_DATA = {"
OLD_DEPT_END = "};\n\nvar deptView"

dept_start = html.index(OLD_DEPT_START)
dept_end = html.index(OLD_DEPT_END) + 2  # include the };

NEW_DEPT_DATA = r'''var DEPT_DATA = {
  tiers: [
    {
      tier: 5, name: "Ultra-Luxury",
      note: "The pinnacle of retail. Invitation-level curation, personal shopping, and brands you won\u2019t find elsewhere.",
      stores: [
        {name:"Bergdorf Goodman", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Most exclusive department store in the US",
         desc:"Curated ultra-luxury with the most selective brand roster in American retail. Personal shopping is the norm, not the exception. The men\u2019s store across Fifth Avenue is a destination unto itself.",
         city:"New York", founded:"1899", parent:"Neiman Marcus Group",
         positioning:"The pinnacle of American luxury retail. Bergdorf\u2019s doesn\u2019t chase trends \u2014 it sets them. The buying team is the most selective in the country, and getting shelf space here is a badge of honor for any designer.",
         target:"Ultra-high-net-worth individuals, fashion insiders, and collectors who value curation over convenience",
         locations:"Single flagship at 754 Fifth Avenue, NYC (men\u2019s store at 745 Fifth Avenue across the street)",
         menswear:"Brunello Cucinelli, Kiton, Loro Piana, Tom Ford, Zegna, Brioni, Thom Browne",
         watches:"Rolex (historically), Patek Philippe (via adjacent dealers), luxury Swiss brands",
         fragrances:"Cr\u00e8de, Le Labo, Byredo, Maison Francis Kurkdjian, Tom Ford Private Blend",
         shoes:"John Lobb, Edward Green, Santoni, Berluti, Christian Louboutin",
         story:"Founded as a small tailoring shop by Herman Bergdorf in 1899, later acquired by Edwin Goodman. The Fifth Avenue flagship opened in 1928 and has been the gold standard of American luxury retail ever since. The separate men\u2019s store opened in 1990 and remains the only standalone luxury men\u2019s department store in the US."}
      ]
    },
    {
      tier: 4, name: "Premium Luxury",
      note: "Flagship luxury shopping with broad designer selection, premium service, and aspirational brand mix.",
      stores: [
        {name:"Saks Fifth Avenue", flag:"\ud83c\uddfa\ud83c\uddf8", known:"The classic American luxury department store",
         desc:"The iconic Fifth Avenue flagship spans 10 floors of luxury. Strong in designer fashion with personal shopping services. Recently renovated men\u2019s floors.",
         city:"New York", founded:"1924", parent:"HBC (Hudson\u2019s Bay Company)",
         positioning:"The most recognizable name in American luxury retail. Saks balances aspiration with accessibility \u2014 it\u2019s where most people have their first luxury shopping experience. The flagship is a destination; the branches bring luxury to cities that don\u2019t have Bergdorf\u2019s.",
         target:"Affluent professionals 30\u201360, fashion-forward shoppers who want designer brands with personal service",
         locations:"~40 stores across the US and Canada; flagship at 611 Fifth Avenue, NYC",
         menswear:"Gucci, Prada, Saint Laurent, Burberry, Valentino, Hugo Boss, Canali, Theory",
         watches:"TAG Heuer, Omega, Longines, Tissot (varies by location)",
         fragrances:"Tom Ford, Cr\u00e8de, Chanel, Dior, Jo Malone, Maison Margiela REPLICA",
         shoes:"Salvatore Ferragamo, To Boot New York, Allen Edmonds, Cole Haan, Golden Goose",
         story:"Founded by Horace Saks and Bernard Gimbel in 1924, Saks Fifth Avenue was designed from the start to be a luxury destination. The flagship\u2019s Art Deco facade is a NYC landmark. Through multiple ownership changes (most recently HBC), Saks has maintained its luxury positioning while expanding nationally. The holiday window displays are a cultural institution."},
        {name:"Neiman Marcus", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Exceptional service and exclusive collaborations",
         desc:"Texas-born luxury retailer known for the best customer service in the business and exclusive designer collaborations.",
         city:"Dallas", founded:"1907", parent:"Neiman Marcus Group",
         positioning:"The Southern answer to Saks, but with arguably better customer service. Neiman\u2019s InCircle loyalty program was revolutionary, and their personal shoppers are legendary. The Christmas catalog\u2019s fantasy gifts (\u201cHis and Hers\u201d jets, submarines) are brilliant marketing.",
         target:"Wealthy Texans and Sun Belt shoppers, loyal InCircle members, customers who value personal relationships with their sales associates",
         locations:"~36 stores, primarily in Sun Belt and major metro areas; flagship at NorthPark Center, Dallas",
         menswear:"Brioni, Zegna, Canali, Isaia, Brunello Cucinelli, Kiton, Tom Ford",
         watches:"Rolex, Cartier, IWC, Panerai (varies by location)",
         fragrances:"Cr\u00e8de, Bond No. 9, Cl\u00e9 de Peau, Tom Ford, exclusive house fragrances",
         shoes:"Berluti, Santoni, Magnanni, To Boot New York, Christian Louboutin",
         story:"Founded by Herbert Marcus, Carrie Marcus Neiman, and A.L. Neiman in Dallas in 1907 with $25,000 in startup capital. They chose retail over a Coca-Cola franchise \u2014 the most consequential business decision in Texas fashion history. The brand built its reputation on exceptional service and has maintained its luxury positioning through multiple ownership changes and a 2020 bankruptcy restructuring."}
      ]
    },
    {
      tier: 3, name: "Upper-Premium",
      note: "The sweet spot \u2014 accessible luxury with strong curation. Best place to discover quality brands across price points.",
      stores: [
        {name:"Bloomingdale\u2019s", flag:"\ud83c\uddfa\ud83c\uddf8", known:"NYC icon balancing designer and contemporary",
         desc:"The 59th Street flagship is a destination \u2014 10 floors spanning every price point. The men\u2019s floor has strong contemporary selection alongside designer names.",
         city:"New York", founded:"1861", parent:"Macy\u2019s, Inc.",
         positioning:"The aspirational middle ground \u2014 more accessible than Saks but more curated than Macy\u2019s. Bloomingdale\u2019s excels at contemporary brands and bridge designers. The 59th Street flagship is a NYC institution, and the \u201clike no other store in the world\u201d tagline rings true for the discovery factor.",
         target:"Style-conscious professionals 25\u201350 who want quality and trend without full luxury prices",
         locations:"~30 full-line stores plus outlets; flagship at 1000 Third Avenue (59th & Lex), NYC",
         menswear:"Theory, Vince, AllSaints, Ted Baker, Hugo Boss, Polo Ralph Lauren, Barbour",
         watches:"TAG Heuer, Tissot, Movado, Citizen, Bulova",
         fragrances:"Chanel, Dior, Tom Ford, Acqua di Parma, YSL, Viktor&Rolf",
         shoes:"Cole Haan, Allen Edmonds, Dr. Martens, Vince, Golden Goose",
         story:"Founded by brothers Joseph and Lyman Bloomingdale in 1861 as a small East Side shop. The 59th Street flagship opened in 1886 and became a NYC institution. Bloomingdale\u2019s was a pioneer in importing European fashion to America and was one of the first stores to introduce designer boutiques within the department store. Acquired by Federated (now Macy\u2019s, Inc.) but maintained its distinct identity."},
        {name:"Nordstrom", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Best-in-class customer service",
         desc:"Best-in-class customer service with strong men\u2019s departments. Great alterations and an unmatched return policy. The NYC flagship at 57th Street is a 7-floor showcase.",
         city:"Seattle", founded:"1901", parent:"Nordstrom, Inc. (family-controlled, taken private 2024)",
         positioning:"The service king. Nordstrom\u2019s legendary return policy and genuinely helpful staff set the industry standard. The buying leans slightly more West Coast casual than East Coast luxury, with strong contemporary and emerging designer selection. The personal styling service is excellent and free.",
         target:"Upper-middle-class professionals who value service and convenience; strong with women but increasingly competitive in menswear",
         locations:"~90 full-line stores across the US and Canada; NYC flagship at 225 W 57th Street",
         menswear:"Canali, Billy Reid, Barbour, Reigning Champ, Good Man Brand, Bonobos, Nordstrom Made",
         watches:"Tissot, Hamilton, Movado, Shinola, Garmin",
         fragrances:"Le Labo, Byredo, Tom Ford, Chanel, Dior, Jo Malone",
         shoes:"Allen Edmonds, Cole Haan, Dr. Martens, Blundstone, Thursday Boot Co.",
         story:"Founded in 1901 as a shoe store in Seattle by John W. Nordstrom, a Swedish immigrant who struck gold in the Klondike Gold Rush. The company expanded into clothing in the 1960s and built its reputation on an almost mythical commitment to customer service. Stories of Nordstrom accepting returns of tires (which they never sold) are apocryphal but speak to the culture. Taken private by the Nordstrom family in 2024."}
      ]
    },
    {
      tier: 2, name: "Mainstream",
      note: "Mass-market department stores \u2014 wide selection, frequent sales, solid basics and affordable brands.",
      stores: [
        {name:"Macy\u2019s", flag:"\ud83c\uddfa\ud83c\uddf8", known:"America\u2019s department store",
         desc:"Huge selection from basics to bridge brands, especially during sales events. The Herald Square flagship is the world\u2019s largest department store.",
         city:"New York", founded:"1858", parent:"Macy\u2019s, Inc.",
         positioning:"The definitive mainstream American department store. Macy\u2019s is where most of America actually shops \u2014 not for luxury, but for brand-name basics at sale prices. The house brands (Alfani, INC, Bar III, Club Room) fill specific niches. The real strategy is sales events: nobody pays full price at Macy\u2019s.",
         target:"Middle-income Americans 30\u201360 who shop sales events for brand-name basics and workwear",
         locations:"~500 stores nationwide; flagship at Herald Square, 151 W 34th Street, NYC (world\u2019s largest department store at 2.5M sq ft)",
         menswear:"Calvin Klein, Tommy Hilfiger, Ralph Lauren, Levi\u2019s, Nike, Alfani, Bar III, INC, Club Room",
         watches:"Citizen, Bulova, Movado, Fossil, Casio, Michael Kors",
         fragrances:"Calvin Klein, Ralph Lauren, Versace, Hugo Boss, Dolce & Gabbana",
         shoes:"Cole Haan, Kenneth Cole, Steve Madden, Clarks, Nike, Adidas",
         story:"Founded by Rowland Hussey Macy in 1858, originally on 14th Street. The Herald Square flagship opened in 1902 and remains the world\u2019s largest department store. Macy\u2019s practically invented the modern department store experience: fixed prices (revolutionary at the time), the Thanksgiving Day Parade (since 1924), and the Christmas windows. Through Federated\u2019s acquisition, it absorbed Filene\u2019s, Marshall Field\u2019s, and other regional names."},
        {name:"Dillard\u2019s", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Strong in the South and Midwest",
         desc:"Regional department store with a loyal following. Good selection of classic American brands and solid suiting departments.",
         city:"Little Rock, AR", founded:"1938", parent:"Dillard\u2019s, Inc. (family-controlled)",
         positioning:"The quiet, well-run alternative to Macy\u2019s in the South and Midwest. Dillard\u2019s doesn\u2019t get national headlines, but it\u2019s consistently profitable and serves its core customer well. Stronger in classic American style than trend-chasing. The Cremieux private label is surprisingly good.",
         target:"Southern and Midwestern families who want brand-name clothing in a comfortable shopping environment",
         locations:"~250 stores across 29 states, concentrated in the South, Southwest, and Midwest",
         menswear:"Polo Ralph Lauren, Cremieux, Hart Schaffner Marx, Johnston & Murphy, Roundtree & Yorke",
         watches:"Citizen, Bulova, Fossil, Seiko",
         fragrances:"Ralph Lauren, Calvin Klein, Hugo Boss, Versace",
         shoes:"Johnston & Murphy, Cole Haan, Ecco, Rockport",
         story:"Founded by William T. Dillard in Nashville, Arkansas in 1938 with a single store. Grew through strategic acquisitions across the South and Midwest. Still family-controlled by the Dillard family. Known for conservative management, low debt, and consistent profitability. Not flashy, but dependable \u2014 like the brands it carries."},
        {name:"Belk", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Southern regional chain",
         desc:"Southern chain with deep roots and a loyal following. Solid selection of mainstream and bridge brands.",
         city:"Charlotte, NC", founded:"1888", parent:"Sycamore Partners (private equity)",
         positioning:"The department store of the South. Belk has deep cultural roots in the Southeastern US \u2014 it\u2019s where many Southern families have shopped for generations. More community-oriented than national chains, with regional brand selection.",
         target:"Southern families who value tradition, community, and familiar brands",
         locations:"~280 stores across 16 Southeastern states",
         menswear:"Polo Ralph Lauren, Nautica, Columbia, Southern Tide, Saddlebred (private label)",
         watches:"Citizen, Fossil, Seiko",
         fragrances:"Ralph Lauren, Calvin Klein, Tommy Hilfiger",
         shoes:"Sperry, Cole Haan, Columbia, New Balance",
         story:"Founded by William Henry Belk in Monroe, North Carolina in 1888. Grew into the largest privately owned department store chain in the US before being acquired by Sycamore Partners in 2015. The Belk name is deeply embedded in Southern culture \u2014 many Southeastern malls were anchored by a Belk store."}
      ]
    },
    {
      tier: 1, name: "Value",
      note: "Budget-friendly department stores \u2014 basics, entry-level brands, and everyday essentials at accessible prices.",
      stores: [
        {name:"JCPenney", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Affordable basics and private labels",
         desc:"Good for everyday essentials and workwear staples. Private labels like Stafford offer decent suiting for the price.",
         city:"Plano, TX", founded:"1902", parent:"Simon Property Group / Brookfield Asset Management",
         positioning:"The working-class department store. JCPenney serves a customer who needs presentable workwear and family basics without paying brand premiums. The Stafford suiting line is legitimately good for the price. After Ron Johnson\u2019s disastrous CEO stint (2011\u20132013) trying to make it Apple-like, JCPenney returned to its core: sales, coupons, and value.",
         target:"Working and middle-class families who need functional basics at the lowest department store prices",
         locations:"~650 stores, primarily in suburban malls",
         menswear:"Stafford, St. John\u2019s Bay, J.Ferrar, Haggar, Van Heusen, Levi\u2019s",
         watches:"Casio, Timex, Citizen (select)",
         fragrances:"Stetson, Nautica, Guess, celebrity fragrances",
         shoes:"Stafford, Levi\u2019s, Dockers, Stacy Adams",
         story:"Founded by James Cash Penney in Kemmerer, Wyoming in 1902 as the \u201cGolden Rule Store.\u201d Built into one of America\u2019s largest retailers through the 20th century. Filed for bankruptcy in 2020 during COVID and emerged under new ownership. The brand carries nostalgia for many Americans who grew up shopping there."},
        {name:"Kohl\u2019s", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Value-oriented with Kohl\u2019s Cash rewards",
         desc:"Strong private labels and licensed brands. The Kohl\u2019s Cash rewards system makes already-affordable prices even lower.",
         city:"Menomonee Falls, WI", founded:"1962", parent:"Kohl\u2019s Corporation",
         positioning:"The suburban value department store. Kohl\u2019s entire strategy revolves around Kohl\u2019s Cash and coupon stacking \u2014 nobody pays sticker price. The Amazon returns partnership drives foot traffic. Licensed brands (Lauren Conrad, Marc Anthony) add name recognition at accessible prices.",
         target:"Suburban families who clip coupons and stack Kohl\u2019s Cash for maximum value",
         locations:"~1,100 stores, mostly in suburban strip malls and standalone locations",
         menswear:"Apt. 9, Marc Anthony, Simply Vera, Sonoma Goods for Life, Levi\u2019s, Nike, Under Armour",
         watches:"Citizen, Fossil, Timex, Armitron",
         fragrances:"Nautica, Kenneth Cole, celebrity fragrances",
         shoes:"Nike, Adidas, Skechers, Sonoma, Apt. 9",
         story:"Founded by Maxwell Kohl in Brookfield, Wisconsin in 1962 as a grocery store chain. Transitioned to department stores in the 1970s and 1980s. The Kohl\u2019s Cash loyalty mechanic became its defining feature \u2014 giving customers store credit that creates repeat visits. Weathered the Amazon partnership controversy by embracing it."},
        {name:"Boscov\u2019s", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Family-owned Northeast chain",
         desc:"Deep discounts and old-school department store charm. Family-owned since 1914.",
         city:"Reading, PA", founded:"1914", parent:"Boscov\u2019s (family-owned)",
         positioning:"The last of the family-owned department stores. Boscov\u2019s is an anachronism in the best way \u2014 old-school service, genuine community ties, and a business model that hasn\u2019t chased every trend. The stores feel like time capsules, and that\u2019s part of the charm.",
         target:"Northeast families who value tradition and community in their shopping",
         locations:"~50 stores across the Northeastern US (PA, NY, NJ, MD, DE, CT, OH, RI)",
         menswear:"Haggar, Van Heusen, Izod, Dockers, Arrow",
         watches:"Timex, Casio, Armitron",
         fragrances:"Stetson, English Leather, budget fragrances",
         shoes:"Dockers, Nunn Bush, Rockport, Skechers",
         story:"Founded by Solomon Boscov, a Russian immigrant, in Reading, Pennsylvania in 1914. Still family-owned and operated by the Boscov and Lakin families. Albert Boscov (Solomon\u2019s son) ran the company until his death in 2017 and was beloved for his community involvement. The company emerged from a brief 2008 bankruptcy stronger than ever."}
      ]
    }
  ],
  sections: [
    {
      id: "offprice", label: "Off-Price", tagClass: "dtg-off",
      note: "Past-season and overstock goods from higher-tier stores at 40\u201370% off. Great for discovering brands above your usual price point.",
      stores: [
        {name:"Saks OFF 5TH", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Designer goods at 40\u201370% off retail",
         desc:"Outlet arm of Saks Fifth Avenue \u2014 past-season designer goods at significant discounts. Quality varies but gems are findable.",
         parent:"HBC (Saks Fifth Avenue)", founded:"1990",
         positioning:"The treasure hunt version of Saks. Genuine past-season designer goods mixed with made-for-outlet product. The key is knowing the difference \u2014 check labels for \u201cexclusively for OFF 5TH\u201d which signals made-for-outlet.",
         target:"Aspirational shoppers who want designer labels at off-price discounts",
         locations:"~100 stores across the US, plus online at saksoff5th.com",
         menswear:"Past-season Saks brands: Hugo Boss, Theory, Vince, Ted Baker, plus exclusive lines",
         story:"Launched in 1990 as Saks\u2019 answer to the growing off-price market. Walk in knowing that roughly 60% is genuine Saks overstock and 40% is made-for-outlet. The genuine finds make it worth the visit."},
        {name:"Nordstrom Rack", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Current and past-season Nordstrom finds",
         desc:"Nordstrom\u2019s off-price channel with a mix of current-season overstock and past-season finds from brands Nordstrom carries.",
         parent:"Nordstrom, Inc.", founded:"1973",
         positioning:"The best-organized off-price experience. Nordstrom Rack benefits from Nordstrom\u2019s strong buying relationships and tends to have higher-quality made-for-outlet product than competitors. The Clear the Rack events are worth following.",
         target:"Nordstrom customers who want the same brands at 30\u201370% off, plus deal hunters",
         locations:"~240 stores across the US and Canada, plus online at nordstromrack.com",
         menswear:"Bonobos, Ted Baker, Nike, Cole Haan, Nordstrom Made, Theory, Good Man Brand",
         story:"Started in 1973 in a Seattle basement as a clearance center for Nordstrom\u2019s full-line stores. Now Nordstrom\u2019s fastest-growing division. The Rack-to-Full-Line pipeline \u2014 discovering brands at Rack and then shopping them at Nordstrom \u2014 is intentional strategy."},
        {name:"Bloomingdale\u2019s The Outlet", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Overstock and made-for-outlet mix",
         desc:"Outlet version of Bloomingdale\u2019s \u2014 a mix of genuine overstock and made-for-outlet product. Check labels carefully.",
         parent:"Macy\u2019s, Inc.", founded:"1996",
         positioning:"Smaller footprint than competitors but stronger curation. The genuine Bloomingdale\u2019s overstock is worth the hunt.",
         target:"Bloomingdale\u2019s customers on a budget",
         locations:"~20 outlet stores, mostly in premium outlet malls",
         menswear:"Theory, Calvin Klein, Hugo Boss, Polo Ralph Lauren (overstock mix)",
         story:"Launched in 1996 to capture the outlet market. Smaller and more curated than Saks OFF 5TH or Nordstrom Rack."},
        {name:"TJ Maxx", flag:"\ud83c\uddfa\ud83c\uddf8", known:"The treasure hunt store",
         desc:"Unpredictable but occasionally great designer finds at deep discounts. Requires patience and frequent visits.",
         parent:"TJX Companies", founded:"1977",
         positioning:"The original off-price treasure hunt. TJ Maxx\u2019s entire model is opportunistic buying \u2014 they buy overstock, cancellations, and closeouts from thousands of vendors. The experience is chaotic, but the finds can be extraordinary. The menswear section is worth checking every 2\u20133 weeks.",
         target:"Patient shoppers who enjoy the hunt and don\u2019t need specific items",
         locations:"~1,300 stores across the US, plus tjmaxx.com (limited selection online)",
         menswear:"Unpredictable: could find anything from Calvin Klein to Canali on a given day",
         story:"Founded in Framingham, Massachusetts in 1977. Parent company TJX is now the world\u2019s largest off-price retailer. The \u201cno two stores are alike\u201d reality is both the charm and the frustration."},
        {name:"Marshalls", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Sister store to TJ Maxx",
         desc:"Similar treasure hunt model with a slightly different brand mix. Same parent company, same strategy.",
         parent:"TJX Companies", founded:"1956",
         positioning:"TJ Maxx\u2019s older sibling (technically, Marshalls was first). Slightly different vendor relationships mean different brands show up at each. Worth checking both if you\u2019re in the area.",
         target:"Same as TJ Maxx: patient treasure hunters",
         locations:"~1,100 stores across the US",
         menswear:"Similar unpredictable mix to TJ Maxx with some different vendor relationships",
         story:"Founded in Beverly, Massachusetts in 1956 \u2014 actually predates TJ Maxx. Acquired by TJX Companies in 1995. The two chains maintain separate buying teams despite the same parent."},
        {name:"Ross", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Discount chain focused on value",
         desc:"Less designer, more mainstream off-price. Good for basics at rock-bottom prices.",
         parent:"Ross Stores, Inc.", founded:"1982",
         positioning:"The budget end of off-price. Ross targets a lower price point than TJ Maxx/Marshalls with less designer inventory and more mainstream brands. The experience is more chaotic, but prices are lower.",
         target:"Budget-conscious shoppers who prioritize price above all else",
         locations:"~1,700 stores across the US, primarily in the South and West",
         menswear:"Mainstream brands at deep discounts: Levi\u2019s, Nike, Adidas, Haggar, Van Heusen",
         story:"Founded in 1982 in Newark, California. \u201cDress for Less\u201d tagline captures the positioning: functional fashion at the lowest prices. No online store \u2014 in-store only."},
        {name:"Burlington", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Off-price outerwear and basics",
         desc:"Good for outerwear and basics at discount prices. Formerly Burlington Coat Factory.",
         parent:"Burlington Stores, Inc.", founded:"1972",
         positioning:"Originally specialized in coats (hence the old name), now a full off-price department store. Still strongest in outerwear and cold-weather gear.",
         target:"Value shoppers, especially for outerwear and seasonal items",
         locations:"~1,000 stores across the US",
         menswear:"Outerwear-focused off-price: coats, jackets, plus mainstream brand basics",
         story:"Founded in 1972 as Burlington Coat Factory in Burlington, New Jersey. Dropped \u201cCoat Factory\u201d from the name in 2014 to signal broader selection, though outerwear remains the strength."}
      ]
    },
    {
      id: "international", label: "International Luxury", tagClass: "dtg-intl",
      note: "The world\u2019s finest department stores \u2014 worth visiting when traveling. Each offers a unique window into its country\u2019s fashion culture.",
      stores: [
        {name:"Harrods", flag:"\ud83c\uddec\ud83c\udde7", known:"World\u2019s most famous luxury store",
         desc:"7 floors spanning every category of luxury goods. The menswear halls are unmatched in scale and curation.",
         city:"London", founded:"1849", parent:"Qatar Investment Authority",
         positioning:"The world\u2019s most famous department store, period. Harrods is as much a tourist destination as it is a shopping experience. The scale is unmatched \u2014 330 departments across 7 floors. The food halls alone are worth the visit.",
         target:"Global ultra-luxury shoppers, tourists, and London\u2019s wealthy elite",
         locations:"Single flagship at 87\u2013135 Brompton Road, Knightsbridge, London",
         menswear:"Every major luxury house: Gucci, Prada, Dior, Brunello Cucinelli, Zegna, Tom Ford, Brioni",
         watches:"Rolex, Patek Philippe, Audemars Piguet, Cartier, IWC",
         fragrances:"Every prestige house plus exclusive Harrods editions",
         shoes:"John Lobb, Berluti, Church\u2019s, Edward Green, Christian Louboutin",
         story:"Founded by Charles Henry Harrod in 1849 as a small grocery store. Grew into London\u2019s premier luxury retailer by the late 19th century. The terra cotta building in Knightsbridge has been a London landmark since 1905. Owned by Mohamed Al Fayed from 1985 to 2010, then sold to the Qatar Investment Authority. The Latin motto \u2018Omnia Omnibus Ubique\u2019 means \u2018All Things for All People, Everywhere.\u2019"},
        {name:"Selfridges", flag:"\ud83c\uddec\ud83c\udde7", known:"Innovative luxury retail",
         desc:"Strong contemporary and streetwear curation alongside traditional luxury. Fashion-forward buying.",
         city:"London", founded:"1909", parent:"Selfridges Group",
         positioning:"The fashion-forward alternative to Harrods. Selfridges consistently leads in contemporary and streetwear curation. The buying team is more adventurous, and the store feels younger and more energetic than Harrods.",
         target:"Fashion-forward shoppers 25\u201350 who want emerging designers alongside established luxury",
         locations:"4 stores: Oxford Street flagship (London), Manchester (2), Birmingham",
         menswear:"Comme des Gar\u00e7ons, Acne Studios, Ami Paris, Stone Island, Stussy, plus luxury houses",
         story:"Founded by Harry Gordon Selfridge, an American retail visionary, in London in 1909. Selfridge revolutionized retail by making shopping an experience rather than a transaction. The BBC series \u201cMr Selfridge\u201d dramatized his life."},
        {name:"Harvey Nichols", flag:"\ud83c\uddec\ud83c\udde7", known:"Fashion-forward luxury",
         desc:"Known for emerging designers and cutting-edge style. The menswear floors punch above their size.",
         city:"London", founded:"1831", parent:"Dickson Poon",
         positioning:"The most fashion-forward of London\u2019s department stores. Harvey Nicks punches above its size with razor-sharp buying. The Knightsbridge store\u2019s menswear floor is a master class in curation.",
         target:"Fashion insiders, creative professionals, and style-forward luxury shoppers",
         locations:"Flagship in Knightsbridge, London; stores in Leeds, Edinburgh, Manchester, Birmingham, Dublin, plus international",
         menswear:"Bottega Veneta, Loewe, The Row, Jil Sander, Dries Van Noten, Rick Owens",
         story:"Founded in 1831 as a linen shop by Benjamin Harvey. The Knightsbridge flagship opened in 1880. Known for its edgy advertising campaigns and the fifth-floor restaurant/bar, which became a London social institution."},
        {name:"Liberty London", flag:"\ud83c\uddec\ud83c\udde7", known:"Heritage meets avant-garde",
         desc:"Iconic Tudor building housing a unique mix of heritage and avant-garde brands. The fabric department is legendary.",
         city:"London", founded:"1875", parent:"BlueGem Capital Partners",
         positioning:"The most unique department store in the world. The Tudor Revival building (1924) is as much of an attraction as the merchandise. Liberty\u2019s buying philosophy is entirely about discovery \u2014 emerging designers, artisanal finds, and the legendary Liberty print fabrics.",
         target:"Creative, design-conscious shoppers who value uniqueness over brand names",
         locations:"Single store at Regent Street / Great Marlborough Street, London",
         menswear:"Engineered Garments, Universal Works, Portuguese Flannel, YMC, plus curated emerging designers",
         story:"Founded by Arthur Lasenby Liberty in 1875, originally specializing in imported ornaments and fabrics from the Far East. The iconic Tudor building was constructed in 1924 using timbers from two old Royal Navy ships. Liberty print fabrics have been cultural icons since the Art Nouveau period."},
        {name:"Le Bon March\u00e9", flag:"\ud83c\uddeb\ud83c\uddf7", known:"World\u2019s first department store (1838)",
         desc:"LVMH-owned with exquisite curation. La Grande \u00c9picerie next door is the finest food hall in Paris.",
         city:"Paris", founded:"1838", parent:"LVMH",
         positioning:"The original department store \u2014 literally invented the concept. Now LVMH-owned and arguably the most beautifully curated department store in the world. Left Bank location gives it a more intellectual, less touristy feel than Galeries Lafayette.",
         target:"Discerning Parisian shoppers and informed tourists who prefer curation over spectacle",
         locations:"Single store at 24 Rue de S\u00e8vres, 7th arrondissement, Paris",
         menswear:"Dries Van Noten, Lemaire, AMI Paris, Jacquemus, Loewe, plus emerging French designers",
         story:"Founded in 1838 by Aristide Boucicaut and his wife Marguerite. Widely considered the world\u2019s first true department store. The iron-and-glass architecture inspired by Gustave Eiffel is a Paris landmark. Acquired by LVMH (Bernard Arnault) in 1984."},
        {name:"Galeries Lafayette", flag:"\ud83c\uddeb\ud83c\uddf7", known:"The grand dame of Paris retail",
         desc:"Iconic glass dome and comprehensive brand selection. The Boulevard Haussmann flagship is a tourist destination.",
         city:"Paris", founded:"1893", parent:"Galeries Lafayette Group (Moulin family)",
         positioning:"The tourist-friendly luxury department store of Paris. The Art Nouveau glass dome is breathtaking, and the brand selection is comprehensive. More accessible than Le Bon March\u00e9 but equally impressive in scale.",
         target:"International tourists and Parisians shopping luxury and contemporary across all price points",
         locations:"Flagship at 40 Boulevard Haussmann, Paris; 60+ stores across France plus international",
         menswear:"Full luxury spectrum: Dior, Gucci, Prada alongside Sandro, The Kooples, AMI Paris",
         story:"Founded in 1893 by Th\u00e9ophile Bader and his cousin Alphonse Kahn. The iconic Art Nouveau glass dome, designed by Ferdinand Chanut with metalwork by Louis Majorelle, was completed in 1912. Still family-owned by the Moulin family."},
        {name:"Printemps", flag:"\ud83c\uddeb\ud83c\uddf7", known:"Parisian fashion institution",
         desc:"Strong fashion focus with a rooftop terrace overlooking the Sacr\u00e9-C\u0153ur. Excellent buyer\u2019s eye for emerging talent.",
         city:"Paris", founded:"1865", parent:"LMAP (Qatari-backed holding)",
         positioning:"The most fashion-forward of Paris\u2019s grands magasins. Printemps\u2019 buying team has a sharp eye for emerging designers, and the rooftop terrace view of Sacr\u00e9-C\u0153ur is one of the best free views in Paris.",
         target:"Fashion-forward Parisians and tourists who want emerging talent alongside established houses",
         locations:"Flagship at 64 Boulevard Haussmann, Paris; 20+ stores across France",
         menswear:"Strong in emerging French and European designers alongside major luxury houses",
         story:"Founded in 1865 by Jules Jaluzot. The name means \u201cspring\u201d in French. The Art Nouveau cupola, made of 3,185 pieces of colored glass, is a Paris landmark."},
        {name:"KaDeWe", flag:"\ud83c\udde9\ud83c\uddea", known:"Continental Europe\u2019s largest",
         desc:"Massive luxury selection and a legendary food hall on the top floor. Berlin\u2019s answer to Harrods.",
         city:"Berlin", founded:"1907", parent:"Signa Holding / Central Group (Thai)",
         positioning:"Continental Europe\u2019s largest department store and Berlin\u2019s most iconic retail destination. The 6th-floor food hall (\u201cFeinschmeckeretage\u201d) rivals Harrods and is worth the trip alone.",
         target:"Affluent Berlin shoppers and international tourists seeking comprehensive luxury",
         locations:"Single flagship at Tauentzienstra\u00dfe 21\u201324, Berlin",
         menswear:"Comprehensive luxury: Prada, Gucci, Zegna, Brioni, plus German designers",
         story:"Kaufhaus des Westens (\u201cDepartment Store of the West\u201d) opened in 1907. Survived WWII bombing (partially destroyed, rebuilt). Became a symbol of West Berlin\u2019s prosperity during the Cold War. The 6th-floor food hall was expanded in 2023 and is considered one of Europe\u2019s finest."},
        {name:"La Rinascente", flag:"\ud83c\uddee\ud83c\uddf9", known:"Italy\u2019s premier department store",
         desc:"Beautifully curated Italian and international luxury. The Milan flagship overlooks the Duomo.",
         city:"Milan", founded:"1917", parent:"Central Group (Thai)",
         positioning:"Italy\u2019s department store, beautifully curated with a mix of Italian excellence and international luxury. The Milan flagship\u2019s rooftop bar overlooking the Duomo is iconic.",
         target:"Italian shoppers and tourists who want curated Italian and international luxury",
         locations:"12 stores across Italy; flagship in Piazza del Duomo, Milan",
         menswear:"Strong in Italian brands: Zegna, Canali, Herno, Stone Island, plus international luxury",
         story:"The name (\u201cThe Rebirth\u201d) was coined by poet Gabriele D\u2019Annunzio in 1917. The Milan flagship was redesigned in 2013 with a stunning rooftop food hall and terrace. Central Group of Thailand acquired it in 2011."},
        {name:"Isetan", flag:"\ud83c\uddef\ud83c\uddf5", known:"Japan\u2019s finest department store",
         desc:"Impeccable curation and legendary men\u2019s floor in Shinjuku. The buying is arguably the best in the world.",
         city:"Tokyo", founded:"1886", parent:"Isetan Mitsukoshi Holdings",
         positioning:"Arguably the best-curated department store in the world. The Shinjuku men\u2019s building is a 7-floor temple to menswear that has no equivalent anywhere. Japanese buyers are legendary for their eye, and Isetan\u2019s team is the best of the best.",
         target:"Japanese fashion enthusiasts and international visitors who appreciate exceptional curation",
         locations:"Flagship in Shinjuku, Tokyo; stores across Japan plus Singapore, Kuala Lumpur",
         menswear:"The 7-floor men\u2019s building carries everything from Thom Browne and Engineered Garments to Japanese artisans and emerging designers",
         watches:"Grand Seiko, Rolex, Omega, plus Japanese independent watchmakers",
         story:"Founded in 1886 as a kimono shop by Tanji Kosuge. The Shinjuku store opened in 1933. The separate men\u2019s building (ISETAN MEN\u2019S) opened in 2003 and is widely considered the best men\u2019s department store in the world. Merged with Mitsukoshi in 2008."},
        {name:"Holt Renfrew", flag:"\ud83c\udde8\ud83c\udde6", known:"Canada\u2019s answer to Saks",
         desc:"Refined luxury with strong Canadian and international designer mix across major Canadian cities.",
         city:"Toronto", founded:"1837", parent:"W. Galen Weston family",
         positioning:"Canada\u2019s premier luxury retailer. Holt Renfrew serves the same niche as Saks and Neiman Marcus in the US but with a distinctly Canadian sensibility. Strong in showcasing Canadian designers alongside international luxury.",
         target:"Affluent Canadians who want luxury shopping without crossing the border",
         locations:"7 stores across Canada: Toronto, Montreal, Vancouver, Calgary, Edmonton, Ottawa, Winnipeg",
         menswear:"Gucci, Prada, Brunello Cucinelli, Canada Goose, Mackage, plus Canadian designers",
         story:"Founded in 1837 as a small hat shop in Quebec City, making it one of the oldest retailers in Canada. Named after the Holt and Renfrew families. Owned by the Weston family (also behind Selfridges Group and Brown Thomas in Dublin)."},
        {name:"Lane Crawford", flag:"\ud83c\udded\ud83c\uddf0", known:"Asia\u2019s leading luxury fashion retailer",
         desc:"Cutting-edge curation spanning East and West. Strong eye for emerging Asian designers.",
         city:"Hong Kong", founded:"1850", parent:"Lane Crawford Joyce Group",
         positioning:"The luxury fashion authority of Asia. Lane Crawford bridges Eastern and Western fashion like no other retailer, with exceptional curation of emerging Asian designers alongside global luxury houses.",
         target:"Asia\u2019s fashion-forward luxury shoppers who want curated East-meets-West selection",
         locations:"Stores in Hong Kong (IFC Mall, Canton Road, Times Square) and mainland China (Shanghai, Beijing, Chengdu)",
         menswear:"Loewe, Bottega Veneta, Jil Sander, plus emerging Asian designers",
         story:"Founded in 1850 by Scottish entrepreneurs Thomas Ash Lane and Ninian Crawford. One of the oldest luxury retailers in Asia. Known for its fashion-forward buying and support of emerging Asian design talent."},
        {name:"El Palacio de Hierro", flag:"\ud83c\uddf2\ud83c\uddfd", known:"Mexico\u2019s leading luxury store",
         desc:"Comprehensive designer selection serving Latin America\u2019s luxury market.",
         city:"Mexico City", founded:"1891", parent:"Grupo Bal",
         positioning:"Latin America\u2019s premier luxury department store. \u201cThe Iron Palace\u201d serves Mexico\u2019s wealthy elite with comprehensive luxury offerings in spectacular Art Nouveau flagship stores.",
         target:"Mexico\u2019s affluent shoppers seeking international luxury brands",
         locations:"21 stores across Mexico; flagships in Polanco and Santa Fe, Mexico City",
         menswear:"Full luxury portfolio: Louis Vuitton, Gucci, Zegna, Hugo Boss, plus Mexican designers",
         story:"Founded in 1891 by French immigrants. The name \u201cThe Iron Palace\u201d refers to the original iron-structured building. The tagline \u201cTotalmente Palacio\u201d (\u201cTotally Palacio\u201d) is one of the most recognized advertising slogans in Mexico."}
      ]
    },
    {
      id: "multibrand", label: "Specialty & Online", tagClass: "dtg-multi",
      note: "Curated concept stores and online platforms \u2014 smaller than department stores but sharper in point of view. These are where trends often start.",
      stores: [
        {name:"Dover Street Market", flag:"\ud83c\uddec\ud83c\udde7", known:"Fashion as art installation",
         desc:"Comme des Gar\u00e7ons\u2019 retail concept \u2014 avant-garde fashion presented as art. Locations in London, NYC, Tokyo, Beijing.",
         city:"London / NYC / Tokyo", founded:"2004", parent:"Comme des Gar\u00e7ons",
         positioning:"Not a store \u2014 an art installation that happens to sell clothes. Rei Kawakubo\u2019s vision of retail as a constantly evolving creative space. Each floor is designed by a different brand, and the entire store is \u201creset\u201d biannually. This is where fashion\u2019s most avant-garde ideas live.",
         target:"Fashion enthusiasts, creatives, and collectors who see clothing as art",
         locations:"London (Haymarket), NYC (Lexington Ave), Tokyo (Ginza), Singapore, Beijing, LA, Paris",
         menswear:"Comme des Gar\u00e7ons, Junya Watanabe, Sacai, Thom Browne, Nike collaborations, plus emerging designers",
         story:"Founded by Rei Kawakubo (Comme des Gar\u00e7ons founder) and her husband Adrian Joffe in London in 2004. The concept: \u201ccreate a kind of market where various creators from various fields gather together and encounter each other in an ongoing atmosphere of beautiful chaos.\u201d"},
        {name:"Kith", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Streetwear meets luxury",
         desc:"Ronnie Fieg\u2019s concept merging sneakers, collaborations, and curated lifestyle. The cereal bar is iconic.",
         city:"New York", founded:"2011", parent:"Kith (Ronnie Fieg)",
         positioning:"The most successful streetwear-to-luxury crossover retail concept. Ronnie Fieg built Kith from a sneaker shop into a lifestyle brand through relentless collaborations and a sharp eye for the intersection of street and luxury. The in-store cereal bar (Kith Treats) is genius marketing.",
         target:"Sneakerheads and streetwear enthusiasts 18\u201340 who appreciate premium collaborations",
         locations:"NYC (SoHo, Brooklyn, Meatpacking District), Miami, LA, Aspen, Paris, Tokyo, Hawaii",
         menswear:"Kith own brand, Nike, New Balance, Clarks Originals collaborations, plus Columbia, Versace",
         story:"Founded by Ronnie Fieg in 2011, evolving from his sneaker career at David Z. The name comes from the Yiddish/Hebrew word meaning \u201cfriends and acquaintances.\u201d Kith\u2019s Monday Program drops and brand collaborations redefined streetwear retail."},
        {name:"The Armoury", flag:"\ud83c\udded\ud83c\uddf0", known:"Gold standard for tailoring",
         desc:"Menswear specialists \u2014 the gold standard for classic tailoring, accessories, and men\u2019s style done right.",
         city:"Hong Kong / NYC", founded:"2010", parent:"The Armoury (independent)",
         positioning:"The temple of classic menswear. The Armoury represents the absolute pinnacle of traditional men\u2019s dressing \u2014 Neapolitan tailoring, artisanal shoemakers, Japanese craftsmen. If you\u2019re serious about menswear, this is a pilgrimage destination.",
         target:"Menswear connoisseurs who value craft, tailoring, and artisanal quality above trend",
         locations:"Hong Kong (Pedder Building), NYC (Tribeca)",
         menswear:"Ring Jacket, Liverano & Liverano, Drake\u2019s, The Armoury house brand",
         shoes:"Alden, Gaziano & Girling, Carmina, Edward Green",
         story:"Founded in 2010 in Hong Kong by Mark Cho and Alan See. Built on the idea that classic menswear could be presented in a modern, approachable way. The NYC Tribeca location opened in 2014 and became a gathering place for the global menswear community."},
        {name:"Mitchells", flag:"\ud83c\uddfa\ud83c\uddf8", known:"White-glove family-owned luxury",
         desc:"Family-owned luxury chain (Mitchells, Richards, Wilkes Bashford) \u2014 deep brand relationships and exceptional service.",
         city:"Westport, CT", founded:"1958", parent:"Mitchells Family",
         positioning:"The old-money luxury experience. Mitchells represents a dying breed of retail \u2014 family-owned, relationship-driven luxury stores where your salesperson knows your name, your sizes, and your preferences. The personal shopping here rivals Bergdorf\u2019s.",
         target:"Affluent suburban professionals and executives who value personal relationships and service",
         locations:"Mitchells (Westport, CT; Huntington, NY), Richards (Greenwich, CT), Wilkes Bashford (San Francisco), Marios (Seattle, Portland)",
         menswear:"Brunello Cucinelli, Zegna, Brioni, Canali, Kiton, Isaia",
         story:"Founded by Ed and Norma Mitchell in Westport, Connecticut in 1958. The family (now third generation) expanded through acquiring other family-owned luxury stores. The \u201cHugs\u201d culture (the family wrote a book called \u201cHug Your Customers\u201d) is genuine."},
        {name:"Mr Porter", flag:"\ud83c\uddec\ud83c\udde7", known:"Online luxury with editorial curation",
         desc:"NET-A-PORTER\u2019s menswear sibling \u2014 editorial approach to online luxury with exclusive capsule collections.",
         city:"London (online)", founded:"2011", parent:"YOOX NET-A-PORTER (Richemont)",
         positioning:"The gold standard for online menswear. Mr Porter combines luxury shopping with editorial content (The Journal) that actually teaches you how to dress. The buying is exceptional, the product photography is industry-leading, and the exclusive capsule collections are worth following.",
         target:"Style-conscious professionals 28\u201350 who want curated luxury with editorial guidance",
         locations:"Online only (mrporter.com); ships to 170+ countries",
         menswear:"Loro Piana, Brunello Cucinelli, Tom Ford, The Row, plus 500+ brands and exclusive Mr P. house label",
         story:"Launched in 2011 as the menswear counterpart to NET-A-PORTER. The editorial-meets-commerce model influenced every luxury menswear e-commerce site that followed. The Mr P. in-house label launched in 2018 with strong value positioning."},
        {name:"SSENSE", flag:"\ud83c\udde8\ud83c\udde6", known:"Avant-garde and luxury streetwear",
         desc:"Montreal-based online platform with a sharp editorial point of view. Strong in emerging and avant-garde designers.",
         city:"Montreal (online)", founded:"2003", parent:"SSENSE (Atallah brothers)",
         positioning:"Where fashion\u2019s avant-garde lives online. SSENSE\u2019s editorial voice and buying team have an exceptional eye for emerging talent and the intersection of luxury, streetwear, and art. The \u201cEverything Else\u201d section of their content is culturally relevant beyond fashion.",
         target:"Fashion-forward shoppers 20\u201340 who want emerging designers and avant-garde luxury",
         locations:"Online (ssense.com); single retail store in Montreal",
         menswear:"Rick Owens, Maison Margiela, Lemaire, Our Legacy, Acne Studios, plus emerging designers",
         story:"Founded in 2003 by brothers Rami, Firas, and Bassel Atallah in Montreal. Started as a small e-commerce site and grew into one of the most influential luxury fashion platforms globally through sharp editorial curation and technology investment."},
        {name:"Mytheresa", flag:"\ud83c\udde9\ud83c\uddea", known:"European luxury online",
         desc:"Munich-born online luxury with strong European designer selection and VIP personal shopping.",
         city:"Munich (online)", founded:"2006", parent:"Mytheresa (publicly traded)",
         positioning:"The European luxury e-commerce authority. Mytheresa\u2019s strength is in European designer relationships \u2014 they often get exclusive access and capsule collections from houses like Bottega Veneta, Loewe, and Valentino. The VIP personal shopping program is exceptionally well-run.",
         target:"Affluent European and international shoppers who want curated luxury with VIP service",
         locations:"Online (mytheresa.com); ships to 130+ countries",
         menswear:"Bottega Veneta, Loewe, Valentino, Prada, Zegna, plus curated contemporary",
         story:"Started as a Munich boutique in 1987, launched online in 2006. Went public on the NYSE in 2021. Known for exclusive pre-launch access to designer collections and an invite-only VIP program."},
        {name:"END.", flag:"\ud83c\uddec\ud83c\udde7", known:"Sneakers and streetwear destination",
         desc:"Newcastle-born sneaker and streetwear destination \u2014 now a global luxury-meets-street platform.",
         city:"Newcastle (online)", founded:"2005", parent:"END. (independent)",
         positioning:"The best bridge between streetwear and luxury online. END.\u2019s strength is in sneaker launches, streetwear drops, and a buying eye that spans Stussy to Stone Island to Sacai. The Newcastle flagship is worth a visit for its brutalist design.",
         target:"Sneakerheads and streetwear enthusiasts 18\u201335 who want curated drops and luxury-street crossover",
         locations:"Online (endclothing.com); flagship stores in Newcastle and London",
         menswear:"Stone Island, Stussy, Our Legacy, Nike, New Balance, plus luxury crossover brands",
         story:"Founded by Christiaan Sheridan and John Parker in 2005 in Newcastle, UK. Grew from a small sneaker shop into one of the most respected global streetwear and luxury platforms through curated buying and an excellent launch calendar."},
        {name:"Bodega", flag:"\ud83c\uddfa\ud83c\uddf8", known:"Underground sneaker boutique",
         desc:"Hidden-entrance sneaker boutique in Boston and LA \u2014 streetwear curation with an underground edge.",
         city:"Boston / LA", founded:"2006", parent:"Bodega (independent)",
         positioning:"The sneaker shop as speakeasy. Bodega\u2019s Boston store literally has a hidden entrance behind a fake convenience store front. The buying is sharp, the collaborations are coveted, and the discovery factor is part of the brand.",
         target:"Streetwear insiders and sneaker collectors who value underground credibility",
         locations:"Boston (hidden behind fake convenience store), LA, plus online (bdgastore.com)",
         menswear:"Nike, New Balance, Salomon collaborations, Stussy, Carhartt WIP, Bodega house brand",
         story:"Founded in 2006 in Boston. The original store\u2019s entrance was hidden behind a functioning vending machine in what appeared to be a convenience store. This theatrical approach to retail became their brand identity and influenced dozens of concept stores worldwide."}
      ]
    }
  ]
};'''

html = html[:dept_start] + NEW_DEPT_DATA + html[dept_end:]

# ============================================================
# 2. Update tile rendering to be clickable + add detail panel logic
# ============================================================

# Replace showDeptTier to add data-dept-store index to tiles
old_show_tier = '''function showDeptTier(tierNum){
  var t = DEPT_DATA.tiers.find(function(x){ return x.tier === tierNum; });
  if(!t) return;
  deptView = "tier-" + tierNum;
  $("dept-pyr").style.display = "none";
  $("dept-sections").style.display = "none";
  $("dept-burst-title").textContent = "Tier " + t.tier + " \\u2014 " + esc(t.name);
  $("dept-burst-note").textContent = t.note;
  $("dept-tiles").innerHTML = t.stores.map(function(s){
    return '<div class="dept-tile">' +
      '<div class="dt-name">' + deptFlag(s.flag) + ' ' + esc(s.name) + '</div>' +
      '<div class="dt-known">' + esc(s.known) + '</div>' +
      '<div class="dt-desc">' + esc(s.desc) + '</div>' +
      '<div class="dt-meta"><span class="dt-tag dtg' + t.tier + '">Tier ' + t.tier + '</span></div>' +
      (s.brands ? '<div class="dt-brands"><strong>Key Brands:</strong> ' + esc(s.brands) + '</div>' : '') +
      '</div>';
  }).join("");
  $("dept-burst").classList.add("open");
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}'''

new_show_tier = '''function showDeptTier(tierNum){
  var t = DEPT_DATA.tiers.find(function(x){ return x.tier === tierNum; });
  if(!t) return;
  deptView = "tier-" + tierNum;
  $("dept-pyr").style.display = "none";
  $("dept-sections").style.display = "none";
  $("dept-burst-title").textContent = "Tier " + t.tier + " \\u2014 " + esc(t.name);
  $("dept-burst-note").textContent = t.note;
  $("dept-tiles").innerHTML = t.stores.map(function(s, idx){
    return '<div class="dept-tile" data-dept-src="tier" data-dept-tier="' + tierNum + '" data-dept-idx="' + idx + '" role="button" tabindex="0">' +
      '<div class="dt-name">' + deptFlag(s.flag) + ' ' + esc(s.name) + '</div>' +
      '<div class="dt-known">' + esc(s.known) + '</div>' +
      '<div class="dt-desc">' + esc(s.desc) + '</div>' +
      '<div class="dt-meta"><span class="dt-tag dtg' + t.tier + '">Tier ' + t.tier + '</span>' +
        (s.city ? '<span class="dt-tag dtg-intl">' + esc(s.city) + '</span>' : '') +
      '</div>' +
      '<div class="dt-tap">Tap for details \\u2192</div>' +
      '</div>';
  }).join("");
  $("dept-burst").classList.add("open");
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}'''

html = html.replace(old_show_tier, new_show_tier)

# Replace showDeptSection
old_show_sec = '''function showDeptSection(secId){
  var sec = DEPT_DATA.sections.find(function(x){ return x.id === secId; });
  if(!sec) return;
  deptView = secId;
  $("dept-pyr").style.display = "none";
  /* Highlight active section button */
  var btns = $("dept-sections").querySelectorAll(".dept-sec-btn");
  btns.forEach(function(b){ b.setAttribute("aria-pressed", b.dataset.deptSec === secId ? "true" : "false"); });
  $("dept-sections").style.display = "";
  $("dept-burst-title").textContent = sec.label;
  $("dept-burst-note").textContent = sec.note;
  $("dept-tiles").innerHTML = sec.stores.map(function(s){
    return '<div class="dept-tile">' +
      '<div class="dt-name">' + deptFlag(s.flag) + ' ' + esc(s.name) + '</div>' +
      '<div class="dt-known">' + esc(s.known) + '</div>' +
      '<div class="dt-desc">' + esc(s.desc) + '</div>' +
      '<div class="dt-meta">' +
        '<span class="dt-tag ' + sec.tagClass + '">' + esc(sec.label) + '</span>' +
        (s.parent ? '<span class="dt-tag dtg2">' + esc(s.parent) + '</span>' : '') +
        (s.city ? '<span class="dt-tag dtg-intl">' + esc(s.city) + '</span>' : '') +
      '</div>' +
      '</div>';
  }).join("");
  $("dept-burst").classList.add("open");
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}'''

new_show_sec = '''function showDeptSection(secId){
  var sec = DEPT_DATA.sections.find(function(x){ return x.id === secId; });
  if(!sec) return;
  deptView = secId;
  $("dept-pyr").style.display = "none";
  /* Highlight active section button */
  var btns = $("dept-sections").querySelectorAll(".dept-sec-btn");
  btns.forEach(function(b){ b.setAttribute("aria-pressed", b.dataset.deptSec === secId ? "true" : "false"); });
  $("dept-sections").style.display = "";
  $("dept-burst-title").textContent = sec.label;
  $("dept-burst-note").textContent = sec.note;
  $("dept-tiles").innerHTML = sec.stores.map(function(s, idx){
    return '<div class="dept-tile" data-dept-src="sec" data-dept-sec="' + secId + '" data-dept-idx="' + idx + '" role="button" tabindex="0">' +
      '<div class="dt-name">' + deptFlag(s.flag) + ' ' + esc(s.name) + '</div>' +
      '<div class="dt-known">' + esc(s.known) + '</div>' +
      '<div class="dt-desc">' + esc(s.desc) + '</div>' +
      '<div class="dt-meta">' +
        '<span class="dt-tag ' + sec.tagClass + '">' + esc(sec.label) + '</span>' +
        (s.parent ? '<span class="dt-tag dtg2">' + esc(s.parent) + '</span>' : '') +
        (s.city ? '<span class="dt-tag dtg-intl">' + esc(s.city) + '</span>' : '') +
      '</div>' +
      '<div class="dt-tap">Tap for details \\u2192</div>' +
      '</div>';
  }).join("");
  $("dept-burst").classList.add("open");
  $("dept-burst").scrollIntoView({behavior:"smooth", block:"start"});
}'''

html = html.replace(old_show_sec, new_show_sec)

# ============================================================
# 3. Add openDeptDetail function and dept tile click handler
# ============================================================

# Find the closing of the event listener block to add new handlers
old_event_end = '''  /* Dept burst back */
  if(e.target.closest("#dept-burst-back")){
    deptBurstBack();
    return;
  }'''

new_event_end = '''  /* Dept burst back */
  if(e.target.closest("#dept-burst-back")){
    deptBurstBack();
    return;
  }
  /* Dept tile click -> open detail */
  var tile = e.target.closest(".dept-tile[data-dept-src]");
  if(tile){
    var src = tile.dataset.deptSrc;
    var idx = +tile.dataset.deptIdx;
    var store;
    if(src === "tier"){
      var tNum = +tile.dataset.deptTier;
      var t = DEPT_DATA.tiers.find(function(x){ return x.tier === tNum; });
      if(t) store = t.stores[idx];
    } else {
      var secId = tile.dataset.deptSec;
      var sec = DEPT_DATA.sections.find(function(x){ return x.id === secId; });
      if(sec) store = sec.stores[idx];
    }
    if(store) openDeptDetail(store);
    return;
  }'''

html = html.replace(old_event_end, new_event_end)

# Add the openDeptDetail function before the event listener
insert_before = "/* Event listeners */"
dept_detail_fn = '''function openDeptDetail(s){
  var html = '<div class="brand-name">' + deptFlag(s.flag) + ' ' + esc(s.name) + '</div>';
  html += '<div class="brand-tier">' + esc(s.known) + '</div>';
  html += '<div class="desc">' + esc(s.desc) + '</div>';

  if(s.positioning){
    html += '<div class="dept-detail-section"><div class="dept-detail-label">\\ud83c\\udfaf Brand Positioning</div><div class="dept-detail-value">' + esc(s.positioning) + '</div></div>';
  }
  if(s.story){
    html += '<div class="dept-detail-section"><div class="dept-detail-label">\\ud83d\\udcdc The Story</div><div class="dept-detail-value">' + esc(s.story) + '</div></div>';
  }

  html += '<div class="meta-grid">';
  if(s.target) html += '<div class="meta-item"><div class="label">\\ud83d\\udc64 Target Customer</div><div class="value">' + esc(s.target) + '</div></div>';
  if(s.founded) html += '<div class="meta-item"><div class="label">\\ud83d\\udcc5 Founded</div><div class="value">' + esc(s.founded) + (s.parent ? ' \\u00b7 ' + esc(s.parent) : '') + '</div></div>';
  if(s.locations) html += '<div class="meta-item"><div class="label">\\ud83d\\udccd Locations</div><div class="value">' + esc(s.locations) + '</div></div>';
  if(s.city && !s.locations) html += '<div class="meta-item"><div class="label">\\ud83d\\udccd City</div><div class="value">' + esc(s.city) + '</div></div>';
  html += '</div>';

  /* Brand categories */
  var cats = [];
  if(s.menswear) cats.push({label: "\\ud83d\\udc54 Men\\u2019s Clothing", val: s.menswear});
  if(s.watches) cats.push({label: "\\u231a Watches", val: s.watches});
  if(s.fragrances) cats.push({label: "\\ud83e\\ude75 Fragrances", val: s.fragrances});
  if(s.shoes) cats.push({label: "\\ud83d\\udc5e Shoes", val: s.shoes});
  if(s.brands) cats.push({label: "\\ud83c\\udfaf Key Brands", val: s.brands});

  if(cats.length > 0){
    html += '<div class="dept-brands-grid">';
    cats.forEach(function(c){
      html += '<div class="dept-brand-cat"><div class="dept-brand-cat-label">' + c.label + '</div><div class="dept-brand-cat-val">' + esc(c.val) + '</div></div>';
    });
    html += '</div>';
  }

  $("panel-content").innerHTML = html;
  $("overlay").classList.add("open");
  document.body.style.overflow = "hidden";
}

'''

html = html.replace(insert_before, dept_detail_fn + insert_before)

# ============================================================
# 4. Add CSS for dept detail panel + fix tap hint + responsiveness
# ============================================================

# Add new CSS before the dept desktop media query
old_desktop_dept = "  .dept-page-header{padding:3rem 0 1.5rem;}"

new_css_plus_desktop = '''.dept-tile{cursor:pointer;}
.dt-tap{
  font-size:.72rem;color:var(--accent);font-weight:600;
  margin-top:.5rem;letter-spacing:.02em;
  opacity:.7;transition:opacity .2s;
}
.dept-tile:hover .dt-tap,.dept-tile:active .dt-tap{opacity:1;}
.dept-detail-section{
  margin:1rem 0;padding:1rem;border-radius:12px;
  background:var(--bg);
}
.dept-detail-label{
  font-size:.75rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;color:var(--accent);margin-bottom:.4rem;
}
.dept-detail-value{
  font-size:.88rem;color:var(--fg);line-height:1.6;
}
.dept-brands-grid{
  display:grid;grid-template-columns:1fr;gap:.6rem;
  margin-top:1.2rem;
}
.dept-brand-cat{
  padding:.7rem .9rem;border-radius:10px;background:var(--bg);
}
.dept-brand-cat-label{
  font-size:.7rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.05em;color:var(--fg3);margin-bottom:.3rem;
}
.dept-brand-cat-val{
  font-size:.82rem;color:var(--fg);line-height:1.5;
}
  .dept-page-header{padding:3rem 0 1.5rem;}'''

html = html.replace(old_desktop_dept, new_css_plus_desktop)

# Add desktop-specific dept detail enhancements in the desktop media query
old_desktop_tile_hover = "  .dept-tile:hover{transform:translateY(-4px);box-shadow:0 4px 20px rgba(26,24,22,.1);}"

new_desktop_tile = '''  .dept-tile:hover{transform:translateY(-4px);box-shadow:0 4px 20px rgba(26,24,22,.1);}
  .dept-brands-grid{grid-template-columns:1fr 1fr;}
  .dept-detail-section{padding:1.2rem 1.5rem;}'''

html = html.replace(old_desktop_tile_hover, new_desktop_tile)

# ============================================================
# 5. Write the result
# ============================================================
with open("prism.html", "w") as f:
    f.write(html)

print("Done! Enhanced dept store section with detailed profiles and click-to-expand.")
print(f"File size: {len(html)//1024} KB")
