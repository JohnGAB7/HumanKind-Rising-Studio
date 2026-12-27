// Rendu d'un extrait vertical. Usage : node outils/extraits/rendre.js <dossier de travail> <sortie.mp4> [--workers 4] [--apercu 0,3,12]
const { chromium } = require("playwright");
const http = require("http"), fs = require("fs"), path = require("path");
const { spawn } = require("child_process");
const [TRAVAIL, SORTIE] = process.argv.slice(2);
const opt = (k, d) => { const i = process.argv.indexOf("--" + k); return i > 0 ? process.argv[i + 1] : d; };
const FPS = 30, N = +opt("workers", 4), APERCU = opt("apercu", null);
const RACINE = path.resolve(__dirname, "../..");
const plan = JSON.parse(fs.readFileSync(path.join(TRAVAIL, "plan.json"), "utf8"));
const theme = fs.readdirSync(RACINE).find(d => /^0\d-/.test(d) && fs.existsSync(path.join(RACINE, d, plan.episode)));
const racines = { "/anim/": path.join(RACINE, theme, plan.episode, "animation"), "/travail/": path.resolve(TRAVAIL), "/": __dirname };
const types = { ".html": "text/html", ".json": "application/json", ".jpg": "image/jpeg", ".png": "image/png", ".woff2": "font/woff2" };
const serveur = http.createServer((q, r) => {
  const u = decodeURIComponent(q.url.split("?")[0]), k = Object.keys(racines).find(p => u.startsWith(p));
  const f = path.join(racines[k], u.slice(k.length));
  if (!f.startsWith(racines[k]) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { "Content-Type": types[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(r);
});
(async () => {
  await new Promise(r => serveur.listen(0, "127.0.0.1", r));
  const nav = await chromium.launch();
  const ouvrir = async () => { const p = await nav.newPage(); p.on("pageerror", e => { console.error(e); process.exit(1); });
    await p.goto(`http://127.0.0.1:${serveur.address().port}/extrait.html`); await p.evaluate(() => window.ready); return p; };
  const image = async (p, t) => Buffer.from((await p.evaluate(t => { window.renderFrame(t); return document.getElementById("c").toDataURL("image/jpeg", 0.93); }, t)).split(",")[1], "base64");
  if (APERCU) { const p = await ouvrir(); for (const s of APERCU.split(",")) fs.writeFileSync(path.join(TRAVAIL, `apercu-${s.padStart(5, "0")}.jpg`), await image(p, +s)); await nav.close(); return serveur.close(); }
  const total = Math.round(plan.duree * FPS), pages = await Promise.all(Array.from({ length: N }, ouvrir));
  const ff = spawn("ffmpeg", ["-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", FPS, "-i", "-", "-i", path.join(TRAVAIL, "son.m4a"),
    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-preset", "medium", "-crf", "22", "-maxrate", "6M", "-bufsize", "12M",
    "-vf", "scale=in_range=full:out_range=tv,format=yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "copy", "-t", plan.duree, "-movflags", "+faststart", SORTIE], { stdio: ["pipe", "inherit", "inherit"] });
  const fini = new Promise((ok, ko) => ff.on("close", c => c ? ko(new Error("ffmpeg " + c)) : ok()));
  for (let i = 0; i < total; i += N) {
    const lot = await Promise.all(pages.map((p, k) => i + k < total ? image(p, (i + k) / FPS) : null));
    for (const b of lot) if (b && !ff.stdin.write(b)) await new Promise(r => ff.stdin.once("drain", r));
    if (i % 600 < N) console.log(`${i}/${total}`);
  }
  ff.stdin.end(); await fini; await nav.close(); serveur.close(); console.log("MP4 :", SORTIE);
})().catch(e => { console.error(e); process.exit(1); });
