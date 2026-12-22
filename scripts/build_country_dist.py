#!/usr/bin/env python3
"""Add country+flag and distribution channels to every brand in the explorer."""
import re

HTML = "brand_cosmos.html"

# Country mapping: brand_name -> "🇫🇱 Country"
COUNTRY = {
    # T1
    "Zara": "🇪🇸 Spain", "H&M": "🇸🇪 Sweden", "ASOS": "🇬🇧 UK", "Primark": "🇮🇪 Ireland",
    "Shein": "🇨🇳 China", "Forever 21": "🇺🇸 USA", "Old Navy": "🇺🇸 USA", "Gap": "🇺🇸 USA",
    "Target Goodfellow": "🇺🇸 USA", "Amazon Essentials": "🇺🇸 USA", "Uniqlo": "🇯🇵 Japan",
    "Wrangler": "🇺🇸 USA", "Dickies": "🇺🇸 USA", "Champion": "🇺🇸 USA", "Express": "🇺🇸 USA",
    "American Eagle": "🇺🇸 USA", "Abercrombie & Fitch": "🇺🇸 USA", "PacSun": "🇺🇸 USA",
    "Guess": "🇺🇸 USA", "Puma": "🇩🇪 Germany", "Sun + Stone": "🇺🇸 USA",
    "Club Room": "🇺🇸 USA", "Bar III": "🇺🇸 USA", "INC": "🇺🇸 USA", "Alfani": "🇺🇸 USA",
    "Kirkland Signature": "🇺🇸 USA", "Aldo": "🇨🇦 Canada", "Converse": "🇺🇸 USA",
    "Crocs": "🇺🇸 USA", "Hollister": "🇺🇸 USA", "Skechers": "🇺🇸 USA",
    "Urban Outfitters": "🇺🇸 USA", "Levi's": "🇺🇸 USA", "Nike": "🇺🇸 USA",
    "Adidas": "🇩🇪 Germany", "Under Armour": "🇺🇸 USA", "Carhartt": "🇺🇸 USA",
    "Columbia": "🇺🇸 USA", "Eddie Bauer": "🇺🇸 USA", "Levi's Premium": "🇺🇸 USA",
    "Lucky Brand": "🇺🇸 USA", "Vans": "🇺🇸 USA", "Chubbies": "🇺🇸 USA",

    # T2
    "Calvin Klein": "🇺🇸 USA", "Ralph Lauren Polo": "🇺🇸 USA", "Tommy Hilfiger": "🇺🇸 USA",
    "Banana Republic": "🇺🇸 USA", "J.Crew": "🇺🇸 USA", "Brooks Brothers": "🇺🇸 USA",
    "Nautica": "🇺🇸 USA", "Vineyard Vines": "🇺🇸 USA", "Bonobos": "🇺🇸 USA",
    "Psycho Bunny": "🇺🇸 USA", "Johnnie-O": "🇺🇸 USA", "Peter Millar": "🇺🇸 USA",
    "UNTUCKit": "🇺🇸 USA", "Charles Tyrwhitt": "🇬🇧 UK", "Suitsupply": "🇳🇱 Netherlands",
    "Lacoste": "🇫🇷 France", "COS": "🇸🇪 Sweden", "Massimo Dutti": "🇪🇸 Spain",
    "Club Monaco": "🇨🇦 Canada", "Michael Kors": "🇺🇸 USA", "DKNY": "🇺🇸 USA",
    "Hugo Boss": "🇩🇪 Germany", "Kenneth Cole": "🇺🇸 USA", "Madewell": "🇺🇸 USA",
    "Ted Baker": "🇬🇧 UK", "G-Star RAW": "🇳🇱 Netherlands", "True Religion": "🇺🇸 USA",
    "Robert Graham": "🇺🇸 USA", "Scotch & Soda": "🇳🇱 Netherlands",
    "Carhartt WIP": "🇩🇪 Germany", "Everlane": "🇺🇸 USA", "Buck Mason": "🇺🇸 USA",
    "Alex Mill": "🇺🇸 USA", "Marine Layer": "🇺🇸 USA", "Frank and Oak": "🇨🇦 Canada",
    "Flint and Tinder": "🇺🇸 USA", "Faherty": "🇺🇸 USA",
    "Lululemon": "🇨🇦 Canada", "Rhone": "🇺🇸 USA", "Vuori": "🇺🇸 USA",
    "Outdoor Voices": "🇺🇸 USA", "Tracksmith": "🇺🇸 USA", "Alo Yoga": "🇺🇸 USA",
    "TravisMathew": "🇺🇸 USA", "On Running": "🇨🇭 Switzerland",
    "New Balance": "🇺🇸 USA", "ASICS": "🇯🇵 Japan",
    "Patagonia": "🇺🇸 USA", "The North Face": "🇺🇸 USA", "Arc'teryx": "🇨🇦 Canada",
    "L.L.Bean": "🇺🇸 USA", "Pendleton": "🇺🇸 USA", "Filson": "🇺🇸 USA",
    "Barbour": "🇬🇧 UK", "DL1961": "🇺🇸 USA", "Joe's Jeans": "🇺🇸 USA",
    "PAIGE": "🇺🇸 USA", "AG Jeans": "🇺🇸 USA", "7 For All Mankind": "🇺🇸 USA",
    "Mango Man": "🇪🇸 Spain", "Woolrich": "🇺🇸 USA",
    "Armani Exchange": "🇮🇹 Italy", "Birkenstock": "🇩🇪 Germany",
    "Cole Haan": "🇺🇸 USA", "Diesel": "🇮🇹 Italy", "Dr. Martens": "🇬🇧 UK",
    "ECCO": "🇩🇰 Denmark", "Fjällräven": "🇸🇪 Sweden", "Indochino": "🇨🇦 Canada",
    "Mack Weldon": "🇺🇸 USA", "Rains": "🇩🇰 Denmark",
    "Save the Duck": "🇮🇹 Italy", "Timberland": "🇺🇸 USA", "UGG": "🇺🇸 USA",
    "Veja": "🇫🇷 France", "Rodd & Gunn": "🇳🇿 New Zealand",
    "Alpha Industries": "🇺🇸 USA", "Ben Sherman": "🇬🇧 UK", "Cuts": "🇺🇸 USA",
    "Hoka": "🇫🇷 France", "Mizzen+Main": "🇺🇸 USA", "Outerknown": "🇺🇸 USA",
    "Reigning Champ": "🇨🇦 Canada", "Fair Harbor": "🇺🇸 USA",

    # T3
    "Theory": "🇺🇸 USA", "Reiss": "🇬🇧 UK", "AllSaints": "🇬🇧 UK",
    "Todd Snyder": "🇺🇸 USA", "Vince": "🇺🇸 USA", "John Varvatos": "🇺🇸 USA",
    "Rag & Bone": "🇺🇸 USA", "Billy Reid": "🇺🇸 USA", "Sandro": "🇫🇷 France",
    "The Kooples": "🇫🇷 France", "Helmut Lang": "🇺🇸 USA", "Frame": "🇺🇸 USA",
    "APC": "🇫🇷 France", "Acne Studios": "🇸🇪 Sweden", "Norse Projects": "🇩🇰 Denmark",
    "NN07": "🇩🇰 Denmark", "Filippa K": "🇸🇪 Sweden", "Margaret Howell": "🇬🇧 UK",
    "Sunspel": "🇬🇧 UK", "Stüssy": "🇺🇸 USA", "Kith": "🇺🇸 USA",
    "Aimé Leon Dore": "🇺🇸 USA", "Noah": "🇺🇸 USA",
    "Our Legacy": "🇸🇪 Sweden", "Stone Island": "🇮🇹 Italy",
    "Herno": "🇮🇹 Italy", "Moncler": "🇮🇹 Italy",
    "Canada Goose": "🇨🇦 Canada", "Officine Générale": "🇫🇷 France",
    "ATM": "🇺🇸 USA", "BAPE": "🇯🇵 Japan", "Boggi Milano": "🇮🇹 Italy",
    "Coach": "🇺🇸 USA", "Falconeri": "🇮🇹 Italy",
    "IRO": "🇫🇷 France", "James Perse": "🇺🇸 USA", "Ksubi": "🇦🇺 Australia",
    "Mackage": "🇨🇦 Canada", "Moose Knuckles": "🇨🇦 Canada",
    "Proper Cloth": "🇺🇸 USA", "Salomon": "🇫🇷 France",
    "Schott NYC": "🇺🇸 USA", "Snow Peak": "🇯🇵 Japan",
    "Vilebrequin": "🇫🇷 France", "Zadig & Voltaire": "🇫🇷 France",
    "Emporio Armani": "🇮🇹 Italy", "Orlebar Brown": "🇬🇧 UK",
    "Palm Angels": "🇮🇹 Italy", "Parajumpers": "🇮🇹 Italy",
    "Purple Brand": "🇨🇦 Canada", "Rowing Blazers": "🇺🇸 USA",
    "RRL": "🇺🇸 USA", "Citizens of Humanity": "🇺🇸 USA", "Belstaff": "🇬🇧 UK",

    # T4
    "Canali": "🇮🇹 Italy", "Brunello Cucinelli": "🇮🇹 Italy", "Corneliani": "🇮🇹 Italy",
    "Paul Smith": "🇬🇧 UK", "Etro": "🇮🇹 Italy",
    "Golden Goose": "🇮🇹 Italy", "Kenzo": "🇫🇷 France", "R13": "🇺🇸 USA",
    "Y-3": "🇯🇵 Japan", "Fear of God": "🇺🇸 USA", "Off-White": "🇮🇹 Italy",
    "AMI Paris": "🇫🇷 France", "Isabel Marant": "🇫🇷 France",
    "Lemaire": "🇫🇷 France", "Jil Sander": "🇮🇹 Italy",
    "Barena Venezia": "🇮🇹 Italy", "Luca Faloni": "🇮🇹 Italy",
    "Boglioli": "🇮🇹 Italy", "Bode": "🇺🇸 USA", "Drake's": "🇬🇧 UK",
    "Eleventy": "🇮🇹 Italy", "Jacquemus": "🇫🇷 France",
    "Rhude": "🇺🇸 USA", "Sacai": "🇯🇵 Japan", "MooRER": "🇮🇹 Italy",

    # T5
    "Tom Ford": "🇺🇸 USA", "Gucci": "🇮🇹 Italy",
    "Prada": "🇮🇹 Italy", "Versace": "🇮🇹 Italy", "Burberry": "🇬🇧 UK",
    "Balenciaga": "🇫🇷 France", "Givenchy": "🇫🇷 France",
    "Saint Laurent": "🇫🇷 France", "Valentino": "🇮🇹 Italy",
    "Dior": "🇫🇷 France", "Alexander McQueen": "🇬🇧 UK",
    "Dolce & Gabbana": "🇮🇹 Italy", "Balmain": "🇫🇷 France",
    "Bottega Veneta": "🇮🇹 Italy", "Hermès": "🇫🇷 France",
    "Louis Vuitton": "🇫🇷 France", "Fendi": "🇮🇹 Italy",
    "Giorgio Armani": "🇮🇹 Italy", "Zegna": "🇮🇹 Italy",
    "Thom Browne": "🇺🇸 USA", "Rick Owens": "🇺🇸 USA",
    "Maison Margiela": "🇫🇷 France", "Dries Van Noten": "🇧🇪 Belgium",
    "Amiri": "🇺🇸 USA", "Loro Piana": "🇮🇹 Italy",
    "Ferragamo": "🇮🇹 Italy", "Loewe": "🇪🇸 Spain",
    "Bergdorf Goodman": "🇺🇸 USA", "Brioni": "🇮🇹 Italy",
    "Thursday Boots": "🇺🇸 USA",
    "Comme des Garçons": "🇯🇵 Japan", "Isaia": "🇮🇹 Italy",
    "Lanvin": "🇫🇷 France", "Kiton": "🇮🇹 Italy",
    "Quince": "🇺🇸 USA",
}

