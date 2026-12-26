#!/usr/bin/env python3
"""
Generate inline SVG data URIs for all 34 country flags and embed them
directly in prism.html, replacing the Twemoji CDN approach.
Works everywhere: artifacts, GitHub Pages, any device.
"""
import json, re, base64

W, H = 36, 27  # 4:3 aspect ratio

def svg(inner, vb=None):
    vb = vb or f"0 0 {W} {H}"
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{inner}</svg>'

def rect(x,y,w,h,fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'

def circ(cx,cy,r,fill):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>'

def h_tri(c1,c2,c3):
    """Horizontal tricolor"""
    return svg(rect(0,0,W,9,c1)+rect(0,9,W,9,c2)+rect(0,18,W,9,c3))

def v_tri(c1,c2,c3):
    """Vertical tricolor"""
    return svg(rect(0,0,12,H,c1)+rect(12,0,12,H,c2)+rect(24,0,12,H,c3))

def scandi(bg,cross,border=None):
    """Scandinavian cross flag"""
    s = rect(0,0,W,H,bg)
    if border:
        s += rect(10,0,6,H,border) + rect(0,8.5,W,10,border)
    s += rect(12,0,2,H,cross) + rect(0,10.5,W,6,cross)
    if not border:
        s += rect(12,0,2,H,cross) + rect(0,10.5,W,6,cross)
    return svg(s)

FLAGS = {}

# AT - Austria 🇦🇹 Red-White-Red
FLAGS['AT'] = h_tri('#ED2939','#FFF','#ED2939')

# AU - Australia 🇦🇺 Blue + simplified stars
FLAGS['AU'] = svg(
    rect(0,0,W,H,'#00008B') +
    # Union Jack simplified (small)
    rect(0,0,16,13,'#00247D') +
    '<path d="M0,0L16,13M16,0L0,13" stroke="#FFF" stroke-width="2.5"/>' +
    '<path d="M0,0L16,13M16,0L0,13" stroke="#CF142B" stroke-width="1.2"/>' +
    rect(6.5,0,3,13,'#FFF') + rect(0,5,16,3,'#FFF') +
    rect(7,0,2,13,'#CF142B') + rect(0,5.5,16,2,'#CF142B') +
    # Commonwealth star
    '<polygon points="9,18 10,21 13,21 10.5,23 11.5,26 9,24 6.5,26 7.5,23 5,21 8,21" fill="#FFF"/>' +
    # Southern Cross (simplified dots)
    circ(27,8,1.3,'#FFF') + circ(30,13,1.3,'#FFF') + circ(27,19,1.3,'#FFF') + circ(24,14,1.3,'#FFF') + circ(28.5,16,0.8,'#FFF')
)

# BE - Belgium 🇧🇪 Black-Yellow-Red vertical
FLAGS['BE'] = v_tri('#000','#FAE042','#ED2939')

# BR - Brazil 🇧🇷 Green + yellow diamond + blue circle
FLAGS['BR'] = svg(
    rect(0,0,W,H,'#009B3A') +
    '<polygon points="18,2.5 34,13.5 18,24.5 2,13.5" fill="#FEDF00"/>' +
    circ(18,13.5,6.5,'#002776') +
    '<path d="M11.5,13.5 Q18,9 24.5,13.5" stroke="#FFF" fill="none" stroke-width="1.2"/>'
)

# CA - Canada 🇨🇦 Red-White-Red with maple leaf
FLAGS['CA'] = svg(
    rect(0,0,9,H,'#FF0000') + rect(9,0,18,H,'#FFF') + rect(27,0,9,H,'#FF0000') +
    # Simplified maple leaf
    '<path d="M18,5 L19.5,10 L23,9 L21,13 L24,14 L20,16 L21,21 L18,19 L15,21 L16,16 L12,14 L15,13 L13,9 L16.5,10 Z" fill="#FF0000"/>'
)

# CH - Switzerland 🇨🇭 Red + white cross
FLAGS['CH'] = svg(
    rect(0,0,W,H,'#DA291C') +
    rect(14,7,8,13,'#FFF') + rect(10,10.5,16,6,'#FFF'),
    f"0 0 {W} {H}"
)

# CN - China 🇨🇳 Red + yellow stars
FLAGS['CN'] = svg(
    rect(0,0,W,H,'#DE2910') +
    '<polygon points="7,4 8.2,7.5 5,5.5 9,5.5 5.8,7.5" fill="#FFDE00"/>' +
    circ(13,3,0.8,'#FFDE00') + circ(15,5,0.8,'#FFDE00') +
    circ(15,8,0.8,'#FFDE00') + circ(13,10,0.8,'#FFDE00')
)

# CO - Colombia 🇨🇴 Yellow(big)-Blue-Red
FLAGS['CO'] = svg(
    rect(0,0,W,H*0.5,'#FCD116') + rect(0,H*0.5,W,H*0.25,'#003893') + rect(0,H*0.75,W,H*0.25,'#CE1126')
)

# DE - Germany 🇩🇪 Black-Red-Gold
FLAGS['DE'] = h_tri('#000','#DD0000','#FFCC00')

# DK - Denmark 🇩🇰 Red + white Scandinavian cross
FLAGS['DK'] = svg(
    rect(0,0,W,H,'#C60C30') +
    rect(10,0,4,H,'#FFF') + rect(0,9.5,W,8,'#FFF')
)

# ES - Spain 🇪🇸 Red-Yellow(big)-Red
FLAGS['ES'] = svg(
    rect(0,0,W,6.75,'#AA151B') + rect(0,6.75,W,13.5,'#F1BF00') + rect(0,20.25,W,6.75,'#AA151B')
)

# FO - Faroe Islands 🇫🇴 White + blue-bordered red cross
FLAGS['FO'] = svg(
    rect(0,0,W,H,'#FFF') +
    rect(9,0,8,H,'#005EB8') + rect(0,7.5,W,12,'#005EB8') +
    rect(11,0,4,H,'#EF3340') + rect(0,9.5,W,8,'#EF3340')
)

# FR - France 🇫🇷 Blue-White-Red vertical
FLAGS['FR'] = v_tri('#002395','#FFF','#ED2939')

# GB - Great Britain 🇬🇧 Union Jack
FLAGS['GB'] = svg(
    rect(0,0,W,H,'#012169') +
    '<path d="M0,0L36,27M36,0L0,27" stroke="#FFF" stroke-width="5"/>' +
    '<path d="M0,0L36,27" stroke="#C8102E" stroke-width="1.5" stroke-dasharray="0,2,18,100"/>' +
    '<path d="M36,0L0,27" stroke="#C8102E" stroke-width="1.5" stroke-dasharray="0,2,18,100"/>' +
    '<path d="M18,0V27M0,13.5H36" stroke="#FFF" stroke-width="6"/>' +
    '<path d="M18,0V27M0,13.5H36" stroke="#C8102E" stroke-width="3"/>'
)

# GG - Guernsey 🇬🇬 White + red cross with gold cross inset
FLAGS['GG'] = svg(
    rect(0,0,W,H,'#FFF') +
    rect(14,0,8,H,'#E8112D') + rect(0,9.5,W,8,'#E8112D') +
    rect(16,2,4,23,'#F9DD16') + rect(4,11.5,28,4,'#F9DD16')
)

# GR - Greece 🇬🇷 Blue + white stripes + cross canton
s = rect(0,0,W,H,'#FFF')
for i in range(5):
    s += rect(0,i*6,W,3,'#004C98') if i < 4 else rect(0,24,W,3,'#004C98')
s += rect(0,0,15,15,'#004C98') + rect(6,0,3,15,'#FFF') + rect(0,6,15,3,'#FFF')
FLAGS['GR'] = svg(s)

# IE - Ireland 🇮🇪 Green-White-Orange vertical
FLAGS['IE'] = v_tri('#169B62','#FFF','#FF883E')

# IL - Israel 🇮🇱 White + blue stripes + Star of David
FLAGS['IL'] = svg(
    rect(0,0,W,H,'#FFF') +
    rect(0,3,W,3.5,'#0038B8') + rect(0,20.5,W,3.5,'#0038B8') +
    # Star of David (two overlapping triangles)
    '<polygon points="18,8 22,16 14,16" fill="none" stroke="#0038B8" stroke-width="1.2"/>' +
    '<polygon points="18,19 14,11 22,11" fill="none" stroke="#0038B8" stroke-width="1.2"/>'
)

# IN - India 🇮🇳 Saffron-White-Green + blue wheel
FLAGS['IN'] = svg(
    rect(0,0,W,9,'#FF9933') + rect(0,9,W,9,'#FFF') + rect(0,18,W,9,'#138808') +
    circ(18,13.5,3.5,'none') +
    '<circle cx="18" cy="13.5" r="3.5" fill="none" stroke="#000080" stroke-width="0.8"/>' +
    circ(18,13.5,0.6,'#000080')
)

# IS - Iceland 🇮🇸 Blue + red-bordered white cross
FLAGS['IS'] = svg(
    rect(0,0,W,H,'#003897') +
    rect(9,0,8,H,'#FFF') + rect(0,7.5,W,12,'#FFF') +
    rect(11,0,4,H,'#D72828') + rect(0,9.5,W,8,'#D72828')
)

# IT - Italy 🇮🇹 Green-White-Red vertical
FLAGS['IT'] = v_tri('#008C45','#FFF','#CD212A')

# JE - Jersey 🇯🇪 White + red diagonal cross + shield (simplified)
FLAGS['JE'] = svg(
    rect(0,0,W,H,'#FFF') +
    '<path d="M0,0L36,27M36,0L0,27" stroke="#E8112D" stroke-width="3.5"/>' +
    circ(18,8,3.5,'#E8112D') +
    '<polygon points="18,2 19.2,5.5 18,4.8 16.8,5.5" fill="#FFD700"/>'
)

# JP - Japan 🇯🇵 White + red circle
FLAGS['JP'] = svg(
    rect(0,0,W,H,'#FFF') +
    circ(18,13.5,7,'#BC002D')
)

# KR - South Korea 🇰🇷 White + yin-yang circle (simplified)
FLAGS['KR'] = svg(
    rect(0,0,W,H,'#FFF') +
    '<path d="M18,7 A6.5,6.5 0 0,1 18,20 A3.25,3.25 0 0,1 18,13.5 A3.25,3.25 0 0,0 18,7Z" fill="#C60C30"/>' +
    '<path d="M18,20 A6.5,6.5 0 0,1 18,7 A3.25,3.25 0 0,1 18,13.5 A3.25,3.25 0 0,0 18,20Z" fill="#003478"/>' +
    # Trigrams simplified as lines
    '<g stroke="#000" stroke-width="0.8">' +
    '<line x1="6" y1="6" x2="10" y2="4"/><line x1="6" y1="8" x2="10" y2="6"/>' +
    '<line x1="26" y1="21" x2="30" y2="23"/><line x1="26" y1="23" x2="30" y2="25"/>' +
    '<line x1="26" y1="4" x2="30" y2="6"/><line x1="26" y1="6" x2="30" y2="8"/>' +
    '<line x1="6" y1="21" x2="10" y2="23"/><line x1="6" y1="23" x2="10" y2="25"/>' +
    '</g>'
)

# MA - Morocco 🇲🇦 Red + green pentagram
FLAGS['MA'] = svg(
    rect(0,0,W,H,'#C1272D') +
    '<polygon points="18,7 19.5,12 25,12 20.5,15.5 22,21 18,17.5 14,21 15.5,15.5 11,12 16.5,12" fill="none" stroke="#006233" stroke-width="1.5"/>'
)

# MN - Mongolia 🇲🇳 Red-Blue-Red vertical + soyombo (simplified)
FLAGS['MN'] = svg(
    rect(0,0,12,H,'#C4272F') + rect(12,0,12,H,'#015197') + rect(24,0,12,H,'#C4272F') +
    # Simplified soyombo
    circ(6,8,1.5,'#F9CF02') +
    rect(4.5,10,3,4,'#F9CF02') +
    '<polygon points="6,15 4,19 8,19" fill="#F9CF02"/>'
)

# NL - Netherlands 🇳🇱 Red-White-Blue
FLAGS['NL'] = h_tri('#AE1C28','#FFF','#21468B')

# NO - Norway 🇳🇴 Red + blue-bordered white cross
FLAGS['NO'] = svg(
    rect(0,0,W,H,'#EF2B2D') +
    rect(10,0,6,H,'#FFF') + rect(0,8.5,W,10,'#FFF') +
    rect(11.5,0,3,H,'#002868') + rect(0,10,W,7,'#002868')
)

# NZ - New Zealand 🇳🇿 Blue + Union Jack canton + red stars
FLAGS['NZ'] = svg(
    rect(0,0,W,H,'#00247D') +
    # Union Jack canton (small)
    rect(0,0,16,13,'#00247D') +
    '<path d="M0,0L16,13M16,0L0,13" stroke="#FFF" stroke-width="2.5"/>' +
    '<path d="M0,0L16,13M16,0L0,13" stroke="#CF142B" stroke-width="1.2"/>' +
    rect(6.5,0,3,13,'#FFF') + rect(0,5,16,3,'#FFF') +
    rect(7,0,2,13,'#CF142B') + rect(0,5.5,16,2,'#CF142B') +
    # Southern Cross (4 red stars with white border)
    circ(27,8,1.5,'#FFF') + circ(27,8,1,'#CC142B') +
    circ(31,12,1.5,'#FFF') + circ(31,12,1,'#CC142B') +
    circ(28,18,1.5,'#FFF') + circ(28,18,1,'#CC142B') +
    circ(25,14,1.5,'#FFF') + circ(25,14,1,'#CC142B')
)

# OM - Oman 🇴🇲 White-Red-Green + red bar on left
FLAGS['OM'] = svg(
    rect(0,0,W,9,'#FFF') + rect(0,9,W,9,'#DB161B') + rect(0,18,W,9,'#008000') +
    rect(0,0,9,H,'#DB161B') +
    # Simplified emblem
    '<path d="M4.5,8 L2,12 L4.5,11 L7,12Z" fill="#FFF" stroke="#FFF" stroke-width="0.3"/>'
)

# SE - Sweden 🇸🇪 Blue + yellow cross
FLAGS['SE'] = svg(
    rect(0,0,W,H,'#006AA7') +
    rect(10,0,5,H,'#FECC00') + rect(0,9,W,9,'#FECC00')
)

# TR - Turkey 🇹🇷 Red + white crescent and star
FLAGS['TR'] = svg(
    rect(0,0,W,H,'#E30A17') +
    circ(15,13.5,6,'#FFF') +
    circ(17,13.5,5,'#E30A17') +
    '<polygon points="23,13.5 21,11.5 21.5,14 19.5,12.5 22,13 20,14.5 22.5,14" fill="#FFF"/>'
)

# US - United States 🇺🇸 Stars and stripes
stripes = ''
for i in range(13):
    stripes += rect(0, i*(H/13), W, H/13, '#B22234' if i%2==0 else '#FFF')
stripes += rect(0,0,15,14.5,'#3C3B6E')
# Simplified stars (dots)
for row in range(4):
    for col in range(3):
        stripes += circ(2.5+col*4.5, 2+row*3.3, 0.8, '#FFF')
for row in range(3):
    for col in range(2):
        stripes += circ(4.75+col*4.5, 3.6+row*3.3, 0.8, '#FFF')
FLAGS['US'] = svg(stripes)

# VE - Venezuela 🇻🇪 Yellow-Blue-Red + stars
FLAGS['VE'] = svg(
    rect(0,0,W,9,'#FCE300') + rect(0,9,W,9,'#003DA5') + rect(0,18,W,9,'#EF3340') +
    # Arc of stars
    circ(12,12,0.7,'#FFF') + circ(14.5,11.2,0.7,'#FFF') + circ(17,10.8,0.7,'#FFF') +
    circ(19.5,10.8,0.7,'#FFF') + circ(22,11.2,0.7,'#FFF') + circ(24.5,12,0.7,'#FFF') +
    circ(18,11.5,0.7,'#FFF')  # 8th star
)

# Build data URI mapping keyed by emoji codepoints
def flag_emoji_to_codepoints(cc):
    """Country code like 'US' -> codepoint string like '1f1fa-1f1f8'"""
    return '-'.join(f'{0x1F1E6 + ord(c) - 65:x}' for c in cc)

# Build JS object
js_map = {}
for cc, svg_str in FLAGS.items():
    cps = flag_emoji_to_codepoints(cc)
    encoded = base64.b64encode(svg_str.encode()).decode()
    js_map[cps] = f'data:image/svg+xml;base64,{encoded}'

print(f"Generated {len(js_map)} inline flag SVGs")

# Now modify prism.html
html = open('prism.html').read()

# 1. Remove old Twemoji CDN script tag
html = re.sub(r'<script\s+src="[^"]*twemoji[^"]*"[^>]*>\s*</script>\s*', '', html)
print("Removed Twemoji CDN script")

# 2. Build the inline flag map as a JS variable
flag_js_lines = ['var INLINE_FLAGS = {']
for cps, uri in sorted(js_map.items()):
    flag_js_lines.append(f'  "{cps}":"{uri}",')
flag_js_lines.append('};')
flag_js = '\n'.join(flag_js_lines)

# 3. Replace the flagsHTML function to use inline SVGs
# Find the existing flagsHTML function
old_flags_fn = re.search(r'function flagsHTML\(.*?\n\}', html, re.DOTALL)
if old_flags_fn:
    new_flags_fn = '''function flagsHTML(c){
  if(!c) return "";
  var out = "";
  var chars = Array.from(c);
  for(var i=0;i<chars.length-1;i++){
    var cp0 = chars[i].codePointAt(0);
    var cp1 = chars[i+1].codePointAt(0);
    if(cp0>=0x1F1E6 && cp0<=0x1F1FF && cp1>=0x1F1E6 && cp1<=0x1F1FF){
      var key = cp0.toString(16)+"-"+cp1.toString(16);
      var uri = INLINE_FLAGS[key];
      if(uri){
        out += '<img src="'+uri+'" alt="" style="height:1em;width:1.33em;vertical-align:-0.1em;display:inline-block;border-radius:2px;"> ';
      }
      i++;
    }
  }
  return out;
}'''
    html = html[:old_flags_fn.start()] + new_flags_fn + html[old_flags_fn.end():]
    print("Replaced flagsHTML function")

# 4. Insert the INLINE_FLAGS map right before flagsHTML
html = html.replace('function flagsHTML(c){', flag_js + '\nfunction flagsHTML(c){')
print("Inserted inline flag data")

# 5. Remove any twemoji.parse calls from the country field in showDetail
# The old code had: flagsHTML(b.country) which should still work
# But the detail panel country field also called twemoji.parse or similar
html = html.replace("if(typeof twemoji!=='undefined')twemoji.parse(document.body,{folder:'svg',ext:'.svg',base:'https://cdn.jsdelivr.net/gh/jdecked/twemoji@v15.1.0/assets/'});", "")
html = html.replace("if(typeof twemoji!=='undefined')twemoji.parse($('panel-content'),{folder:'svg',ext:'.svg',base:'https://cdn.jsdelivr.net/gh/jdecked/twemoji@v15.1.0/assets/'});", "")
# Also catch any other twemoji.parse calls
html = re.sub(r"if\s*\(\s*typeof\s+twemoji\s*!==?\s*['\"]undefined['\"]\s*\)\s*twemoji\.parse\([^)]+\)\s*;?\s*", "", html)
print("Removed twemoji.parse calls")

# 6. Also remove twemoji reference from the flag-emoji img CSS if it references twemoji
# Clean up any twemoji-specific CSS
html = re.sub(r'\.flag-emoji\s+img\.emoji\s*\{[^}]*\}\s*', '', html)
print("Cleaned up old twemoji CSS")

# Validate
if 'INLINE_FLAGS' in html:
    print("INLINE_FLAGS: present")
if 'twemoji' not in html.lower():
    print("Twemoji references: ALL REMOVED")
else:
    # Find remaining references
    for i, line in enumerate(html.split('\n')):
        if 'twemoji' in line.lower():
            print(f"  Remaining twemoji ref at line {i+1}: {line.strip()[:80]}")

open('prism.html', 'w').write(html)
print(f"\nSaved. File size: {len(html)//1024} KB")
