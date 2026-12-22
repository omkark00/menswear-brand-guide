#!/usr/bin/env python3
"""
Extract brand data from the HTML file into a standalone JSON file.
This makes the data accessible to any tool or framework.
"""
import re
import json

HTML_PATH = "../src/index.html"
OUTPUT_PATH = "../data/brands.json"

with open(HTML_PATH, "r") as f:
    html = f.read()

# Find the brand array
start = html.index("const B=[")
pos = html.index("[", start)
depth = 0
for i in range(pos, len(html)):
    if html[i] == "[": depth += 1
    elif html[i] == "]":
        depth -= 1
        if depth == 0:
            end = i + 1
            break

data_str = html[pos:end]

# Strip JS comments and trailing commas
data_str = re.sub(r"//[^\n]*", "", data_str)
# Remove trailing commas before ] (invalid JSON but valid JS)
data_str = re.sub(r",\s*\]", "]", data_str)
# Remove double commas (empty entries)
data_str = re.sub(r",\s*,", ",", data_str)
# Remove empty lines
data_str = re.sub(r"\n\s*\n", "\n", data_str)

# Parse as JSON
raw = json.loads(data_str)

# Convert to structured objects
brands = []
for entry in raw:
    brand = {
        "name": entry[0],
        "tier": entry[1],
        "category": entry[2],
        "description": entry[3],
        "knownFor": entry[4] if len(entry) > 4 else "",
        "pointsOfParity": entry[5] if len(entry) > 5 else "",
        "pointsOfDifferentiation": entry[6] if len(entry) > 6 else "",
        "targetAudience": entry[7] if len(entry) > 7 else "",
        "isStarPick": bool(entry[8]) if len(entry) > 8 else False,
        "country": entry[9] if len(entry) > 9 else "",
        "distribution": entry[10] if len(entry) > 10 else "",
    }
    brands.append(brand)

# Category mapping
categories = {
    "m": "Minimalist",
    "h": "Heritage & Prep",
    "s": "Street & Tech",
    "t": "Tailored",
    "a": "Athletic",
    "g": "General",
}

# Tier mapping
tiers = {
    1: {"name": "Mass Market / Fast Fashion", "priceRange": "$15–$60"},
    2: {"name": "Solid Everyday Brands", "priceRange": "$40–$120"},
    3: {"name": "Contemporary / Elevated", "priceRange": "$100–$400"},
    4: {"name": "Premium Contemporary", "priceRange": "$250–$800"},
    5: {"name": "Designer / Luxury", "priceRange": "$500–$2,000+"},
}

output = {
    "meta": {
        "totalBrands": len(brands),
        "lastUpdated": "2026-12-22",
        "version": "V12",
        "author": "Built for Omkar Kshirsagar",
        "description": "Comprehensive men's apparel brand guide with honest descriptions, Kevin Keller's brand positioning framework, country of origin, and distribution channels.",
    },
    "categories": categories,
    "tiers": tiers,
    "brands": brands,
}

with open(OUTPUT_PATH, "w") as f:
    json.dump(output, f, indent=2, ensure_ascii=False)

print(f"Extracted {len(brands)} brands to {OUTPUT_PATH}")

# Print tier distribution
for t in range(1, 6):
    count = sum(1 for b in brands if b["tier"] == t)
    print(f"  Tier {t}: {count} brands")
