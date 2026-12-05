# Animation 012 — « Ce qui n'est pas mécanique »

- `animation.html` : animation déterministe (`renderFrame(t)`), 83 s, calée mot par mot sur `voix-off.mp3` (enregistrement ElevenLabs de John, 74,6 s) grâce à `voix-off-mots.json`, puis ≈ 8 s d'appel (j'aime, partage, abonnement) et de signature (colombe 🕊️).
- `visuels/` : 6 images fixes générées par ChatGPT (941 × 1672, agrandies à 1080 × 1920), animées par zoom, dérive et rotation.
- Rupture volontaire sur fond noir (52,6–61 s) : la grille de circuits de la machine, puis le cercle de lumière de la conscience.
- `render.js` : rendu image par image (Playwright) puis MP4 H.264. Le workflow GitHub Actions ajoute la voix (AAC) et dépose la vidéo dans `../export/`.