# Distribution: brand_name -> "Channel1 · Channel2 · ..."
# Key: OWN = Own stores, NDM = Nordstrom, SAK = Saks, BLM = Bloomingdale's, NM = Neiman Marcus, MAC = Macy's, ONL = Online only, MR = Multi-retailer
DIST = {
    # T1
    "Zara": "Own stores · Own website",
    "H&M": "Own stores · Own website",
    "ASOS": "Online only",
    "Primark": "Own stores only",
    "Shein": "Online only",
    "Forever 21": "Own stores · Own website",
    "Old Navy": "Own stores · Own website",
    "Gap": "Own stores · Own website · Nordstrom (select)",
    "Target Goodfellow": "Target stores only",
    "Amazon Essentials": "Amazon only",
    "Uniqlo": "Own stores · Own website",
    "Wrangler": "Macy's · Amazon · Walmart · Multi-retailer",
    "Dickies": "Own stores · Amazon · Multi-retailer",
    "Champion": "Own stores · Macy's · Nordstrom · Multi-retailer",
    "Express": "Own stores · Own website",
    "American Eagle": "Own stores · Own website",
    "Abercrombie & Fitch": "Own stores · Own website · Nordstrom",
    "PacSun": "Own stores · Own website",
    "Guess": "Own stores · Macy's · Nordstrom",
    "Puma": "Own stores · Nordstrom · Macy's · Multi-retailer",
    "Sun + Stone": "Macy's exclusive",
    "Club Room": "Macy's exclusive",
    "Bar III": "Macy's exclusive",
    "INC": "Macy's exclusive",
    "Alfani": "Macy's exclusive",
    "Kirkland Signature": "Costco exclusive",
    "Aldo": "Own stores · Own website · Nordstrom · Macy's",
    "Converse": "Own stores · Nordstrom · Macy's · Multi-retailer",
    "Crocs": "Own stores · Nordstrom · Macy's · Multi-retailer",
    "Hollister": "Own stores · Own website",
    "Skechers": "Own stores · Macy's · Multi-retailer",
    "Urban Outfitters": "Own stores · Own website",
    "Levi's": "Own stores · Nordstrom · Macy's · Bloomingdale's · Multi-retailer",
    "Nike": "Own stores · Nordstrom · Macy's · Multi-retailer",
    "Adidas": "Own stores · Nordstrom · Macy's · Multi-retailer",
    "Under Armour": "Own stores · Nordstrom · Macy's · Multi-retailer",
    "Carhartt": "Own stores · Own website · Multi-retailer",
    "Columbia": "Own stores · Nordstrom · Macy's · Multi-retailer",
    "Eddie Bauer": "Own stores · Own website",
    "Levi's Premium": "Own stores · Nordstrom · Bloomingdale's",
    "Lucky Brand": "Own stores · Nordstrom · Macy's",
    "Vans": "Own stores · Nordstrom · Multi-retailer",
    "Chubbies": "Own website · Nordstrom",

    # T2
    "Calvin Klein": "Own stores · Nordstrom · Macy's · Bloomingdale's",
    "Ralph Lauren Polo": "Own stores · Nordstrom · Macy's · Bloomingdale's · Saks",
    "Tommy Hilfiger": "Own stores · Nordstrom · Macy's",
    "Banana Republic": "Own stores · Own website",
    "J.Crew": "Own stores · Own website · Nordstrom (select)",
    "Brooks Brothers": "Own stores · Own website · Nordstrom",
    "Nautica": "Own stores · Macy's",
    "Vineyard Vines": "Own stores · Own website · Nordstrom",
    "Bonobos": "Own stores · Nordstrom",
    "Psycho Bunny": "Own stores · Nordstrom · Bloomingdale's",
    "Johnnie-O": "Own website · Nordstrom",
    "Peter Millar": "Own stores · Nordstrom · Neiman Marcus · Saks",
    "UNTUCKit": "Own stores · Nordstrom",
    "Charles Tyrwhitt": "Own stores · Own website",
    "Suitsupply": "Own stores · Own website",
    "Lacoste": "Own stores · Nordstrom · Macy's · Bloomingdale's",
    "COS": "Own stores · Own website",
    "Massimo Dutti": "Own stores · Own website",
    "Club Monaco": "Own stores · Nordstrom · Bloomingdale's",
    "Michael Kors": "Own stores · Nordstrom · Macy's · Bloomingdale's",
    "DKNY": "Own stores · Macy's · Nordstrom · Bloomingdale's",
    "Hugo Boss": "Own stores · Nordstrom · Macy's · Bloomingdale's · Saks · Neiman Marcus",
    "Kenneth Cole": "Own stores · Macy's",
    "Madewell": "Own stores · Nordstrom",
    "Ted Baker": "Own stores · Nordstrom · Bloomingdale's",
    "G-Star RAW": "Own stores · Nordstrom",
    "True Religion": "Own stores · Nordstrom · Bloomingdale's",
    "Robert Graham": "Own stores · Nordstrom · Neiman Marcus · Bloomingdale's",
    "Scotch & Soda": "Own stores · Nordstrom",
    "Carhartt WIP": "Own stores · Own website · Select boutiques",
    "Everlane": "Own stores · Own website",
    "Buck Mason": "Own stores · Own website · Nordstrom",
    "Alex Mill": "Own website · Select boutiques",
    "Marine Layer": "Own stores · Own website · Nordstrom",
    "Frank and Oak": "Own stores · Own website",
    "Flint and Tinder": "Huckberry exclusive · Online only",
    "Faherty": "Own stores · Nordstrom · Bloomingdale's",
    "Lululemon": "Own stores · Own website",
    "Rhone": "Own website · Nordstrom",
    "Vuori": "Own stores · Nordstrom · REI",
    "Outdoor Voices": "Own stores · Own website",
    "Tracksmith": "Own stores · Own website",
    "Alo Yoga": "Own stores · Own website · Nordstrom",
    "TravisMathew": "Own stores · Nordstrom",
    "On Running": "Own stores · Nordstrom · Bloomingdale's · Multi-retailer",
    "New Balance": "Own stores · Nordstrom · Multi-retailer",
    "ASICS": "Own stores · Nordstrom · Multi-retailer",
    "Patagonia": "Own stores · Own website · Nordstrom · REI",
    "The North Face": "Own stores · Nordstrom · Macy's · Bloomingdale's",
    "Arc'teryx": "Own stores · Own website · REI · Nordstrom",
    "L.L.Bean": "Own stores · Own website",
    "Pendleton": "Own stores · Own website · Nordstrom",
    "Filson": "Own stores · Own website · Nordstrom",
    "Barbour": "Own stores · Nordstrom · Bloomingdale's",
    "DL1961": "Nordstrom · Bloomingdale's · Select boutiques",
    "Joe's Jeans": "Nordstrom · Bloomingdale's · Saks",
    "PAIGE": "Own stores · Nordstrom · Bloomingdale's · Saks · Neiman Marcus",
    "AG Jeans": "Nordstrom · Bloomingdale's · Saks · Neiman Marcus",
    "7 For All Mankind": "Own stores · Nordstrom · Bloomingdale's",
    "Mango Man": "Own stores · Own website",
    "Woolrich": "Own stores · Select retailers",
    "Armani Exchange": "Own stores · Macy's · Bloomingdale's",
    "Birkenstock": "Own stores · Nordstrom · Multi-retailer",
    "Cole Haan": "Own stores · Nordstrom · Macy's",
    "Diesel": "Own stores · Nordstrom · Bloomingdale's · Saks",
    "Dr. Martens": "Own stores · Nordstrom · Multi-retailer",
    "ECCO": "Own stores · Nordstrom",
    "Fjällräven": "Own stores · Nordstrom · REI",
    "Indochino": "Own stores · Own website (made to measure)",
    "Mack Weldon": "Own website · Nordstrom",
    "Rains": "Own website · Nordstrom · Bloomingdale's",
    "Save the Duck": "Nordstrom · Bloomingdale's · Select boutiques",
    "Timberland": "Own stores · Nordstrom · Macy's · Multi-retailer",
    "UGG": "Own stores · Nordstrom · Bloomingdale's · Multi-retailer",
    "Veja": "Nordstrom · Bloomingdale's · Select boutiques",
    "Rodd & Gunn": "Own stores · Nordstrom",
    "Alpha Industries": "Own stores · Nordstrom · Bloomingdale's",
    "Ben Sherman": "Own website · Nordstrom · Select retailers",
    "Cuts": "Own website · Nordstrom",
    "Hoka": "Own stores · Nordstrom · Multi-retailer",
    "Mizzen+Main": "Own stores · Own website · Nordstrom",
    "Outerknown": "Own website · Nordstrom",
    "Reigning Champ": "Own website · Nordstrom",
    "Fair Harbor": "Own website · Nordstrom",

    # T3
    "Theory": "Own stores · Nordstrom · Saks · Bloomingdale's · Neiman Marcus",
    "Reiss": "Own stores · Nordstrom · Bloomingdale's",
    "AllSaints": "Own stores · Nordstrom · Bloomingdale's",
    "Todd Snyder": "Own stores · Own website · Nordstrom",
    "Vince": "Own stores · Nordstrom · Saks · Bloomingdale's · Neiman Marcus",
    "John Varvatos": "Own stores · Nordstrom · Bloomingdale's",
    "Rag & Bone": "Own stores · Nordstrom · Saks · Bloomingdale's",
    "Billy Reid": "Own stores · Nordstrom · Bloomingdale's",
    "Sandro": "Own stores · Nordstrom · Bloomingdale's",
    "The Kooples": "Own stores · Nordstrom · Bloomingdale's",
    "Helmut Lang": "Nordstrom · Saks · Bloomingdale's",
    "Frame": "Own stores · Nordstrom · Saks · Bloomingdale's · Neiman Marcus",
    "APC": "Own stores · Nordstrom · Bloomingdale's",
    "Acne Studios": "Own stores · Nordstrom · Saks · Bloomingdale's",
    "Norse Projects": "Own website · Nordstrom · Select boutiques",
    "NN07": "Own website · Nordstrom · Select boutiques",
    "Filippa K": "Own stores · Select boutiques",
    "Margaret Howell": "Own stores · Select boutiques",
    "Sunspel": "Own stores · Own website · Nordstrom · Select boutiques",
    "Stüssy": "Own stores · Nordstrom · Select boutiques",
    "Kith": "Own stores · Own website",
    "Aimé Leon Dore": "Own stores · Own website",
    "Noah": "Own stores · Own website · Select boutiques",
    "Our Legacy": "Own stores · Nordstrom · Select boutiques",
    "Stone Island": "Own stores · Nordstrom · Saks",
    "Herno": "Nordstrom · Saks · Neiman Marcus",
    "Moncler": "Own stores · Nordstrom · Saks · Bloomingdale's · Neiman Marcus",
    "Canada Goose": "Own stores · Nordstrom · Saks · Bloomingdale's · Neiman Marcus",
    "Officine Générale": "Nordstrom · Bloomingdale's · Select boutiques",
    "ATM": "Own website · Nordstrom · Bloomingdale's",
    "BAPE": "Own stores · Own website",
    "Boggi Milano": "Own stores · Own website",
    "Coach": "Own stores · Nordstrom · Macy's · Bloomingdale's",
    "Falconeri": "Own stores · Own website",
    "IRO": "Own stores · Nordstrom · Bloomingdale's",
    "James Perse": "Own stores · Nordstrom · Saks",
    "Ksubi": "Own stores · Nordstrom · Saks · Bloomingdale's",
    "Mackage": "Own stores · Nordstrom · Saks · Bloomingdale's",
    "Moose Knuckles": "Own stores · Nordstrom · Saks · Bloomingdale's",
    "Proper Cloth": "Own stores · Own website (made to measure)",
    "Salomon": "Own stores · Nordstrom · Multi-retailer",
    "Schott NYC": "Own stores · Own website · Nordstrom",
    "Snow Peak": "Own stores · Nordstrom · Select boutiques",
    "Vilebrequin": "Own stores · Nordstrom · Bloomingdale's · Neiman Marcus",
    "Zadig & Voltaire": "Own stores · Nordstrom · Bloomingdale's",
    "Emporio Armani": "Own stores · Nordstrom · Saks · Bloomingdale's · Neiman Marcus",
    "Orlebar Brown": "Own stores · Nordstrom · Bloomingdale's · Neiman Marcus",
    "Palm Angels": "Own stores · Nordstrom · Saks",
    "Parajumpers": "Nordstrom · Bloomingdale's · Select boutiques",
    "Purple Brand": "Nordstrom · Saks · Bloomingdale's",
    "Rowing Blazers": "Own stores · Own website · Select boutiques",
    "RRL": "Ralph Lauren stores · Own website · Select boutiques",
    "Citizens of Humanity": "Nordstrom · Bloomingdale's · Saks · Select boutiques",
    "Belstaff": "Own stores · Nordstrom · Saks · Bloomingdale's",

    # T4
    "Canali": "Own stores · Nordstrom · Saks · Neiman Marcus",
    "Brunello Cucinelli": "Own stores · Saks · Neiman Marcus · Bergdorf Goodman",
    "Corneliani": "Own stores · Nordstrom · Saks · Neiman Marcus",
    "Paul Smith": "Own stores · Nordstrom · Saks · Bloomingdale's",
    "Etro": "Own stores · Saks · Nordstrom · Neiman Marcus",
    "Golden Goose": "Own stores · Nordstrom · Saks · Bloomingdale's · Neiman Marcus",
    "Kenzo": "Own stores · Nordstrom · Saks · Bloomingdale's",
    "R13": "Nordstrom · Saks · Bloomingdale's",
    "Y-3": "Own stores · Nordstrom · Saks",
    "Fear of God": "Own stores · Nordstrom · Saks · Bloomingdale's",
    "Off-White": "Own stores · Nordstrom · Saks",
    "AMI Paris": "Own stores · Nordstrom · Saks · Bloomingdale's",
    "Isabel Marant": "Own stores · Nordstrom · Saks · Bloomingdale's",
    "Lemaire": "Nordstrom · Saks · Select boutiques",
    "Jil Sander": "Own stores · Nordstrom · Saks",
    "Barena Venezia": "Nordstrom · Select boutiques",
    "Luca Faloni": "Own stores · Own website",
    "Boglioli": "Nordstrom · Saks · Neiman Marcus · Select boutiques",
    "Bode": "Nordstrom · Saks · Bergdorf Goodman · Select boutiques",
    "Drake's": "Own stores · Own website · Select boutiques",
    "Eleventy": "Nordstrom · Saks · Neiman Marcus",
    "Jacquemus": "Own stores · Saks · Nordstrom · Bloomingdale's",
    "Rhude": "Own website · Saks · Nordstrom",
    "Sacai": "Own stores · Nordstrom · Saks · Bergdorf Goodman",
    "MooRER": "Own stores · Nordstrom · Saks · Neiman Marcus",

    # T5
    "Tom Ford": "Own stores · Saks · Neiman Marcus · Bergdorf Goodman · Nordstrom",
    "Gucci": "Own stores · Saks · Neiman Marcus · Bloomingdale's · Nordstrom",
    "Prada": "Own stores · Saks · Neiman Marcus · Bergdorf Goodman · Bloomingdale's · Nordstrom",
    "Versace": "Own stores · Saks · Neiman Marcus · Bloomingdale's · Nordstrom",
    "Burberry": "Own stores · Saks · Neiman Marcus · Bloomingdale's · Nordstrom",
    "Balenciaga": "Own stores · Saks · Neiman Marcus · Nordstrom",
    "Givenchy": "Own stores · Saks · Neiman Marcus · Nordstrom",
    "Saint Laurent": "Own stores · Saks · Neiman Marcus · Bergdorf Goodman · Nordstrom",
    "Valentino": "Own stores · Saks · Neiman Marcus · Bergdorf Goodman · Nordstrom",
    "Dior": "Own stores · Saks · Neiman Marcus · Bergdorf Goodman",
    "Alexander McQueen": "Own stores · Saks · Neiman Marcus · Nordstrom",
    "Dolce & Gabbana": "Own stores · Saks · Neiman Marcus · Nordstrom",
    "Balmain": "Own stores · Saks · Neiman Marcus · Nordstrom",
    "Bottega Veneta": "Own stores · Saks · Neiman Marcus · Nordstrom",
    "Hermès": "Own stores only",
    "Louis Vuitton": "Own stores only",
    "Fendi": "Own stores · Saks · Neiman Marcus · Bloomingdale's · Nordstrom",
    "Giorgio Armani": "Own stores · Saks · Neiman Marcus · Nordstrom",
    "Zegna": "Own stores · Saks · Neiman Marcus · Nordstrom · Bloomingdale's",
    "Thom Browne": "Own stores · Saks · Nordstrom · Bergdorf Goodman",
    "Rick Owens": "Own stores · Saks · Nordstrom · Select boutiques",
    "Maison Margiela": "Own stores · Saks · Nordstrom",
    "Dries Van Noten": "Saks · Nordstrom · Bergdorf Goodman · Select boutiques",
    "Amiri": "Own stores · Saks · Neiman Marcus · Nordstrom · Bloomingdale's",
    "Loro Piana": "Own stores · Saks · Neiman Marcus · Bergdorf Goodman",
    "Ferragamo": "Own stores · Saks · Neiman Marcus · Bloomingdale's · Nordstrom",
    "Loewe": "Own stores · Saks · Neiman Marcus · Nordstrom",
    "Bergdorf Goodman": "Bergdorf Goodman stores only",
    "Brioni": "Own stores · Saks · Neiman Marcus · Nordstrom",
    "Thursday Boots": "Own website · Nordstrom",
    "Comme des Garçons": "Own stores · Nordstrom · Saks · Bergdorf Goodman · Select boutiques",
    "Isaia": "Own stores · Saks · Neiman Marcus · Nordstrom · Bergdorf Goodman",
    "Lanvin": "Own stores · Saks · Neiman Marcus · Nordstrom",
    "Kiton": "Own stores · Saks · Neiman Marcus · Bergdorf Goodman",
    "Quince": "Online only (own website)",
}

