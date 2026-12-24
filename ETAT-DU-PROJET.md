# État du projet — à lire en premier (mis à jour le 19/12/2026)

> **▶ 24/12/2026 : tâches à reprendre pour l'autre IA** (demande de John du 23/12). Liste complète et priorisée : [issue #30](https://github.com/JohnGAB7/HumanKind-Rising-Studio/issues/30), copie dans [`docs/TACHES-A-REPRENDRE.md`](./docs/TACHES-A-REPRENDRE.md). En bref : ne pas programmer YouTube (le robot d'Actu-Basics le fait déjà) ; faire fusionner la PR #27 ; mettre à jour le catalogue ; compter le stock ; S01 et S02 deviennent des épisodes longs, écrits par le fil des vidéos longues (John, 24/12) ; finir 017, 018, 022 à 025 après le contrôle des doublons.

> **Règle de production (John, 20/12/2026, 8 h 16 ; valable pour toutes les créations de vidéos, tous les dépôts et toutes les IA ; DEC-115 d'Actu-Basics)** : deux publications par jour sur chaque chaîne, toute la semaine. Quand le stock suffit, **la production de nouvelles vidéos s'arrête** ; elle ne reprend, chaîne par chaîne, que lorsque le stock de vidéos prêtes (MP4 rendu, non publié) de la chaîne **descend à 10**. Avant de produire une vidéo, compter le stock. Le 20/12, le stock HumanKind Rising prêt est de 4 vidéos (021, 026, 027, 028, en attente de fusion) : il est sous 10, donc la production continue.

> **19/12, 10 h 40** : l'autre IA reprend seule tout le travail jusqu'au 24/12/2026 à 14 h 15 (demande de John). Point complet en tête de la section 0 de `PASSATION-CLAUDE-COMPTE-SECONDAIRE.md`.

> **19/12** : zone sûre TikTok, musique et bruitages ElevenLabs (plus de nappe synthétique), volume -14 LUFS et contrôle qualité automatique ajoutés au rendu (repris d'Actu-Basics, validé par John) ; partir de la 020 v2.1 pour toute nouvelle animation. Détail : `docs/AMELIORATIONS-DEPUIS-ACTU-BASICS.md`.

Cette page dit où en est chaque vidéo et ce qui est attendu maintenant. Elle est la référence pour John et pour toute IA qui reprend le travail. **Pour produire une vidéo : [`GUIDE-AUTOMATISATION-VIDEO.md`](./GUIDE-AUTOMATISATION-VIDEO.md).** Relais du 16/12 au samedi 19/12, 12 h : [`PASSATION-CLAUDE-COMPTE-SECONDAIRE.md`](./PASSATION-CLAUDE-COMPTE-SECONDAIRE.md).

> **Branche de référence : `master`** (tout le travail jusqu'au 16/12 y est fusionné, PR #10). Chaque nouvelle production se fait sur une branche `claude/<NNN>-production` avec une PR, fusionnée seulement quand John écrit « fusionne ». Astuce : fusionner avec « [skip ci] » dans le titre pour ne pas relancer la voix ElevenLabs sur `master`.

## 1. Prochaines actions

**Seules la 020 et la 015 sont rendues et publiables.** Les autres n'ont qu'un texte de voix off. Ordre de publication daté et liste de ce qui manque : [`PASSATION-CLAUDE-COMPTE-SECONDAIRE.md`](./PASSATION-CLAUDE-COMPTE-SECONDAIRE.md), section 0.

| Date (8 h) | Vidéo | État |
|---|---|---|
| 20/12 | 020 Jamais seul | v2.2 du 19/12 (zone sûre TikTok, musique et bruitages ElevenLabs, -14 LUFS), validée par John le 19/12 |
| 22/12 | 015 Ce que tu as, ce que tu es | prête (62 s, ancien format) |
| 24/12 | 021 Un seul but | à produire |
| 26/12 | 018 Deviens-le vraiment | à raccourcir puis produire |
| 28/12 | 017 Qui répond à ta place ? | à produire (voix en attente de l'accord de John) |
| 30/12 | 025 Cent pour cent logique | à produire |
| 03/01 | 024 Mortellement sérieux | à produire |
| 05/01 | 022 Les mains jointes | à produire |
| 19/01 | 023 Namasté | à produire |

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
| 015 | Ce que tu as, ce que tu es | Vidéo produite le 12/12 (62 s, voix Eleven v3, images Pixabay) — à publier par John |
| 016 | Détendu et pleinement vivant | Publiée le 13/12 (58 s) — 299 vues au 15/12 |
| 017 | Qui répond à ta place ? | **Voix off v2 accrocheuse écrite le 16/12** (branche `claude/017-production`) ; attend l'accord de John pour la voix ; pas avant le 25/12 environ (espacement avec la 007) |
| 018 | Deviens-le vraiment | Voix off v2 prête ; pas avant le 23/12 |
| 019 | À pleine foulée (peur de souffrir) | Publiée le 14/12 (53 s) — 254 vues, visionnage moyen 5,2 s, 0,36 % en entier |
| 028 | La première union (mains jointes, anxiété) | En production (demande de John du 20/12) sur `claude/028-production` ; publication début février |
| 020 | Jamais seul | **v2 produite le 15/12 (34 s, test d'accroche)** — à valider et publier par John, pas avant le 20/12 ; v1 de 62 s conservée (commit 96408bf) |
| 021 | Un seul but (mukti) | Source + voix off v1 sur `claude/021-un-seul-but` (PR #9) ; pas avant le 21/12 |
| 022 | Les mains jointes (la colère des autres) | Voix off v1.1 (PR #12) ; pas avant le 25/12, ni la semaine de la 017 |
| 023 | Namasté | Voix off v1 (PR #13) ; 2 semaines après la 022 |
| 024 | Mortellement sérieux | Voix off v1 (PR #14) ; pas avant le 03/01 (proche de la 016) |
| 025 | Cent pour cent logique | Voix off v1 (PR #15) |
| 026 | Le prix du destin (destin et effort) | Voix off v1 et images faites le 19/12 ; arrêt (crédits épuisés jusqu'au 24/12, 14 h 15) ; voix en attente de l'accord de John |
| 027 | Dedans, le feu (la joie intérieure ne dépend que de soi) | Voix off v1 (19/12, `claude/027-production`) ; arrêt (crédits épuisés jusqu'au 24/12, 14 h 15) ; voix en attente de l'accord de John ; pas la semaine de la 024 |

## 2 bis. Branches et PR (19/12/2026)

Avant de créer un dossier ou un numéro, vérifier ce tableau, le tableau de bord ci-dessus et le catalogue : **un enseignement = un seul numéro, un seul dossier, une seule branche**.

| Branche | PR | Contenu | État |
|---|---|---|---|
| `claude/017-production` | [#11](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/11) | 017 v2 (voix off accrocheuse) + rangement du 16/12 | en cours, voix en attente de l'accord de John |
| `claude/021-un-seul-but` | [#9](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/9) | 021 source + voix off v1 (103 mots) | ouverte, à raccourcir au format accrocheur avant la voix |
| `claude/022-production` | [#12](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/12) | 022 source + voix off v1.1 | ouverte |
| `claude/023-production` | [#13](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/13) | 023 source + voix off v1 | ouverte |
| `claude/024-production` | [#14](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/14) | 024 source + voix off v1 | ouverte |
| `claude/025-production` | [#15](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/15) | 025 source + voix off v1 | ouverte |
| 12 autres branches `claude/...` | #1 à #8, #10 | anciennes productions | **déjà fusionnées dans `master`**, rien à reprendre (suppression proposée à John) |

Numéro suivant libre : **028** (026 « Le prix du destin » sur `claude/026-production`, 027 « Dedans, le feu » sur `claude/027-production`, 19/12).

## 3. Chaîne de production (une vidéo)

Entièrement automatique depuis le 12/12/2026 : source de John → voix off écrite et relue par l'IA (plus de revue ChatGPT) → voix ElevenLabs (Louis, Eleven v3, pauses par ponctuation) → transcription mot à mot → images Pixabay → animation → rendu sur GitHub Actions → John écoute et publie. Détail complet : [`GUIDE-AUTOMATISATION-VIDEO.md`](./GUIDE-AUTOMATISATION-VIDEO.md).

## 4. Où trouver quoi

- **Chaîne YouTube** (créée par John le 20/12/2026) : https://www.youtube.com/@humankind.rising — rien n'y est publié automatiquement ; John décide s'il y met les vidéos (Shorts 9:16 compatibles).
- Dossier d'une vidéo : `<grand thème>/<numéro-titre>/` — `00-source-reference.md` (source), `07-final-voiceover.md` (voix off), `animation/` (images, voix, animation), `export/` (MP4 final), `08-*legende*` (légende).
- Catalogue des vidéos publiées et thèmes déjà traités : [`docs/CATALOGUE-TIKTOK.md`](./docs/CATALOGUE-TIKTOK.md).
- Quand et comment publier : [`docs/GUIDE-PUBLICATION.md`](./docs/GUIDE-PUBLICATION.md).
- Règles de production : [`VIDEO_PRODUCTION_SPEC.md`](./VIDEO_PRODUCTION_SPEC.md).
- Branche principale : `master`. **Ne fusionner qu'avec le « fusionne » de John**, avec « [skip ci] » dans le titre de fusion.
- Légendes : sans mention de Sadhguru ni de Pixabay (John, 14/12).

## 5. Images automatiques : ce qui a été vérifié

- **Pexels** : l'API est en pause, aucune nouvelle clé n'est délivrée (constaté par John, 12/12/2026). Ne plus la proposer.
- **ElevenLabs** : la génération d'images par API demande le plan Pro ; le plan Starter de John ne le permet pas (documentation ElevenLabs, 12/12/2026).
- Pistes restantes : Pixabay (clé gratuite visible sur pixabay.com/api/docs une fois connecté), Unsplash (clé gratuite après création d'une « application » sur unsplash.com/developers).
