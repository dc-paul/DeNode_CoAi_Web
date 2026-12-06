#!/usr/bin/env python3
"""Huisstijlfix 1 (6/12/2026): G.AN.D.A., NL-tijden, EN 24u, curator, prijzen. Alleen zichtbare tekst + alt/title/content/data-cap."""
import re, sys, os, json, collections
ROOT = sys.argv[1]; LOG = collections.defaultdict(list)
ATTRS = re.compile(r'(\s(?:alt|title|content|data-cap|aria-label)=")([^"]*)(")')

def ganda(t):  return re.sub(r'\b(?:Ganda|GANDA)\b(?!-)', 'G.AN.D.A.', t)  # niet in ganda-visuals e.d. (lowercase)
def nl_tijd(t):
    t = re.sub(r'(?<![\d:.])(\d{1,2})u(\d{2})\b', r'\1:\2u', t)
    t = re.sub(r'(?<![\d:.])(\d{1,2})\.(\d{2}) u\b', r'\1:\2u', t)
    if HHUMM: t = re.sub(r'\b(om|vanaf|tot) (\d{1,2})u(?![\w:])', r'\1 \2:00u', t)  # alleen in de bestanden met 19u30-notatie
    # kaal uur alleen als partner in een bereik met minuten: "14u – 17:30u", "19:30u – 21u"
    t = re.sub(r'(?<![\d:./])(\d{1,2})u(\s?(?:–|-|tot)\s?)(?=\d{1,2}:\d{2}u)', r'\1:00u\2', t)
    t = re.sub(r'(\d{1,2}:\d{2}u\s?(?:–|-|tot)\s?)(\d{1,2})u(?![\w:])', r'\1\2:00u', t)
    return t
def en_tijd(t):
    t = re.sub(r'(?<![\d:.])(\d{1,2})u(\d{2})\b', r'\1:\2', t)
    def h24(h, m, mer):
        h = int(h); mer = mer.lower().replace('.', '')
        if mer == 'am': h = 0 if h == 12 else h
        else: h = 12 if h == 12 else h + 12
        return f'{h:02d}:{m or "00"}' if h < 10 else f'{h}:{m or "00"}'
    # bereik met één am/pm achteraan: "6 – 9 pm", "6 to 9 pm", "7.30–9.30 pm", "11 – 1 pm"
    def rng(m):
        h1, m1, sep, h2, m2, mer = m.groups()
        if int(h1) > 12: return m.group(0)
        mer1 = mer
        if mer.lower().startswith('p') and int(h1) > int(h2) and int(h1) != 12: mer1 = 'am'
        return h24(h1, m1, mer1) + sep + h24(h2, m2, mer)
    t = re.sub(r'(?<![\d:.,/])\b(\d{1,2})(?:[:.](\d{2}))?(\s?(?:–|-|to|till|until)\s?)(\d{1,2})(?:[:.](\d{2}))?\s?(am|pm|AM|PM|a\.m\.|p\.m\.)(?![\w])', rng, t)
    t = re.sub(r'(?<![\d:./])\b(\d{1,2})(?:[:.](\d{2}))?\s?(am|pm|AM|PM|a\.m\.|p\.m\.)(?![\w])', lambda m: h24(*m.groups()), t)
    return t
def curator(t, lang):
    return t.replace('Over de Curator', 'Over de curator') if lang == 'nl' else t.replace('About the Curator', 'About the curator')