# ───────────────────────────────────────────
with open(HTML, "r") as f:
    html = f.read()

# Parse brand data array
b_start = html.index("const B=[")
depth = 0
pos = html.index("[", b_start)
for i in range(pos, len(html)):
    if html[i] == '[': depth += 1
    elif html[i] == ']':
        depth -= 1
        if depth == 0:
            b_end = i + 1  # include the ]
            break

data_str = html[pos:b_end]  # the full [...] array

# Extract each brand entry using regex
# Each entry is [...] potentially with comments between them
entries = []
entry_pattern = re.compile(r'\["([^"]+)"')
# Find all brand names to verify
brand_names = entry_pattern.findall(data_str)
print(f"Found {len(brand_names)} brands in data")

# Check coverage
missing_country = [n for n in brand_names if n not in COUNTRY]
missing_dist = [n for n in brand_names if n not in DIST]
if missing_country:
    print(f"Missing country for: {missing_country}")
if missing_dist:
    print(f"Missing distribution for: {missing_dist}")

# Now modify each brand entry to add country and distribution
# Format: add two more fields at the end of each array entry
# New format: [name, tier, cat, desc, known, pop, pod, aud, star?, country, dist]

# We'll process the data string, finding each [...] entry and appending fields
def add_fields(match_text):
    """Process the const B=[...] block and add fields to each entry."""
    result = match_text

    for name in brand_names:
        country = COUNTRY.get(name, "")
        dist = DIST.get(name, "")

        # Escape for JS string
        country_e = country.replace('"', '\\"')
        dist_e = dist.replace('"', '\\"')

        # Find this brand's entry and add fields before the closing ]
        # Pattern: ["BrandName",...] - we need to find the specific entry
        # Look for the entry by its exact name
        escaped_name = re.escape(name).replace('\\"', '"')

        # Find pattern: ["Name",... then the closing ]
        # We need to be careful with nested structures
        search = f'["{name}",'
        idx = result.find(search)
        if idx == -1:
            print(f"  Could not find entry for: {name}")
            continue

        # Find the closing ] for this entry
        depth = 0
        for j in range(idx, len(result)):
            if result[j] == '[': depth += 1
            elif result[j] == ']':
                depth -= 1
                if depth == 0:
                    # Insert before this ]
                    insert = f',"{country_e}","{dist_e}"'
                    result = result[:j] + insert + result[j:]
                    break

    return result

