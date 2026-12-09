// Social-Media-Vorlagen nach CI v1.3, Kapitel 10 (Formate, Safe-Zones, Kachel-Stile)
// Aufruf: node _werkzeug/social_vorlagen.cjs <Ausgabeordner>
// Erzeugt je Vorlage ein fertiges PNG und eine Fassung mit eingezeichneten Schutzzonen ("_Hilfslinien").
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const WURZEL = path.resolve(__dirname, '..');
const datei = p => 'file://' + path.join(WURZEL, p);
const AUS = path.resolve(process.argv[2] || path.join(WURZEL, '_werkzeug', 'social_ausgabe'));
fs.mkdirSync(AUS, { recursive: true });

const CSS = `
@font-face { font-family: 'Marcellus'; src: url('${datei('fonts/marcellus-latin-400.woff2')}') format('woff2'); }
@font-face { font-family: 'Marcellus'; src: url('${datei('fonts/marcellus-latin-ext-400.woff2')}') format('woff2'); unicode-range: U+0100-024F; }
@font-face { font-family: 'Lato'; font-weight: 400; src: url('${datei('fonts/lato-latin-400.woff2')}') format('woff2'); }
@font-face { font-family: 'Lato'; font-weight: 700; src: url('${datei('fonts/lato-latin-700.woff2')}') format('woff2'); }
* { box-sizing: border-box; margin: 0; }
html, body { width: 100%; height: 100%; }
body { position: relative; overflow: hidden; font-family: 'Lato', sans-serif; color: #0a5a75; font-synthesis: none; }
.flaeche { position: absolute; inset: 0; display: flex; flex-direction: column; }
.inhalt { position: absolute; display: flex; flex-direction: column; }
h1 { font-family: 'Marcellus', serif; font-weight: 400; color: #002638; line-height: 1.15; letter-spacing: 0; }
.unter { font-size: 42px; line-height: 1.35; color: #0a5a75; }
.akzent { width: 120px; height: 6px; background: #fdc300; border-radius: 3px; }
.logo { display: block; }
.band { position: absolute; left: 0; right: 0; bottom: 0; height: 8px; background: linear-gradient(90deg, #ffed00, #fdc300, #ec6707, #e30613, #bd1d1d, #932826); }
.knopf { display: inline-flex; align-items: center; justify-content: center; background: #fdc300; color: #002638; font: 700 44px 'Lato'; letter-spacing: .04em; border-radius: 999px; padding: 26px 56px; align-self: flex-start; }
.foto { position: absolute; left: 0; right: 0; top: 0; background-size: cover; background-position: center;
  -webkit-mask: radial-gradient(120% 90px at 50% 100%, transparent 98%, #000 100%) bottom / 100% 100% no-repeat; }
/* Hilfslinien */
.sicher { position: absolute; border: 4px dashed #e30613; pointer-events: none; }
.ui { position: absolute; background: rgba(0, 38, 56, .45); }
.raster { position: absolute; background: repeating-linear-gradient(45deg, rgba(147,40,38,.28) 0 10px, transparent 10px 22px); }
.marke { position: absolute; font: 700 26px 'Lato'; color: #fff; background: #932826; padding: 6px 12px; border-radius: 6px; }
`;

const LOGO = datei('img/logo/Logo_farbe.png');
const FOTO = datei('img/orte/jershoeft.webp');
const STILE = {
  kuestenverlauf: 'linear-gradient(160deg, #f9edd5 0%, #fefcf8 50%, #eaf7fb 100%)',
  sand: 'linear-gradient(180deg, #f9edd5 0%, #fefcf8 100%)',
  wasser: 'linear-gradient(180deg, #eaf7fb 0%, #fefcf8 100%)',
};

// Schutzzonen je Format (Kapitel 10)
const ZONEN = {
  feed: { w: 1080, h: 1080, oben: 72, unten: 72, links: 150, rechts: 150, raster: 'quadrat', text: 'Feed 1:1 mit Instagram - 72 px oben/unten, 150 px seitlich (Profilraster)' },
  story: { w: 1080, h: 1920, oben: 250, unten: 250, links: 60, rechts: 60, text: 'Story 9:16 - 250 px oben/unten, 60 px seitlich' },
  reel: { w: 1080, h: 1920, oben: 380, unten: 420, links: 60, rechts: 120, raster: 'reel', text: 'Reel + YouTube Short - 380 oben, 420 unten, 60 links, 120 rechts' },
  landscape: { w: 1200, h: 630, oben: 72, unten: 72, links: 72, rechts: 72, text: 'Linkvorschau 1,91:1 - 72 px Schutzraum, Kernaussage mittig' },
};

