# Animation 013 — « L'eau vive »

- `animation.html` : animation déterministe (`renderFrame(t)`), 81 s, calée mot par mot sur `voix-off.mp3` (enregistrement ElevenLabs de John, 72,8 s) grâce à `voix-off-mots.json`, puis ≈ 8 s d'appel (j'aime, partage, abonnement) et de signature (colombe 🕊️).
- `visuels/` : 5 images fixes générées par ChatGPT (941 × 1672, agrandies à 1080 × 1920), animées par zoom, dérive et rotation.
- Rupture volontaire sur fond noir (28,2–40,8 s) : des ondes qui ralentissent puis s'arrêtent, une eau qui passe du turquoise au vert éteint (« stagnation », « empoisonner »).
- `render.js` : rendu image par image (Playwright) puis MP4 H.264. Le workflow GitHub Actions ajoute la voix (AAC) et dépose la vidéo dans `../export/`.