new_data = add_fields(data_str)
html = html[:pos] + new_data + html[b_end:]

# Update the brand data comment to reflect new format
old_comment = '// [name, tier, cat, description, knownFor, pointsOfParity, pointsOfDiff, targetAudience, star?]'
new_comment = '// [name, tier, cat, description, knownFor, pointsOfParity, pointsOfDiff, targetAudience, star?, country, distribution]'
html = html.replace(old_comment, new_comment)

# ─── UPDATE showDetail to display country + distribution ───
old_detail = '''$("dc").innerHTML=`<div class="dp-cat"><span class="cd" style="background:var(--${c})"></span>${esc(cn[0])}</div><div class="dp-name">${esc(b[0])}</div><div class="dp-tier">Tier ${b[1]} · ${esc(TIERS[b[1]].price)}</div><div class="dp-desc">${esc(b[3])}</div>${b[4]?`<div class="dp-known" style="--cat-c:var(--${c})"><div class="kl">Known for</div><p>${esc(b[4])}</p></div>`:""}${b[5]?`<div class="dp-pop"><div class="kl">Points of Parity</div><p>${esc(b[5])}</p></div>`:""}${b[6]?`<div class="dp-pod" style="--cat-c:var(--${c})"><div class="kl">Points of Differentiation</div><p>${esc(b[6])}</p></div>`:""}${b[7]?`<div class="dp-aud"><div class="kl">Target Audience</div><p>${esc(b[7])}</p></div>`:""}`;'''

