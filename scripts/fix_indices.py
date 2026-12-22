#!/usr/bin/env python3
"""Fix brand array indices: ensure every entry has star field at index 8."""
import re

with open("brand_cosmos.html") as f:
    html = f.read()

# Find all brand entries and check/fix them
# Pattern: entries where index 8 is a string (country) instead of a number (star)
# We need to insert ,0 before the country field for non-star brands

# Strategy: find each brand entry, check if the value before the last two
# string fields is a number or a string. If string, insert 0.

# More precise: find entries like ,"audience","🇫🇷 France","dist"]
# and change to ,"audience",0,"🇫🇷 France","dist"]
# But NOT entries like ,"audience",1,"🇫🇷 France","dist"]

# Match: a quoted string followed by ,"flag country","dist"]
# where the quoted string is the audience field (not a number like 1)
# We need to add ,0 between audience and country for non-star brands

# Find pattern: "audience text","🇽🇽 Country","distribution text"]
# This means no star field exists - insert 0

# Pattern for entries WITHOUT star: ...,"audience text","flag Country","dist"]
# Pattern for entries WITH star: ...,"audience text",1,"flag Country","dist"]

# Fix: replace ","🇽🇽 with ",0,"🇽🇽 when preceded by a quote (audience field)
# But NOT when preceded by ,1 (star field already exists)

flags = ['🇺🇸','🇬🇧','🇮🇹','🇫🇷','🇩🇪','🇯🇵','🇪🇸','🇸🇪','🇨🇦','🇳🇱','🇨🇭','🇮🇪','🇨🇳','🇩🇰','🇦🇺','🇧🇪','🇳🇿']

count_fixed = 0
count_ok = 0

for flag in flags:
    # Fix: ","flag  →  ",0,"flag  (when preceded by closing quote of audience)
    # But skip if already has ,1," or ,0," before the flag

    # Pattern: a letter/punctuation then ","flag  (audience ending then flag)
    # NOT: a digit then ,"flag

    old = '","' + flag
    # Check what comes before each occurrence
    idx = 0
    while True:
        pos = html.find(old, idx)
        if pos == -1:
            break
        # Check the char before the first quote
        # We're looking at ...X","🇫🇷...
        # If X is part of the audience string (a letter, space, punctuation), insert 0
        # If X is a digit (from ,1 or ,0), it's already fixed

        # Actually let's check: is the character 2 positions before a comma followed by a digit?
        # The pattern with star is: ,1,"🇫🇷  → chars at pos-2,pos-1 would be 1,"
        # The pattern without star is: s","🇫🇷 → chars at pos-1 would be "

        # Simpler: check if html[pos-1] is a digit
        if pos >= 1 and html[pos-1] not in '01':
            # This is a non-star entry, insert 0
            html = html[:pos] + '",0,"' + flag + html[pos+len(old):]
            count_fixed += 1
        else:
            count_ok += 1
        idx = pos + len(old) + 5  # skip past this match

print(f"Fixed {count_fixed} entries (added missing star field)")
print(f"Already OK: {count_ok} entries")

# Verify: count total entries with star field
star_entries = len(re.findall(r',1,"🇺🇸|,1,"🇬🇧|,1,"🇮🇹|,1,"🇫🇷|,1,"🇩🇪|,1,"🇯🇵|,1,"🇪🇸|,1,"🇸🇪|,1,"🇨🇦|,1,"🇳🇱|,1,"🇨🇭|,1,"🇮🇪|,1,"🇨🇳|,1,"🇩🇰|,1,"🇦🇺|,1,"🇧🇪|,1,"🇳🇿', html))
zero_entries = len(re.findall(r',0,"🇺🇸|,0,"🇬🇧|,0,"🇮🇹|,0,"🇫🇷|,0,"🇩🇪|,0,"🇯🇵|,0,"🇪🇸|,0,"🇸🇪|,0,"🇨🇦|,0,"🇳🇱|,0,"🇨🇭|,0,"🇮🇪|,0,"🇨🇳|,0,"🇩🇰|,0,"🇦🇺|,0,"🇧🇪|,0,"🇳🇿', html))
print(f"\nStar brands (,1,flag): {star_entries}")
print(f"Non-star brands (,0,flag): {zero_entries}")
print(f"Total: {star_entries + zero_entries}")

# Also verify a sample entry
zara = re.search(r'\["Zara"[^\]]*\]', html)
if zara:
    print(f"\nZara entry: ...{zara.group()[-80:]}")

uniqlo = re.search(r'\["Uniqlo"[^\]]*\]', html)
if uniqlo:
    print(f"Uniqlo entry: ...{uniqlo.group()[-80:]}")

with open("brand_cosmos.html", "w") as f:
    f.write(html)

print(f"\nFile size: {len(html):,} bytes")
