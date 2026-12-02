# Animation — 003 Engagement et dévotion

- `animation.html` : animation canvas déterministe. Aperçu : servir le dossier en local et ouvrir la page.
- `render.js` : rendu image par image (Playwright/Chromium) puis encodage MP4 H.264 sans audio (ffmpeg).
  `node render.js --workers 4 --out 003-engagement-et-devotion.mp4`
- Calage voix : table `WARP` dans `animation.html` ([temps voix, temps animation]).
- `fonts/` : Cormorant Garamond et Montserrat Light (Google Fonts, SIL OFL).
