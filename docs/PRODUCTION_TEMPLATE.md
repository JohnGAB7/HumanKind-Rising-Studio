# Structure d'un dossier de production

Chaque enseignement a un dossier unique `NNN-titre/`, rangé dans le grand dossier thématique qui lui correspond (voir `EDITORIAL_INDEX.md`). Les modèles sont dans `templates/`.

| Fichier | Rôle | Auteur |
|---|---|---|
| `00-source-reference.md` | Source, provenance, langue | John / ChatGPT |
| `01-chatgpt-proposal.md` | Idée centrale et angle | ChatGPT |
| `02-voiceover-proposal.md` | Voix off proposée | ChatGPT |
| `03-on-screen-lessons.md` | Textes écran proposés (puis version Claude) | ChatGPT → Claude |
| `04-visual-direction.md` | Direction artistique proposée | ChatGPT |
| `05-tiktok-caption-proposal.md` | Légende proposée | ChatGPT |
| `06-claude-review.md` | Revue indépendante | Claude |
| `07-final-voiceover.md` | Voix off définitive, validée par John | Claude |
| `08-final-tiktok-caption.md` | Légende définitive | Claude |
| `09-production-report.md` | Statut, durée, contrôles techniques | Claude |
| `10-storyboard.md` | Storyboard minuté | Claude |
| `11-brief-visuels-chatgpt.md` | Brief des images fixes (facultatif) | Claude |
| `animation/` | Animation en code, polices, `visuels/`, `voix-off.mp3` | Claude / John |
| `export/` | MP4 rendus et contrôle technique (écrits par GitHub Actions) | Automatique |

Le rendu vidéo se lance tout seul dans GitHub Actions dès qu'un fichier de `animation/` change (workflow « Rendu vidéo (MP4 silencieux) »).

Note : `001-anticiper-et-agir` suit encore l'ancienne numérotation (00 à 08). Son contenu n'a pas été renuméroté pour ne rien perdre.
