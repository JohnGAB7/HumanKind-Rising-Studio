// Contrôle qualité automatique d'une production HumanKind Rising (inspiré de production/lmec/qc.py d'Actu-Basics).
// Usage : node outils/controle-qualite.js <dossier de la production> [--rapport fichier.txt]
// BLOQUANT (code de sortie 1) : un texte visible sort de la zone sûre TikTok / Reels / Shorts.
// AVERTISSEMENTS : durée de la voix hors 30–45 s, pas de texte lisible à t = 0 (miniature),
// légende qui mentionne Sadhguru ou Pixabay, nombre de hashtags hors 6–8.
const { chromium } = require("playwright");
const http = require("http");
const fs = require("fs");
const path = require("path");
const { execFileSync } = require("child_process");

const args = process.argv.slice(2);
const DIR = path.resolve(args[0] || ".");
const RAPPORT = args.includes("--rapport") ? args[args.indexOf("--rapport") + 1] : null;
const ANIM = path.join(DIR, "animation");
// Zones de sécurité vidéo (charte Actu-Basics : haut 250, bas 480, gauche 90, droite 190 px sur 1080×1920)
const SAFE = { x0: 90, x1: 890, y0: 250, y1: 1440 };
const TOL = 6;   // px de tolérance (ombres, lettres descendantes)

const bloquants = [], avertissements = [], infos = [];

const types = { ".html": "text/html", ".woff2": "font/woff2", ".js": "text/javascript", ".json": "application/json", ".jpg": "image/jpeg", ".png": "image/png" };
const server = http.createServer((req, res) => {
  const p = path.join(ANIM, decodeURIComponent(req.url.split("?")[0]));
  if (!p.startsWith(ANIM) || !fs.existsSync(p)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": types[path.extname(p)] || "application/octet-stream" });
  fs.createReadStream(p).pipe(res);
});

// Enregistre chaque texte dessiné avec sa boîte réelle (transformation, alignement, opacité comprises).
const espion = () => {
  window.__textes = [];
  const P = CanvasRenderingContext2D.prototype, orig = P.fillText;
  const alphaDe = s => { const m = /rgba?\(([^)]+)\)/.exec(String(s)); if (!m) return 1; const v = m[1].split(","); return v.length > 3 ? +v[3] : 1; };
  P.fillText = function (str, x, y, ...r) {
    const a = this.globalAlpha * alphaDe(this.fillStyle);
    if (a >= 0.25 && String(str).trim()) {
      const m = this.measureText(str), T = this.getTransform();
      const xs = [x - m.actualBoundingBoxLeft, x + m.actualBoundingBoxRight], ys = [y - m.actualBoundingBoxAscent, y + m.actualBoundingBoxDescent];
      const pts = xs.flatMap(px => ys.map(py => [T.a * px + T.c * py + T.e, T.b * px + T.d * py + T.f]));
      window.__textes.push({ str: String(str), a, size: Math.abs(m.actualBoundingBoxAscent + m.actualBoundingBoxDescent) * Math.hypot(T.a, T.b),
        x0: Math.min(...pts.map(p => p[0])), x1: Math.max(...pts.map(p => p[0])), y0: Math.min(...pts.map(p => p[1])), y1: Math.max(...pts.map(p => p[1])) });
    }
    return orig.call(this, str, x, y, ...r);
  };
};

const fmt = t => t.toFixed(2).replace(".", ",") + " s";

