# État du projet — à lire en premier (mis à jour le 12/12/2026)

Cette page dit où en est chaque vidéo et ce qui est attendu maintenant. Elle est la référence pour John, Claude et ChatGPT.

## 1. Ce que ChatGPT doit relire maintenant

| Ordre | Vidéo | Fichier à relire | Ce qui est attendu |
|---|---|---|---|
| 1 | **016 Détendu et pleinement vivant** | [`05-nature-de-la-vie-et-experience-de-lexistence/016-detendu-et-pleinement-vivant/07-final-voiceover.md`](./05-nature-de-la-vie-et-experience-de-lexistence/016-detendu-et-pleinement-vivant/07-final-voiceover.md) | Revue faite le 12/12 ; voix off définitive livrée, **attend la validation de John** |
| 2 | 015 Ce que tu as, ce que tu es | [`01-conscience-et-connaissance-de-soi/015-ce-que-tu-as-et-ce-que-tu-es/07-final-voiceover.md`](./01-conscience-et-connaissance-de-soi/015-ce-que-tu-as-et-ce-que-tu-es/07-final-voiceover.md) | Revue de la voix off v1 |
| 3 | 017 Qui répond à ta place ? | [`02-liberte-interieure-et-maitrise-de-soi/017-reagir-ou-repondre/07-final-voiceover.md`](./02-liberte-interieure-et-maitrise-de-soi/017-reagir-ou-repondre/07-final-voiceover.md) | Revue de la voix off v1 |
| — | 018 Deviens-le vraiment | [`04-vivre-pleinement-et-se-transformer/018-deviens-ce-que-tu-veux/07-final-voiceover.md`](./04-vivre-pleinement-et-se-transformer/018-deviens-ce-que-tu-veux/07-final-voiceover.md) | v2 déjà revue à partir de l'analyse ChatGPT du 12/12 ; prête. Publication pas avant le 23/12 |

## 2. Tableau de bord des vidéos

| N° | Titre | Statut |
|---|---|---|
| 001 | Anticiper et agir | Publiée le 20/11 |
| 002 | Conscience et compulsivité | Publiée le 22/11 |
| 003 | Engagement et dévotion (« Sans rien retenir ») | Publiée le 02/12 |
| 004 | Amour sans idéalisation | Publiée le 29/11 (à confirmer) |
| 005 | Solitude choisie et silence | Publiée le 28/11 (à confirmer) |
| 006 | Humilité et paix intérieure | Publiée le 27/11 (à confirmer) |
| 007 | Le mode d'emploi (colère) | Publiée entre le 03 et le 06/12 |
| 008 | Paradis et présence | Publiée le 30/11 |
| 009 | Ce qui comptera encore | Publiée le 26/11 (à confirmer) |
| 010 | Choisir sa propre folie | Publiée le 01/12 |
| 011 | Intelligence au-delà du bavardage | Publiée entre le 03 et le 06/12 |
| 012 | Ce qui n'est pas mécanique (IA) | Vidéo faite, **mise de côté par John** |
| 013 | L'eau vive (stagnation) | Publiée entre le 05 et le 06/12 |
| 014 | Le frein intérieur | **Mise de côté par John** (voix off v1 seulement) |
| 015 | Ce que tu as, ce que tu es | **Vidéo produite le 12/12 (57 s), entièrement automatique**, à publier par John |
| 016 | Détendu et pleinement vivant | **Vidéo produite le 12/12 (52,5 s, voix ElevenLabs)**, à publier par John |
| 017 | Qui répond à ta place ? | Voix off v1, attend la revue ChatGPT ; à espacer de la 007 |
| 018 | Deviens-le vraiment | Voix off v2 prête ; pas avant le 23/12 |

## 3. Chaîne de production (une vidéo)

1. John fournit la source → Claude écrit l'analyse et la voix off v1 (`07-final-voiceover.md`).
2. ChatGPT relit → Claude intègre et donne à John le **texte définitif** (simple + balisé ElevenLabs) et les prompts d'images.
3. Voix : générée automatiquement par GitHub (`generate-voice.yml`, ElevenLabs) dès que le texte balisé est déposé dans `animation/voix-off-elevenlabs.txt` ; sinon John envoie le MP3.
4. Images : John les génère avec ChatGPT et les envoie (941×1672, Claude les met en 1080×1920).
5. Transcription mot à mot (`transcribe-voice.yml`) → Claude cale l'animation → rendu (`render-video.yml`) → `export/<prod>-avec-voix.mp4`.
6. John publie lui-même (aucune publication automatique) et le signale ; Claude met à jour [`docs/CATALOGUE-TIKTOK.md`](./docs/CATALOGUE-TIKTOK.md).

## 4. Où trouver quoi

- Dossier d'une vidéo : `<grand thème>/<numéro-titre>/` — `00-source-reference.md` (source), `07-final-voiceover.md` (voix off), `animation/` (images, voix, animation), `export/` (MP4 final), `08-*legende*` (légende).
- Catalogue des vidéos publiées et thèmes déjà traités : [`docs/CATALOGUE-TIKTOK.md`](./docs/CATALOGUE-TIKTOK.md).
- Quand et comment publier : [`docs/GUIDE-PUBLICATION.md`](./docs/GUIDE-PUBLICATION.md).
- Règles de production : [`VIDEO_PRODUCTION_SPEC.md`](./VIDEO_PRODUCTION_SPEC.md).
- Branche principale : `master`. Tout le travail validé y est fusionné ; une branche `claude/...` ouverte contient le travail en cours.

## 5. Images automatiques : ce qui a été vérifié

- **Pexels** : l'API est en pause, aucune nouvelle clé n'est délivrée (constaté par John, 12/12/2026). Ne plus la proposer.
- **ElevenLabs** : la génération d'images par API demande le plan Pro ; le plan Starter de John ne le permet pas (documentation ElevenLabs, 12/12/2026).
- Pistes restantes : Pixabay (clé gratuite visible sur pixabay.com/api/docs une fois connecté), Unsplash (clé gratuite après création d'une « application » sur unsplash.com/developers).
