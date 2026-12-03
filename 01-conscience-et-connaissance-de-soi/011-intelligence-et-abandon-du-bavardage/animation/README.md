# Animation 011 — « Le silence sous le bruit »

- `animation.html` : animation déterministe (`renderFrame(t)`), 65 s, calée sur `voix-off.mp3` (enregistrement ElevenLabs de John, 62 s) + ≈ 3 s de visuel final.
- `visuels/` : 8 images fixes générées par ChatGPT (1080 × 1920), animées par zoom, dérive et rotation.
- Rupture visuelle volontaire de 38,4 à 50,6 s : le gouffre sans fond (fond presque noir, anneaux de perspective, lumière suspendue).
- `render.js` : rendu image par image (Playwright) puis MP4 H.264. Le workflow GitHub Actions ajoute la voix (AAC) et dépose la vidéo dans `../export/`.