BTW = {'nl': '(btw incl.)', 'fr': '(TVA incl.)', 'en': '(VAT incl.)'}
VERZ = re.compile(r'(opsturen|verzend|verzending|shipping|shipped|expédi|envoi|frais|binnen België|in België|within Belgium|en Belgique|buitenland|abroad|étranger|A3-verpakking|one A3 package|un seul colis|A4 only|Enkel A4|A4 uniquement|sturen we het op|have it sent|send it)', re.I)
NIET_SHOP = re.compile(r'(Registration required|Inschrijven verplicht|Inscription obligatoire|presentatievergoeding|presentation fee|frais de présentation|deelname|participation|Reeks|losse sessie|series|single session|séance|série|session|workshop|atelier)', re.I)
def prijzen(t, lang):
    btw = BTW[lang]
    # bestaand label "€ 29 (btw inbegrepen)" -> "29 EUR (btw incl.)"
    t = re.sub(r'€\s?(\d[\d.,]*)\s?\((?:btw inbegrepen|incl\. btw|VAT included|incl\. VAT|TVA incluse|TVA comprise|TVA incl\.)\)', lambda m: f'{m.group(1)} EUR {btw}', t)
    def one(m):
        n = m.group(1); voor = t[max(0, m.start()-60):m.start()]; na = t[m.end():m.end()+40]
        if re.match(r'\s?(EUR|\()', na) and 'incl' in na[:20]: return m.group(0)
        if voor.endswith('('):                                  # "(€ 39)" / "(€ 46, frais inclus)": verkoopprijs, geen dubbele haakjes
            return f'{n} EUR, {btw[1:-1]}'
        if re.match(r'^\s*(verzending|shipping|de frais d|frais d)', na, re.I) or re.search(r'\+\s?$', voor):
            return f'{n} EUR'                                  # verzendkost
        if re.search(r'^\s*(afgehaald|opgestuurd|collected|shipped|à retirer|expédié)', na, re.I):
            return f'{n} EUR {btw}'                            # verkoopprijs (afhalen/opsturen)
        if VERZ.search(voor[-45:]) or re.match(r'^\s*(in België|binnen België|within Belgium|en Belgique|naar het buitenland|abroad|à l)', na, re.I):
            return f'{n} EUR'                                  # verzendkost in een zin
        if NIET_SHOP.search(voor) or NIET_SHOP.search(na[:30]):
            return f'{n} EUR'                                  # deelname-/presentatieprijs, geen webshop
        return f'{n} EUR {btw}'
    out, last = [], 0
    for m in re.finditer(r'€\s?(\d+(?:[.,]\d+)?)(?![\d])', t):
        out.append(t[last:m.start()]); out.append(one(m)); last = m.end()
    out.append(t[last:]); t = ''.join(out)
    # "A4 kost 120 EUR (btw incl.), A3 180 EUR (btw incl.), btw inbegrepen." -> dubbele btw-vermelding weg
    t = re.sub(r', (btw inbegrepen|VAT included|TVA comprise|TVA incluse)\.', '.', t) if btw in t else t
    return t

def fix_tekst(t, lang, rel):
    o = t
    t = ganda(t)
    if lang == 'nl': t = nl_tijd(t)
    if lang == 'en': t = en_tijd(t)
    t = curator(t, lang)
    t = prijzen(t, lang)
    return t

def fix_html(s, lang, rel):
    parts = re.split(r'(<script[\s\S]*?</script>|<style[\s\S]*?</style>|<[^>]+>)', s)
    for i, p in enumerate(parts):
        if not p: continue
        if p.startswith('<script') or p.startswith('<style'): continue
        if p.startswith('<'):
            parts[i] = ATTRS.sub(lambda m: m.group(1) + fix_tekst(m.group(2), lang, rel) + m.group(3), p)
        else:
            parts[i] = fix_tekst(p, lang, rel)
    return ''.join(parts)

changed = []; HHUMM = False
for lang in ('nl', 'fr', 'en'):
    for dp, dn, fn in os.walk(os.path.join(ROOT, lang)):
        for f in fn:
            if not f.endswith(('.html', '.json')): continue
            p = os.path.join(dp, f); rel = os.path.relpath(p, ROOT)
            s = open(p, encoding='utf-8').read()
            HHUMM = f.endswith('.html') and bool(re.search(r'(?<![\d:.])\d{1,2}u\d{2}\b', re.sub(r'<[^>]+>', ' ', s)))
            n = fix_html(s, lang, rel) if f.endswith('.html') else fix_tekst(s, lang, rel)
            if n != s:
                open(p, 'w', encoding='utf-8').write(n); changed.append(rel)
print(len(changed), 'bestanden gewijzigd'); print('\n'.join(changed))
