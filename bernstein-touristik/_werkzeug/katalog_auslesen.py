#!/usr/bin/env python3
"""Liest den Katalog 2027 (Markdown von Bernstein Touristik) ein.

Aufruf:  python3 katalog_auslesen.py katalog/Bernstein_Katalog_2027_ergaenzt.md
Ergebnis: katalog2027.json (Orte, Hotels mit Texten, Leistungen, Preisen, Optionen)
          katalog2027_pruefung.md (automatisch gefundene Auffälligkeiten)

Die Texte werden UNVERÄNDERT übernommen (Wunsch des Kunden). Auffälligkeiten
werden nur gemeldet, nicht korrigiert.
"""
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))

FELDER = ['Lage', 'Zimmer', 'Ausstattung', 'Verpflegung', 'Wellness und Kur']
MONATE = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August',
          'September', 'Oktober', 'November', 'Dezember']


def zahl(t):
    t = t.replace('€', '').replace('.', '').replace(' ', '').replace(',', '.').strip()
    try:
        return float(t)
    except ValueError:
        return None


def tabelle(zeilen):
    rows = []
    for z in zeilen:
        z = z.strip()
        if not z.startswith('|'):
            break
        zellen = [c.strip() for c in z.strip('|').split('|')]
        if all(re.fullmatch(r':?-+:?', c) for c in zellen if c):
            continue
        rows.append(zellen)
    return rows


def liste(zeilen):
    """Markdown-Liste mit einer Unterebene -> [{'text':…, 'unter':[…]}]"""
    out = []
    for z in zeilen:
        if re.match(r'^\s{2,}[-*] ', z) and out:
            out[-1]['unter'].append(z.strip()[2:].strip())
        elif re.match(r'^[-*] ', z):
            out.append({'text': z[2:].strip(), 'unter': []})
        elif z.strip() == '':
            continue
        else:
            break
    return out


def hotel_block(titel, zeilen, ort):
    m = re.match(r'^(\d(?: & \d)?)-Sterne\s+(.*)$', titel)
    sterne, name = (m.group(1), m.group(2).strip()) if m else ('', titel.strip())
    h = {'titel': titel, 'name': name, 'sterne': sterne, 'ort': ort, 'texte': {},
         'leistungen': [], 'preise': None, 'preis_fussnote': '', 'optionen': [], 'sonstiges': []}
    i = 0
    while i < len(zeilen):
        z = zeilen[i]
        fm = re.match(r'^\*\*(.+?):\*\*\s*(.*)$', z)
        if fm:
            feld, rest = fm.group(1).strip(), fm.group(2).strip()
            if feld in FELDER:
                h['texte'][feld] = rest
            elif feld == 'Leistungen':
                h['leistungen'] = liste(zeilen[i + 1:])
            elif feld.startswith('Termine'):
                h['preise_titel'] = feld
                j = i + 1
                while j < len(zeilen) and not zeilen[j].strip().startswith('|'):
                    j += 1
                rows = tabelle(zeilen[j:])
                h['preise'] = {'kopf': rows[0] if rows else [], 'zeilen': rows[1:]}
                k = j + len(rows) + 1
                while k < len(zeilen) and zeilen[k].strip() == '':
                    k += 1
                if k < len(zeilen) and zeilen[k].strip().startswith('*') and not zeilen[k].startswith('**'):
                    h['preis_fussnote'] = zeilen[k].strip().strip('*').strip()
            elif feld.startswith('Zusätzliche Buchungsoptionen'):
                h['optionen_titel'] = feld
                h['optionen'] = [x['text'] for x in liste(zeilen[i + 1:])]
            else:
                h['sonstiges'].append({'feld': feld, 'text': rest})
        i += 1
    return h


def auslesen(pfad):
    text = open(pfad, encoding='utf-8').read()
    teile = text.split('\n# ERGÄNZUNG')
    haupt, ergaenzung = teile[0], ('# ERGÄNZUNG' + teile[1]) if len(teile) > 1 else ''
    zeilen = haupt.split('\n')
    orte, hotels = [], []
    ort = None
    aktuell = None
    puffer = []

    def abschluss():
        if aktuell is not None:
            hotels.append(hotel_block(aktuell, puffer, ort['name'] if ort else ''))

    for z in zeilen:
        om = re.match(r'^# ([A-ZÄÖÜß][A-ZÄÖÜß \-]+?)\s*(?:\((.+)\))?\s*$', z)
        if om and not z.startswith('# Bernstein'):
            abschluss()
            aktuell, puffer = None, []
            ort = {'name': om.group(1).strip(), 'polnisch': (om.group(2) or '').strip(), 'portraet': ''}
            orte.append(ort)
            continue
        if ort and z.startswith('**Ortsporträt') and aktuell is None:
            ort['portraet'] = re.sub(r'^\*\*Ortsporträt[^*]*\*\*\s*', '', z).strip()
            continue
        hm = re.match(r'^## (.+)$', z)
        if hm and ort:
            abschluss()
            aktuell, puffer = hm.group(1).strip(), []
            continue
        if aktuell is not None:
            puffer.append(z)
    abschluss()
    return orte, hotels, ergaenzung