new_detail = '''$("dc").innerHTML=`<div class="dp-cat"><span class="cd" style="background:var(--${c})"></span>${esc(cn[0])}</div><div class="dp-name">${b[9]?b[9].split(" ")[0]+" ":""}${esc(b[0])}</div><div class="dp-tier">Tier ${b[1]} · ${esc(TIERS[b[1]].price)}${b[9]?" · "+esc(b[9])+"":""}</div><div class="dp-desc">${esc(b[3])}</div>${b[4]?`<div class="dp-known" style="--cat-c:var(--${c})"><div class="kl">Known for</div><p>${esc(b[4])}</p></div>`:""}${b[10]?`<div class="dp-dist"><div class="kl">Where to buy</div><p>${esc(b[10])}</p></div>`:""}${b[5]?`<div class="dp-pop"><div class="kl">Points of Parity</div><p>${esc(b[5])}</p></div>`:""}${b[6]?`<div class="dp-pod" style="--cat-c:var(--${c})"><div class="kl">Points of Differentiation</div><p>${esc(b[6])}</p></div>`:""}${b[7]?`<div class="dp-aud"><div class="kl">Target Audience</div><p>${esc(b[7])}</p></div>`:""}`;'''

html = html.replace(old_detail, new_detail)

# ─── UPDATE brand node to show flag emoji ───
old_node = '''el.innerHTML=`<span class="cd" style="background:var(--${c})"></span>${esc(b[0])}${b[8]?\'<span class="star">★</span>\':""}`;'''
new_node = '''el.innerHTML=`<span class="cd" style="background:var(--${c})"></span>${b[9]?b[9].split(" ")[0]+" ":""}${esc(b[0])}${b[8]?\'<span class="star">★</span>\':""}`;'''
html = html.replace(old_node, new_node)