(async () => {
  if (!fs.existsSync(path.join(ANIM, "animation.html"))) { console.log("Pas d'animation.html : rien à contrôler."); return; }
  await new Promise(r => server.listen(0, r));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 400, height: 700 } });
  await page.addInitScript(espion);
  await page.goto(`http://127.0.0.1:${server.address().port}/animation.html?render`);
  await page.evaluate(() => window.ready);
  const duree = await page.evaluate(() => window.DURATION);
  // Format long (16:9, Facebook / YouTube) : l'animation déclare sa zone sûre et FORMAT = "long".
  const fmtAnim = await page.evaluate(() => ({ zone: window.SAFE_ZONE || null, long: window.FORMAT === "long" }));
  if (fmtAnim.zone) Object.assign(SAFE, fmtAnim.zone);
  const hors = new Map();
  let premiere = [];
  for (let t = 0; t <= duree; t += 0.2) {
    const textes = await page.evaluate(async t => { window.__textes = []; await window.prepare(t); window.renderFrame(t); return window.__textes; }, t);
    if (t === 0) premiere = textes;
    for (const b of textes) {
      const cotes = [];
      if (b.x0 < SAFE.x0 - TOL) cotes.push(`gauche ${Math.round(b.x0)}`);
      if (b.x1 > SAFE.x1 + TOL) cotes.push(`droite ${Math.round(b.x1)}`);
      if (b.y0 < SAFE.y0 - TOL) cotes.push(`haut ${Math.round(b.y0)}`);
      if (b.y1 > SAFE.y1 + TOL) cotes.push(`bas ${Math.round(b.y1)}`);
      if (cotes.length && !hors.has(b.str)) hors.set(b.str, `« ${b.str} » à ${fmt(t)} (${cotes.join(", ")})`);
    }
  }
  await browser.close(); server.close();
  for (const m of hors.values()) bloquants.push(`Texte hors de la zone sûre${fmtAnim.long ? " 16:9" : " TikTok"} (x ${SAFE.x0}–${SAFE.x1}, y ${SAFE.y0}–${SAFE.y1}) : ${m}`);
  const lisible = premiere.filter(b => b.a >= 0.6 && b.size >= 50);
  if (lisible.length) infos.push(`Accroche lisible dès t = 0 : ${lisible.map(b => b.str).join(" ")}`);
  else avertissements.push("Aucun texte lisible en grand à t = 0 : la 1re image (miniature) doit montrer l'accroche.");
  infos.push(`Durée de l'animation : ${fmt(duree)}`);

  const voix = path.join(ANIM, "voix-off.mp3");
  if (fs.existsSync(voix)) {
    const d = +execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", voix]).toString();
    infos.push(`Durée de la voix : ${fmt(d)}`);
    if (!fmtAnim.long && (d < 30 || d > 45)) avertissements.push(`Voix de ${fmt(d)} : le format court accrocheur vise 30 à 45 s.`);
    if (duree < d + 2) avertissements.push(`L'animation (${fmt(duree)}) finit moins de 2 s après la voix (${fmt(d)}).`);
  }

  const leg = fs.readdirSync(DIR).find(f => /^08-.*\.md$/.test(f));
  if (!leg) avertissements.push("Pas de légende 08-*.md.");
  else {
    const txt = fs.readFileSync(path.join(DIR, leg), "utf8");
    if (/sadhguru|pixabay/i.test(txt)) avertissements.push(`La légende ${leg} mentionne Sadhguru ou Pixabay (interdit depuis le 14/12).`);
    const n = (txt.match(/(^|\s)#[^\s#]+/g) || []).length;
    if (n < 6 || n > 8) avertissements.push(`Légende : ${n} hashtags (6 à 8 attendus).`);
  }

  const lignes = ["CONTRÔLE QUALITÉ — " + path.basename(DIR), "",
    ...infos.map(m => "INFO        " + m), ...avertissements.map(m => "AVERTISSEMENT " + m), ...bloquants.map(m => "BLOQUANT    " + m), "",
    bloquants.length ? `RÉSULTAT : ${bloquants.length} erreur(s) bloquante(s)` : `RÉSULTAT : OK (${avertissements.length} avertissement(s))`];
  console.log(lignes.join("\n"));
  if (RAPPORT) fs.writeFileSync(RAPPORT, lignes.join("\n") + "\n");
  process.exit(bloquants.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