def pruefen(orte, hotels):
    meld = []

    def m(hotel, art, text):
        meld.append({'hotel': hotel, 'art': art, 'text': text})

    for h in hotels:
        n = f"{h['ort'].title()} – {h['titel']}"
        for f in FELDER:
            if f not in h['texte']:
                m(n, 'fehlt', f'Abschnitt „{f}“ fehlt')
        if not h['leistungen']:
            m(n, 'fehlt', 'Leistungen fehlen')
        if not h['preise'] or not h['preise']['zeilen']:
            m(n, 'fehlt', 'Preistabelle fehlt')
            continue
        if '2027' not in h.get('preise_titel', ''):
            m(n, 'preis', f"Preistitel ohne 2027: „{h.get('preise_titel')}“")
        monate = [r[0] for r in h['preise']['zeilen']]
        if [x for x in MONATE if x not in monate]:
            m(n, 'preis', 'Monate fehlen in der Preistabelle: ' + ', '.join(x for x in MONATE if x not in monate))
        standard = 'Eigenanreise 7' in ' '.join(h['preise']['kopf'])
        zu = [r[0] for r in h['preise']['zeilen'] if all(x.strip() in ('-', '–', '') for x in r[1:])]
        if zu:
            h['geschlossen'] = zu
        for r in h['preise']['zeilen']:
            if r[0] in zu:
                continue
            if len(r) < 5:
                m(n, 'preis', f'Zeile „{r[0]}“ unvollständig')
                continue
            p6, p13, p7, p14 = (zahl(x) for x in r[1:5])
            if None in (p6, p13, p7, p14):
                m(n, 'preis', f'{r[0]}: Preis nicht lesbar ({" | ".join(r[1:5])})')
                continue
            if not standard:
                continue
            if abs(p13 - (p6 + p7)) > 0.5:
                m(n, 'preis', f'{r[0]}: 13 Nächte ({r[2]}) ≠ 6 + 7 Nächte ({p6:.0f} + {p7:.0f} = {p6 + p7:.0f} €)')
            if abs(p14 - 2 * p7) > 0.5:
                m(n, 'preis', f'{r[0]}: 14 Nächte ({r[4]}) ≠ 2 × 7 Nächte ({2 * p7:.0f} €)')
            if p6 > p7:
                m(n, 'preis', f'{r[0]}: 6 Nächte ({r[1]}) teurer als 7 Nächte ({r[3]})')
            for x in r[1:5]:
                if re.search(r'\d \d{3}', x):
                    m(n, 'format', f'{r[0]}: Tausenderpunkt fehlt („{x}“)')
        # Kurpaket in Leistungen vs. Optionen
        kl = re.search(r'Kurpaket[^0-9]*(\d+)\s*€', ' '.join(x['text'] for x in h['leistungen']))
        ko = re.search(r'Kurpaket pro Woche:\s*(\d+)', ' '.join(h['optionen']))
        if kl and ko and kl.group(1) != ko.group(1):
            m(n, 'widerspruch', f'Kurpaket: Leistungen {kl.group(1)} €, Buchungsoptionen {ko.group(1)} €')
        # Textauffälligkeiten
        alles = ' '.join(h['texte'].values()) + ' ' + ' '.join(x['text'] + ' ' + ' '.join(x['unter']) for x in h['leistungen']) + ' ' + ' '.join(h['optionen'])
        for muster, beschr in [
            (r'[a-zäöü],[A-Za-zÄÖÜäöü]', 'fehlendes Leerzeichen nach Komma'),
            (r'\b(\w{3,}) \1\b', 'Wort doppelt'),
            (r'Ko/obrzeg|WELAN|Allgeine|Zimmern Rezeption|komfortable Zimmer mit|\bA‘ la\b', 'Schreibweise prüfen'),
        ]:
            for t in sorted(set(mm.group(0) for mm in re.finditer(muster, alles))):
                if beschr == 'Klammer nicht geschlossen':
                    continue
                m(n, 'text', f'{beschr}: „{t.strip() or "␣␣"}“')
        for f, t in h['texte'].items():
            if t and not t.rstrip().endswith(('.', ')', '!')):
                m(n, 'text', f'„{f}“ endet ohne Punkt: „…{t[-40:]}“')
            if t.count('(') != t.count(')'):
                m(n, 'text', f'„{f}“: Klammern nicht paarig')
    # doppelte Hotelnamen
    namen = {}
    for h in hotels:
        namen.setdefault(h['name'].lower(), []).append(h['ort'])
    for k, v in namen.items():
        if len(v) > 1:
            m(k, 'doppelt', f'Hotelname kommt {len(v)}× vor: {", ".join(v)}')
    return meld


def main():
    pfad = sys.argv[1]
    orte, hotels, ergaenzung = auslesen(pfad)
    daten = {'quelle': os.path.basename(pfad), 'orte': orte, 'hotels': hotels, 'ergaenzung_roh': ergaenzung}
    json.dump(daten, open(os.path.join(HIER, 'katalog2027.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    meld = pruefen(orte, hotels)
    with open(os.path.join(HIER, 'katalog2027_pruefung.md'), 'w', encoding='utf-8') as f:
        f.write(f'# Automatische Prüfung Katalog 2027\n\n{len(orte)} Orte, {len(hotels)} Hotels, {len(meld)} Hinweise\n\n')
        akt = None
        for x in meld:
            if x['hotel'] != akt:
                akt = x['hotel']
                f.write(f'\n## {akt}\n')
            f.write(f"- [{x['art']}] {x['text']}\n")
    print(len(orte), 'Orte,', len(hotels), 'Hotels,', len(meld), 'Hinweise')


if __name__ == '__main__':
    main()
