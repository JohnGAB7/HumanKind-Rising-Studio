# Animation 007 — « Le mode d'emploi »

- `animation.html` : animation déterministe (`renderFrame(t)`), 74 s, calée mot par mot sur `voix-off.mp3` (enregistrement ElevenLabs de John, 66,9 s) grâce à `voix-off-mots.json`, puis ≈ 7 s d'appel (j'aime, partage, abonnement) et de signature (colombe 🕊️).
- `visuels/` : 7 images fixes générées par ChatGPT (941 × 1672, agrandies à 1080 × 1920), animées par zoom, dérive et rotation.
- Ruptures volontaires : fond noir « Tu la fais » (13,8–18,6 s), espaces opposés colère / joie (36,6–42,4 s), schéma du livre vide puis écrit (7,2–9,8 s et 50,4–56,8 s).
- `render.js` : rendu image par image (Playwright) puis MP4 H.264. Le workflow GitHub Actions ajoute la voix (AAC) et dépose la vidéo dans `../export/`.