function hilfslinien(z) {
  let h = '';
  if (z.text.startsWith('Story') || z.text.startsWith('Reel')) {
    h += `<div class="ui" style="left:0;right:0;top:0;height:${z.oben}px"></div><div class="ui" style="left:0;right:0;bottom:0;height:${z.unten}px"></div>`;
    h += `<div class="ui" style="top:${z.oben}px;bottom:${z.unten}px;right:0;width:${z.rechts}px"></div>`;
  }
  if (z.raster === 'quadrat') h += `<div class="raster" style="top:0;bottom:0;left:0;width:135px"></div><div class="raster" style="top:0;bottom:0;right:0;width:135px"></div>`;
  if (z.raster === 'reel') h += `<div class="raster" style="left:0;right:0;top:0;height:240px"></div><div class="raster" style="left:0;right:0;bottom:0;height:240px"></div>`;
  h += `<div class="sicher" style="left:${z.links}px;right:${z.rechts}px;top:${z.oben}px;bottom:${z.unten}px"></div>`;
  h += `<div class="marke" style="left:${z.links + 12}px;top:${z.oben + 12}px">Sichere Fläche</div>`;
  return h;
}

// --- Vorlagen ---------------------------------------------------------------
const VORLAGEN = [
  {
    name: 'Feed_1080x1080_Kuestenverlauf_Titel', zone: 'feed',
    html: z => `<div class="flaeche" style="background:${STILE.kuestenverlauf}"></div>
      <div class="inhalt" style="left:${z.links}px;right:${z.rechts}px;top:${z.oben}px;bottom:${z.unten}px;justify-content:space-between">
        <img class="logo" src="${LOGO}" style="width:300px" alt="">
        <div><div class="akzent" style="margin-bottom:36px"></div>
        <h1 style="font-size:78px">Ihr persönlicher Weg an die polnische Ostsee.</h1></div>
        <p class="unter">Seit 2016 persönlich beraten aus Berlin</p>
      </div><div class="band"></div>`,
  },
  {
    name: 'Feed_1080x1080_Sand-und-Licht_Angebot', zone: 'feed',
    html: z => `<div class="flaeche" style="background:${STILE.sand}"></div>
      <div class="foto" style="height:500px;background-image:url('${FOTO}')"></div>
      <div class="inhalt" style="left:${z.links}px;right:${z.rechts}px;top:500px;bottom:${z.unten}px;justify-content:space-between;padding-top:24px">
        <div><div class="akzent" style="margin-bottom:28px"></div>
        <h1 style="font-size:64px">Wir holen Sie an Ihrer Haustür ab.</h1></div>
        <p class="unter">Sonntags hin, samstags zurück</p>
      </div>
      <img class="logo" src="${LOGO}" style="position:absolute;left:${z.links}px;top:${z.oben}px;width:230px;padding:18px 22px;background:#fefcf8;border-radius:10px" alt="">
      <div class="band"></div>`,
  },
  {
    name: 'Feed_1080x1080_Wasser-und-Himmel_Kur', zone: 'feed',
    html: z => `<div class="flaeche" style="background:${STILE.wasser}"></div>
      <div class="inhalt" style="left:${z.links}px;right:${z.rechts}px;top:${z.oben}px;bottom:${z.unten}px;justify-content:space-between">
        <img class="logo" src="${LOGO}" style="width:300px" alt="">
        <div><div class="akzent" style="margin-bottom:36px"></div>
        <h1 style="font-size:74px;color:#0a5a75">Kur, Wellness und Erholung - in geprüften Häusern.</h1></div>
        <p class="unter">bernstein-touristik.de</p>
      </div><div class="band"></div>`,
  },
  {
    name: 'Story_1080x1920_Haustuerabholung', zone: 'story',
    html: z => `<div class="flaeche" style="background:${STILE.sand}"></div>
      <div class="foto" style="height:960px;background-image:url('${FOTO}')"></div>
      <img class="logo" src="${LOGO}" style="position:absolute;left:${z.links + 40}px;top:${z.oben + 20}px;width:300px;padding:22px 28px;background:#fefcf8;border-radius:10px" alt="">
      <div class="inhalt" style="left:${z.links + 40}px;right:${z.rechts + 40}px;top:980px;bottom:${z.unten}px;justify-content:space-between">
        <div><div class="akzent" style="margin-bottom:36px"></div>
        <h1 style="font-size:86px">Wir holen Sie an Ihrer Haustür ab.</h1>
        <p class="unter" style="margin-top:28px">Persönliche Beratung: 030 48 49 00 70</p></div>
        <span class="knopf">Jetzt anrufen</span>
      </div><div class="band"></div>`,
  },
  {
    name: 'Reel_1080x1920_Titelbild', zone: 'reel',
    html: z => `<div class="flaeche" style="background:${STILE.kuestenverlauf}"></div>
      <div class="foto" style="height:900px;background-image:url('${FOTO}')"></div>
      <div class="inhalt" style="left:${z.links + 30}px;right:${z.rechts + 10}px;top:930px;bottom:${z.unten}px;justify-content:space-between">
        <div><div class="akzent" style="margin-bottom:30px"></div>
        <h1 style="font-size:80px">Ihr persönlicher Weg an die polnische Ostsee.</h1></div>
        <img class="logo" src="${LOGO}" style="width:260px;align-self:center" alt="">
      </div><div class="band"></div>`,
  },
  {
    name: 'Linkvorschau_1200x630', zone: 'landscape', ziel: path.join(WURZEL, 'img', 'linkvorschau-1200x630.jpg'),
    html: z => `<div class="flaeche" style="background:${STILE.kuestenverlauf}"></div>
      <div class="inhalt" style="left:${z.links}px;right:${z.rechts}px;top:${z.oben}px;bottom:${z.unten}px;align-items:center;justify-content:center;text-align:center;gap:20px">
        <img class="logo" src="${LOGO}" style="width:210px;margin-bottom:18px" alt="">
        <h1 style="font-size:58px">Ihr persönlicher Weg<br>an die polnische Ostsee.</h1>
        <p class="unter" style="font-size:30px">Kurreisen, Wellness und Erholung · Haustürabholung deutschlandweit</p>
      </div><div class="band"></div>`,
  },
];