# ─── ADD CSS for distribution section ───
old_css = '.dp-pod{border-left:3px solid var(--cat-c,var(--fg3))}'
new_css = '''.dp-dist{margin-top:14px;padding:12px 14px;border-radius:10px;background:var(--bg2);font-size:14px;line-height:1.6;border-left:3px solid var(--m)}
.dp-dist .kl{font:600 10px/1 var(--fd);letter-spacing:.1em;text-transform:uppercase;color:var(--fg3);margin-bottom:5px}
.dp-dist p{color:var(--fg2)}
.dp-pod{border-left:3px solid var(--cat-c,var(--fg3))}'''
html = html.replace(old_css, new_css)

# ─── FIX PYRAMID TEXT CUTOFF ───
# Remove overflow:hidden from pyr-tier and allow text wrapping on mobile
old_pyr = '''padding:14px 22px;border-radius:12px;cursor:pointer;
  border:1px solid transparent;transition:all .35s ease;position:relative;overflow:hidden;'''
new_pyr = '''padding:14px 22px;border-radius:12px;cursor:pointer;
  border:1px solid transparent;transition:all .35s ease;position:relative;overflow:visible;'''
html = html.replace(old_pyr, new_pyr)

# Also fix mobile tier widths to be wider so text doesn't get cut
old_mobile_pyr = '''.pyr-tier[data-t="5"]{width:40%}.pyr-tier[data-t="4"]{width:52%}
  .pyr-tier[data-t="3"]{width:65%}.pyr-tier[data-t="2"]{width:80%}
  .pyr-tier[data-t="1"]{width:96%}'''
new_mobile_pyr = '''.pyr-tier[data-t="5"]{width:55%}.pyr-tier[data-t="4"]{width:65%}
  .pyr-tier[data-t="3"]{width:76%}.pyr-tier[data-t="2"]{width:88%}
  .pyr-tier[data-t="1"]{width:100%}'''
html = html.replace(old_mobile_pyr, new_mobile_pyr)

# Allow tier name to wrap on very small screens instead of cutting off
old_tname = '.pyr-tier .tname{font:600 14px/1.2 var(--fd);flex:1;white-space:nowrap}'
new_tname = '.pyr-tier .tname{font:600 14px/1.2 var(--fd);flex:1;min-width:0}'
html = html.replace(old_tname, new_tname)

# Also make price not force nowrap on tiny screens
old_tprice = '.pyr-tier .tprice{font:400 12px/1 var(--fb);color:var(--fg2);white-space:nowrap}'
new_tprice = '.pyr-tier .tprice{font:400 12px/1 var(--fb);color:var(--fg2)}'
html = html.replace(old_tprice, new_tprice)

with open(HTML, "w") as f:
    f.write(html)

print(f"\nDone! File size: {len(html):,} bytes")
print("Added country+flag and distribution to all brands")
print("Fixed pyramid text cutoff")
