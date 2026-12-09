"""Gemeinsame HTML-Bausteine nach CI v1.3 (Kopfzeile, Linien-Icons, Head-Ergänzungen)."""

# Linien-Icons (Feather, MIT-Lizenz), 2 px Strich, Farbe über CSS (Seetiefe)
ICONS = {
    'telefon': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    'kalender': '<rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>',
    'haus': '<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
    'schild': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11 14 15 10"/>',
    'auszeichnung': '<circle cx="12" cy="8" r="7"/><polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"/>',
    'post': '<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>',
    'ort': '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
    'raster': '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/>',
    'suche': '<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>',
    'auto': '<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/>',
    'flugzeug': '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
    'sonne': '<circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/>',
    'welle': '<path d="M2 6c.6.5 1.2 1 2.5 1C7 7 7 5 9.5 5c2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/><path d="M2 12c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/><path d="M2 18c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/>',
    'herz': '<path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/>',
    'besteck': '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/>',
    'haken': '<polyline points="20 6 9 17 4 12"/>',
}


def icon(name):
    return f'<svg class="ci-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'


# alte, gefüllte Icons -> Linien-Icons (für die Nachbearbeitung aller Seiten)
ALT_ICONS = {
    'M6.6 10.8a15.1 15.1': 'telefon',
    'M19 4h-1V2h-2v2H8V2': 'kalender',
    'M12 3 2 12h3v8h6v-6h2v6h6v-8h3L12 3z': 'haus',
    'M12 1 3 5v6c0 5.6': 'schild',
    'M12 2 9.2 8.6 2 9.2': 'auszeichnung',
    'M20 4H4a2 2 0 0 0-2 2v12': 'post',
    'M12 2a7 7 0 0 0-7 7c0 5.2': 'ort',
    'M4 4h7v7H4zm9 0h7v7h-7z': 'raster',
    'M10 2a8 8 0 0 1 6.3 12.9': 'suche',
}


def kopfzeile(r, aktiv=None):
    """Infoleiste + Kopfzeile. r = relativer Pfad zur Wurzel ('' / '../' / '../../')."""
    def li(href, text):
        cur = ' aria-current="page"' if aktiv == text else ''
        return f'<li><a href="{r}{href}"{cur}>{text}</a></li>'
    return f'''<!-- Infoleiste: Telefon und Schriftgröße -->
<div class="topbar">
  <div class="wrap topbar__inner">
    <span>Information, Beratung &amp; Buchung: <span class="topbar__hours">Mo.–Fr. 9–18 Uhr · Sa. 10–15 Uhr</span></span>
    <span class="topbar__right">
      <a href="tel:+493048490070">{icon('telefon')} 030 48 49 00 70</a>
      <span class="schrift-umschalter" role="group" aria-label="Schriftgröße">
        <span class="schrift-umschalter__label">Schriftgröße</span>
        <button type="button" data-stufe="1" aria-pressed="true" aria-label="Normale Schrift">A</button>
        <button type="button" data-stufe="2" aria-pressed="false" aria-label="Große Schrift">A+</button>
        <button type="button" data-stufe="3" aria-pressed="false" aria-label="Sehr große Schrift">A++</button>
      </span>
    </span>
  </div>
</div>

<!-- Kopfzeile -->
<header class="header" id="kopf">
  <div class="wrap header__inner">
    <a class="logo" href="{r or './'}" aria-label="Bernstein Touristik – Startseite">
      <img src="{r}img/logo/Logo_farbe-480.webp" alt="Bernstein Touristik" width="480" height="270">
    </a>

    <button class="nav-toggle" aria-expanded="false" aria-controls="hauptnav">
      <span class="nav-toggle__striche" aria-hidden="true"><span></span><span></span><span></span></span>
      <span class="nav-toggle__text">Menü</span>
    </button>

    <nav class="nav" id="hauptnav" aria-label="Hauptmenü">
      <ul>
        {li('', 'Startseite')}
        {li('orte/', 'Orte')}
        {li('hotels/', 'Hotels')}
        {li('karte/', 'Hotelkarte')}
        {li('bernstein-katalog/', 'Katalog')}
        {li('kontakt/', 'Kontakt')}
      </ul>
    </nav>
  </div>
</header>
'''


HEAD_ZUSATZ = '''<script>try{var s=localStorage.getItem('bt-schrift');if(s)document.documentElement.setAttribute('data-schrift',s)}catch(e){}</script>'''


# Emojis -> Linien-Icons (CI: Linien-Icons in Seetiefe statt bunter Symbole)
EMOJI_ICONS = {
    '<h3>🚗 ': ('<h3 class="mit-icon">', 'auto'),
    '<h3>✈️ ': ('<h3 class="mit-icon">', 'flugzeug'),
    '<span class="hl-icon">🌊</span>': ('<span class="hl-icon">', 'sonne'),
    '<span class="hl-icon">🏊</span>': ('<span class="hl-icon">', 'welle'),
    '<span class="hl-icon">💆</span>': ('<span class="hl-icon">', 'herz'),
    '<span class="hl-icon">🍽️</span>': ('<span class="hl-icon">', 'besteck'),
    '<div class="thanks__icon" aria-hidden="true">✓</div>': ('<div class="thanks__icon" aria-hidden="true">', 'haken'),
}


def emojis_ersetzen(s):
    for alt, (anfang, name) in EMOJI_ICONS.items():
        if alt.endswith('</span>') or alt.endswith('</div>'):
            ende = '</span>' if alt.endswith('</span>') else '</div>'
            s = s.replace(alt, anfang + icon(name) + ende)
        else:
            s = s.replace(alt, anfang + icon(name) + ' ')
    return s