(async () => {
  const b = await chromium.launch();
  for (const v of VORLAGEN) {
    const z = ZONEN[v.zone];
    const p = await b.newPage({ viewport: { width: z.w, height: z.h }, deviceScaleFactor: 1 });
    for (const mitLinien of [false, true]) {
      const tmp = path.join(AUS, '_vorlage.html');
      fs.writeFileSync(tmp, `<!doctype html><html lang="de"><head><meta charset="utf-8"><style>${CSS}</style></head><body>${v.html(z)}${mitLinien ? hilfslinien(z) : ''}</body></html>`);
      await p.goto('file://' + tmp, { waitUntil: 'load' });
      await p.evaluate(() => document.fonts.ready);
      const fehlt = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).length + [...document.fonts].filter(f => f.status === 'error').length);
      if (fehlt) { console.log(await p.evaluate(() => JSON.stringify({img: [...document.images].map(i => i.src.slice(-30) + ':' + i.naturalWidth), fonts: [...document.fonts].map(f => f.family + f.weight + ':' + f.status)}))); throw new Error(v.name + ': Bild oder Schrift nicht geladen'); }
      await p.waitForTimeout(200);
      const name = v.name + (mitLinien ? '_Hilfslinien' : '');
      await p.screenshot({ path: path.join(AUS, name + '.png') });
      if (!mitLinien && v.ziel) await p.screenshot({ path: v.ziel, type: 'jpeg', quality: 88 });
      // Prüfung: liegt jeder sichtbare Inhalt innerhalb der sicheren Fläche?
      if (!mitLinien) {
        const raus = await p.evaluate(z => [...document.querySelectorAll('h1, p, img.logo, .knopf')].filter(e => {
          const r = e.getBoundingClientRect();
          return r.left < z.links - 1 || r.top < z.oben - 1 || r.right > z.w - z.rechts + 1 || r.bottom > z.h - z.unten + 1;
        }).map(e => e.tagName + ' ' + (e.textContent || '').trim().slice(0, 30)), z);
        console.log(name.padEnd(46), raus.length ? 'AUSSERHALB: ' + raus.join(' | ') : 'alles in der sicheren Fläche');
      }
    }
    await p.close();
  }
  fs.unlinkSync(path.join(AUS, '_vorlage.html'));
  await b.close();
})();
