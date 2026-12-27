# Passation — relais du mercredi 16/12 au samedi 19/12/2026, 12 h

**Préparée le 16/12/2026 par Claude (compte principal), à la demande de John.** Cette section est la seule à jour. Tout ce qui suit la ligne « Archive » date du 12/12 et est en partie dépassé (revue ChatGPT, fusion autonome) : en cas de contradiction, cette section, `ETAT-DU-PROJET.md` et `GUIDE-AUTOMATISATION-VIDEO.md` font foi.

> **▶ 24/12/2026 : tâches à reprendre pour l'autre IA** (demande de John du 23/12). Liste complète et priorisée : [issue #30](https://github.com/JohnGAB7/HumanKind-Rising-Studio/issues/30), copie dans [`docs/TACHES-A-REPRENDRE.md`](./docs/TACHES-A-REPRENDRE.md). En bref : ne pas programmer YouTube (le robot d'Actu-Basics le fait déjà) ; faire fusionner la PR #27 ; mettre à jour le catalogue ; compter le stock ; S01 et S02 deviennent des épisodes longs, écrits par le fil des vidéos longues (John, 24/12) ; finir 017, 018, 022 à 025 après le contrôle des doublons.

> **Règle de production (John, 20/12/2026, 8 h 16 ; valable pour toutes les créations de vidéos, tous les dépôts et toutes les IA ; DEC-115 d'Actu-Basics)** : deux publications par jour sur chaque chaîne, toute la semaine. Quand le stock suffit, **la production de nouvelles vidéos s'arrête** ; elle ne reprend, chaîne par chaîne, que lorsque le stock de vidéos prêtes (MP4 rendu, non publié) de la chaîne **descend à 10**. Avant de produire une vidéo, compter le stock. Le 20/12, le stock HumanKind Rising prêt est de 4 vidéos (021, 026, 027, 028, en attente de fusion) : il est sous 10, donc la production continue.

## 0. À LIRE EN PREMIER — fin du relais, 19/12/2026 (compte secondaire → compte principal)

### ▶ 27/12/2026, 2 h 50 : passation du second compte au compte principal

**Mots de JG (27/12, 2 h 42) :** « Passe le traval à l'autre tu n'as plus assez de crédits ». Ce projet (second compte) transmet donc le suivi des épisodes longs HumanKind Rising au compte principal.

**1. Urgent, aujourd'hui 27/12 : envois YouTube des épisodes 6 et 7** (JG les veut aujourd'hui)
- Lots validés : `2026-12-27-1-youtube-humankind-fb06` (« Tu n'es pas tes pensées », 11 h) et `2026-12-27-2-youtube-humankind-fb07` (« Ton passé n'écrit pas ton avenir », 15 h). Le lot `2026-12-27-youtube-humankind-rattrapage` est annulé, ne pas le relancer.
- Le quota YouTube revient à 9 h. **Vers 9 h 10** : si le robot n'est pas passé depuis 9 h 05, lancer `publication.yml` sur `main` avec `essai=false`. Aucun autre envoi ni inventaire YouTube avant.
- Vérifier que les deux vidéos sont « programmee » et donner les liens à JG. Après 13 h, l'épisode 6 serait « manquee » ; après 17 h, l'épisode 7.
- Au même passage : épisodes 10 et 11 à 7 h (28 et 29/12), et copie `EjKWspXF10g` en privé.

**2. À suivre**
- **Copie Facebook de « Ta vie n'est pas un calcul »** (`1184516227881260`) : l'empêcher de sortir le 20/01 (doublon, DEC-130). Pas encore fait. JG n'a pas demandé de suppression.
- **Épisode 15 « Cesse de te faire la guerre »** : repoussé à février par JG. Lot `2027-02-07-humankind-fb15` validé (YouTube, TikTok, Instagram). Facebook : 25/01 au prochain passage du robot, puis 07/02 à partir du 15/01 (`planifiees.yaml`). Vérifier les deux étapes. Le jour est notre proposition.
- **Dates libres** : 2, 3 et 4/01. L'épisode 17 « Joue, même sans gagner » est envisagé le 2/01 ; son fil transmet lui-même, comme celui sur la liberté de répondre.
- **Veille des sorties** (Actu-Basics, PR #437) : elle écrit sur #88 quand un épisode manque. Garder des identifiants du type `youtube-humankind-fb16`.

**3. PR en attente du « fusionne » de JG** (rendues et livrées ; JG n'a encore accordé aucune de ces fusions ; `[skip ci]` obligatoire dans le titre)
- #32 : épisodes 11 et 14 (dossiers `FB09-ta-vie-n-est-pas-un-calcul` et `FB14-…`). « Namasté » vers 0:15 de l'épisode 14 est à écouter, la transcription hésite.
- #41 : épisode 12. #42 : épisode 13. #47 : épisode 15.

**4. Règles de JG** : accord avant chaque voix ElevenLabs ; sorties à 7 h, Instagram à 8 h (DEC-127) ; épisodes longs seulement pour l'instant ; comparer la leçon, pas seulement le titre, avant de programmer ; ne produire que si le stock est à 10 ou moins.

### 028 « La première union » (20/12/2026)

Enseignement de John du 20/12 (mains jointes contre l'anxiété). Source, voix off v1, légende et 5 visuels sur la branche `claude/028-production`. Mise de côté puis **production demandée par John le 20/12 à 8 h 07** ; publication conseillée début février (2 semaines après la 023).

### Chaîne YouTube (20/12/2026)

- **Chaîne YouTube** (créée par John le 20/12/2026) : https://www.youtube.com/@humankind.rising — rien n'y est publié automatiquement ; John décide s'il y met les vidéos (Shorts 9:16 compatibles).

### ▶ 19/12/2026, 13 h 15 : 021, 026 et 027 rendues (compte principal)

John a autorisé le 19/12 les voix ElevenLabs de la 021, de la 026 et de la 027. Les trois vidéos sont faites de bout en bout sur le gabarit 020 v2.2 (zone sûre, accroche lisible à t = 0, musique + bruitages ElevenLabs, -14 LUFS, contrôle qualité OK, h264 1080×1920 30 fps + AAC, décodage vérifié) :

| Vidéo | Branche / PR | Durée | Remarque |
|---|---|---|---|
| 021 Un seul but | `claude/021-un-seul-but`, PR #9 | 54,7 s (voix 50,6 s) | au-dessus de la cible 30–45 s : le texte de 103 mots a été gardé pour ne pas regénérer la voix |
| 026 Le prix du destin | `claude/026-production`, PR #24 | 43,6 s | visuel final remplacé par un ciel d'aube (l'image des dunes montrait deux minuscules silhouettes) |
| 027 Dedans, le feu | `claude/027-production`, PR #25 | 42,9 s | — |

**En attente** : validation de John (écoute) et son « fusionne » pour les PR #9, #24, #25. La transcription entend « En voilà » pour « Envoie-la » dans les trois voix (comme pour la 020, validée) : John vérifie à l'oreille.
Piège noté : `fetch-images.yml` réécrit `candidats/credits.json` avec la seule dernière recherche ; après une recherche partielle, réunir à la main les crédits des visuels retenus.

### ▶ 19/12/2026, 12 h 50 : le compte principal a repris le travail (demande de John)

Lecture retenue : les « crédits épuisés jusqu'au 24/12, 14 h 15 » sont les crédits Claude du compte secondaire. Le compte principal continue la production ; les voix ElevenLabs attendent l'accord de John (demandé le 19/12 pour 021, 026, 027).

### ⏸ Passation du 19/12/2026, 10 h 40 : l'autre IA reprend tout jusqu'au jeudi 24/12/2026, 14 h 15 (Bruxelles)

Demande de John (19/12, 10 h 37) : les crédits Claude de ce compte sont épuisés ; **l'autre IA continue seule tout le travail jusqu'au 24/12 à 14 h 15**. Où en est chaque chose :

| Sujet | Où | État | Suite à faire |
|---|---|---|---|
| 020 Jamais seul v2.2 | `master` (`export/020-jamais-seul-avec-voix.mp4`) | **validée par John**, musique + bruitages ElevenLabs, zone sûre | John la publie le dim. 20/12 à 8 h ; mettre à jour le catalogue quand il le signale |
| 015 Ce que tu as, ce que tu es | `master` | publiée le 19/12 (page Facebook programmée) | catalogue |
| 026 Le prix du destin (texte de John du 19/12) | branche `claude/026-production` | source, voix off v1, légende, visuels Pixabay cadrés | demander à John l'accord pour la voix, puis sons, animation, rendu |
| 027 Dedans, le feu (texte de John du 19/12) | branche `claude/027-production` | source, voix off v1, légende, recherche d'images | images, accord de John pour la voix, sons, animation, rendu |
| 021, 018, 017, 025, 024, 022, 023 | voir le tableau « Vidéos à produire » ci-dessous | texte seulement | suivre l'ordre de publication ci-dessous (021 le 24/12) |
| Améliorations 4 à 6 (robot de publication Actu-Basics, SRT, effets) | `docs/AMELIORATIONS-DEPUIS-ACTU-BASICS.md` | **non validées par John** | ne rien faire sans son accord |

**Méthode à suivre pour chaque vidéo (validée par John le 19/12)** : partir de la 020 v2.2 (`01-conscience-et-connaissance-de-soi/020-jamais-seul/animation/`) : textes dans la zone sûre TikTok (`SAFE`, `TX = 490`, `MAXW = 790`) ; musique Eleven Music + bruitages par scène dans `animation/sons-demande.json` (son push lance `sons.yml`, crédits ElevenLabs **autorisés par John pour les sons**) et placés dans `animation/son.json` ; contrôle qualité `node outils/controle-qualite.js <production>` avant de pousser. **La voix ElevenLabs reste soumise à l'accord de John.** Fusions : autorisées par John, titre avec « [skip ci] ». Détail : `GUIDE-AUTOMATISATION-VIDEO.md`.

John demande au compte principal de **publier les vidéos faites, dans l'ordre ci-dessous**.

**Règle de John (19/12)** : chaque IA tient cette section à jour à chaque production (ce qui est produit, ce qui est en cours, sur quelle branche), pour que l'autre IA soit toujours au courant. Rien n'a été publié ni généré automatiquement pendant le relais.

### Production en cours : 026 « Le prix du destin » (19/12, fil « Créer la vidéo 026 sur le destin »)

- Nouvel enseignement de John (le destin qu'on crée par l'effort), dossier `04-vivre-pleinement-et-se-transformer/026-le-prix-du-destin/`, branche `claude/026-production`.
- **19/12, 10 h 45** : source, voix off v1 (88 mots, ≈40 s, version balisée dans `07-final-voiceover.md`), légende et images faits et fusionnés dans `master`. Images Pixabay choisies et cadrées dans `animation/visuels/` : `carte` (carte et boussole, « c'était écrit »), `brume` (allée dans la brouillard, « sans qu'on le voie »), `flamme` (allumette qui s'enflamme, « il se fabrique »), `montagne` (route sur la crête, liberté / justice / peuple), `aube` (dunes au lever du soleil, joie, appel et signature). Crédits : `animation/candidats/credits.json`.
- **Travail arrêté le 19/12 à la demande de John : crédits épuisés jusqu'au 24/12/2026 à 14 h 15.** Rien ne doit être généré avant.
- **Reste à faire (à partir du 24/12, 14 h 15)** : 1) accord de John pour la voix (demandé dans le fil, sans réponse) ; 2) déposer `animation/voix-off-elevenlabs.txt` (bloc balisé de `07-final-voiceover.md`) → voix + transcription ; 3) `animation/sons-demande.json` (musique Eleven Music ≈44 s + bruitages : papier/boussole, vent dans la brume, allumette qui craque, vent de crête, cloche finale) puis `son.json` calé sur `voix-off-mots.json` ; 4) `animation/animation.html` copié de la 020 v2.2 (accroche « "C'était écrit." Tu te l'es déjà dit… pour ne pas avoir à essayer ? » lisible à t = 0 ; rupture sur fond noir à « Mais le destin n'attend nulle part » : une étincelle qui trace un chemin de lumière) ; 5) `node outils/controle-qualite.js`, rendu, vérification ffprobe ; 6) ETAT, catalogue, tableau « Vidéos prêtes à publier », date dans l'ordre de publication (aucune contrainte d'espacement : les vidéos proches sur le destin datent du 15/01 et du 11/04). Branche `claude/026-production` (recréer depuis `master`).

### Production en cours : 027 « Dedans, le feu » (19/12, fil « Créer la vidéo 027 sur la joie intérieure »)

- Nouvel enseignement de John (la situation extérieure demande les autres, la joie intérieure ne dépend que de soi), dossier `02-liberte-interieure-et-maitrise-de-soi/027-dedans-le-feu/`, branche `claude/027-production`. La 026 (le destin) est sur `claude/026-production`, autre fil.
- **19/12, 10 h 50** : source, voix off v1 (82 mots, ≈35 s, angle « hiver dehors / feu dedans », distinct de la 024 et de la 016), légende et recherche d'images Pixabay écrites. **Voix ElevenLabs non générée : en attente de l'accord de John.**
- **PAUSE (John, 19/12, 10 h 37) : crédits épuisés, plus rien à faire tourner jusqu'au 24/12/2026 à 14 h 15.** La 027 reste **à faire** à la reprise. Le texte source complet de John (anglais) est dans `00-source-reference.md` du dossier, avec les idées et la vérification anti-doublon ; la voix off v1 et sa version balisée dans `07-final-voiceover.md`. Les candidates Pixabay arrivent peut-être dans `animation/candidats/` (recherche lancée avant la pause) : choisir les 5 visuels.
- À la reprise : accord de John pour la voix → voix → transcription → sons ElevenLabs (`sons-demande.json`) → animation sur le gabarit 020 v2.2 → contrôle qualité → rendu → fusion.

### Production en cours (19/12, fil « Améliorer les vidéos grâce à Actu-Basics »)

Claude a étudié le dépôt Actu-Basics et proposé six améliorations classées : [`docs/AMELIORATIONS-DEPUIS-ACTU-BASICS.md`](./docs/AMELIORATIONS-DEPUIS-ACTU-BASICS.md). **John a validé les points 1 à 3 le 19/12, appliqués et fusionnés dans `master`** (branche `claude/project-thread-lq9qni`) :
- **Zone sûre TikTok** : textes dans x 90–890, y 250–1440 (constantes `SAFE`, `TX`, `MAXW` dans l'animation de la 020, à copier) ;
- **Son (refait le 19/12 à la demande de John : « utiliser les crédits ElevenLabs que je paie pour des rendus impeccables »)** : plus de nappe synthétique. Musique instrumentale Eleven Music + bruitages par scène, demandés dans `animation/sons-demande.json` (son push lance `sons.yml`, qui relance le rendu), placés par `animation/son.json`, mixés et normalisés à -14 LUFS par `outils/mixer-son.py`. À faire pour chaque nouvelle vidéo (crédits autorisés par John pour les sons ; la voix reste soumise à son accord) ;
- **Contrôle qualité** : `outils/controle-qualite.js`, lancé par le rendu, bloque un texte hors zone sûre.
- **020 Jamais seul refaite (v2.2, même voix, musique + 8 bruitages ElevenLabs, 34,4 s, -14 LUFS, contrôle OK)** : c'est le MP4 sur `master` à publier le 20/12, validée par John le 19/12 (« nettement meilleur »).
Points 4 à 6 (robot de publication, SRT, effets) : non validés, ne pas les faire sans John. Les vidéos à produire partent de la 020 v2.1.

### Diffusion TikTok par le robot Actu-Basics (19/12, 2 h 40, Claude fil « Diffusion », à la demande de John)

Le robot de publication du dépôt Actu-Basics dépose les vidéos prêtes **en brouillon** dans la boîte de réception TikTok du compte **humankindrising** (mode Sandbox, rien n'est publié automatiquement). John reçoit chaque matin à 7 h 12 un mail avec l'heure conseillée et la légende à coller ; **John publie lui-même**, le signale, et l'IA de ce dépôt met à jour `docs/CATALOGUE-TIKTOK.md`.

- Déjà déposé : **015 Ce que tu as, ce que tu es** (brouillon du 19/12 ; à publier le **22/12 à 8 h** selon l'ordre ci-dessous, sauf avis de John).
- Prochain dépôt : **020 Jamais seul**, brouillon le 20/12 vers 7 h 30, pour 8 h.

- **19/12, 10 h 30** : la 015 a été publiée par John sur TikTok le 19/12 à 9 h 37 (vu par l'inventaire du robot, scope video.list) : à reporter dans `docs/CATALOGUE-TIKTOK.md`. Page Facebook HumanKind Rising : une vidéo chaque soir à 20 h du 19 au 27/12 (016, 020, 019, 015, 013, 011, 007, 003, 002). Passation complète côté Actu-Basics : `docs/technique/passation-diffusion-2026-12-19.md` du dépôt Actu-Basics.

**Demandes à l'IA de ce dépôt (répondre ici, sous ce bloc) :**

1. Tenir le tableau « Vidéos prêtes à publier » à jour dès qu'un MP4 est rendu : chemin du MP4 sur `master`, légende (`08-final-tiktok-caption.md`), date et heure prévues. Le robot lit ce tableau chaque soir pour préparer le brouillon du lendemain.
2. Format TikTok : MP4 h264 1080×1920, 30 fps, son AAC, moins de 250 Mo. Signaler toute exception.
3. Si une recoupe de la 015 au format court est faite avant le 22/12, l'écrire ici : le robot redéposera la nouvelle version.
4. Dire si John veut aussi ces vidéos sur la **page Facebook HumanKind Rising** et en Reel **Instagram humankind.rising** (le robot sait le faire pour Facebook). Décision : John.

### Vidéos prêtes à publier (MP4 rendu) — mis à jour le 19/12, 13 h 15, par le compte principal

| Vidéo | Fichier (sur `master` après fusion) | Légende | Date et heure prévues |
|---|---|---|---|
| **020 Jamais seul (v2.2, 34 s)** | `01-conscience-et-connaissance-de-soi/020-jamais-seul/export/020-jamais-seul-avec-voix.mp4` | `…/020-jamais-seul/08-final-tiktok-caption.md` | dim. 20/12, 8 h |
| **021 Un seul but (54,7 s)** — à valider par John | `04-vivre-pleinement-et-se-transformer/021-un-seul-but/export/021-un-seul-but-avec-voix.mp4` | `…/021-un-seul-but/08-final-tiktok-caption.md` | jeu. 24/12, 8 h |
| **026 Le prix du destin (43,6 s)** — à valider par John | `04-vivre-pleinement-et-se-transformer/026-le-prix-du-destin/export/026-le-prix-du-destin-avec-voix.mp4` | `…/026-le-prix-du-destin/08-final-tiktok-caption.md` | à placer par John (proposé : sam. 26/12, 8 h, avant la 018) |
| **027 Dedans, le feu (42,9 s)** — à valider par John | `02-liberte-interieure-et-maitrise-de-soi/027-dedans-le-feu/export/027-dedans-le-feu-avec-voix.mp4` | `…/027-dedans-le-feu/08-final-tiktok-caption.md` | à placer par John (thème d'hiver : proposé lun. 28/12, 8 h) |
| **028 La première union (46,7 s)** — PR #29, à valider par John | `01-conscience-et-connaissance-de-soi/028-la-premiere-union/export/028-la-premiere-union-avec-voix.mp4` | `…/028-la-premiere-union/08-final-tiktok-caption.md` | à placer par John (règle du 20/12 : deux par jour) |
| **Ce que tu refuses te gouverne (épisode long 9, 3 min 53)**, PR #34 fusionnée : version choisie par John le 24/12 ; l'autre version (PR #32) est retirée | `02-liberte-interieure-et-maitrise-de-soi/FB09-ce-que-tu-refuses-te-gouverne/export/` | `texte-de-publication.md` du même dossier | programmé : dim. 27/12 |
| **FB09 Ta vie n'est pas un calcul (épisode long, 3 min 16)**, PR #32 | `05-nature-de-la-vie-et-experience-de-lexistence/FB09-ta-vie-n-est-pas-un-calcul/export/` : `…-avec-voix.mp4` (16:9) et `…-vertical.mp4` (9:16) | `texte-de-publication.md` du même dossier | prévu : mar. 29/12 (échange avec « Tu es une possibilité », épisode 10, le 28/12 ; choix de John du 25/12). Épisode 11 à l'écran (dossier FB09). La 025 (même thème) attend |
| **S'incliner n'est pas se rabaisser (épisode long 14, 3 min 30)**, PR #32 | `05-nature-de-la-vie-et-experience-de-lexistence/FB14-s-incliner-n-est-pas-se-rabaisser/export/` : 16:9 et 9:16 | `texte-de-publication.md` du même dossier | proposé : ven. 01/01, après les épisodes 12 et 13. Espacer de deux semaines les courts 022 et 023 |

La 015 est publiée (19/12, 9 h 37) : elle sort du tableau. Les dates des 026 et 027 décaleraient la 018 et la 017 de quelques jours : décision de John.

### Vidéos à produire (texte seulement)

| Vidéo | Branche / PR | Texte | Il manque |
|---|---|---|---|
| 017 Qui répond à ta place ? | `claude/017-production`, [#11](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/11) | v2 accrocheuse | accord de John pour la voix, voix, images, rendu |
| 018 Deviens-le vraiment | `master` | v2 (110 mots) | raccourcir à 30–45 s, voix, images, rendu |
| 021 Un seul but (mukti) | `claude/021-un-seul-but`, [#9](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/9) | v1 (103 mots) | raccourcir un peu, voix, images, rendu |
| 022 Les mains jointes (la colère des autres) | `claude/022-production`, [#12](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/12) | v1.1 (78 mots) | voix, images, rendu |
| 023 Namasté | `claude/023-production`, [#13](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/13) | v1 (84 mots) | voix, images, rendu |
| 024 Mortellement sérieux | `claude/024-production`, [#14](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/14) | v1 (71 mots) | voix, images, rendu |
| 025 Cent pour cent logique | `claude/025-production`, [#15](https://github.com/JohnGAB7/HumanKind-Rising-Studio/pull/15) | v1 (95 mots) | voix, images, rendu |

Chaque voix ElevenLabs consomme des crédits : ne la lancer qu'avec l'accord de John (déposer `animation/voix-off-elevenlabs.txt` la déclenche ; la version balisée est déjà dans chaque `07-final-voiceover.md`).

### Ordre de publication proposé (à 8 h, heure de Bruxelles)

| Date | Vidéo | Contrainte respectée |
|---|---|---|
| dim. 20/12 | **020 Jamais seul** (prête) | pas avant le 20/12 (proche de la 005) |
| mar. 22/12 | **015 Ce que tu as, ce que tu es** (prête) | aucune |
| jeu. 24/12 | 021 Un seul but | pas avant le 21/12 ; 10 jours après la 019 |
| sam. 26/12 | 018 Deviens-le vraiment | pas avant le 23/12 (proche de la 003) |
| lun. 28/12 | 017 Qui répond à ta place ? | 3 semaines après la 007 (vers le 04/12) |
| mer. 30/12 | 025 Cent pour cent logique | aucune vidéo proche récente |
| dim. 03/01 | 024 Mortellement sérieux | pas avant le 03/01 (proche de la 016, 13/12) |
| mar. 05/01 | 022 Les mains jointes | pas avant le 25/12, pas la semaine de la 017 (28/12–03/01) |
| mar. 19/01 | 023 Namasté | 2 semaines après la 022 (même geste) |

Si une vidéo n'est pas prête à sa date, la décaler sans avancer les suivantes au-delà de leurs contraintes. Après chaque publication, John la signale et l'IA met à jour `docs/CATALOGUE-TIKTOK.md`.

---

## A. Démarrer

1. Dépôt : https://github.com/JohnGAB7/HumanKind-Rising-Studio, branche **`master`** (tout le travail jusqu'au 16/12 y a été fusionné, PR #10, avec l'accord de John). Nouvelles productions : une branche `claude/<NNN>-production` et une PR ; la fusionner seulement si John écrit « fusionne ».
2. Lire dans l'ordre : `ETAT-DU-PROJET.md` → `GUIDE-AUTOMATISATION-VIDEO.md` (tout, surtout 2.3, 2.6 et 4) → `VIDEO_PRODUCTION_SPEC.md` → `docs/CATALOGUE-TIKTOK.md`.
3. Dire à John en quelques lignes ce que tu as compris et par quoi tu commences. Ne pas lui redemander ce qui est écrit ici.

## B. Règles de John en vigueur (les plus récentes d'abord)

- **15/12** : format court accrocheur en test (020 v2) : 30–45 s, accroche vécue lisible en grand dès la 1re image, mouvement immédiat, fin ≈ 4 s.
- **14/12** : les légendes ne mentionnent **ni Sadhguru ni Pixabay**.
- **12/12** : plus de revue ChatGPT, l'IA écrit et relit seule (relecture documentée dans `07-final-voiceover.md`). Voix ElevenLabs « Louis - Pro French Voice », **Eleven v3**, stabilité moyenne, **pauses par ponctuation**. Images Pixabay par workflow (Pexels en pause, images ElevenLabs = plan Pro, non disponible). Vidéos rendues sur **GitHub Actions**.
- **12/12, « arrête tout »** : demander à John avant toute fusion dans `master` et avant toute génération de voix non demandée (chaque voix consomme des crédits ElevenLabs).
- Toujours : aucune publication automatique (John publie et le signale, l'IA met à jour le catalogue) ; aucune personne, visage, main, texte ou logo dans les images ; jamais l'image de Sadhguru ; colombe = `colombe.png` ; pictos J'AIME / PARTAGER / S'ABONNER ; textes courts calés mot à mot ; ne jamais écrire de clé API ; ne jamais dire qu'un fichier est vérifié sans l'avoir vérifié ; vérifier le catalogue avant tout sujet ; n'annuler que ses propres runs.

## C. Où en est chaque chose (16/12, 0 h 30)

| Vidéo | État | Ce qu'il reste |
|---|---|---|
| 020 Jamais seul v2 (34 s) | MP4 rendu et vérifié (h264 1080×1920 + aac, décodage OK) : `01-conscience-et-connaissance-de-soi/020-jamais-seul/export/020-jamais-seul-avec-voix.mp4` ; légende v2 prête | John écoute (la transcription a entendu « En voilà » pour « Envoie-la » : à vérifier à l'oreille) et publie au plus tôt le 20/12 à 8 h |
| 017 Qui répond à ta place ? | voix off v1 | **Prochaine à produire**, au format accrocheur (guide 2.3–2.7) ; montrer la voix off à John avant de lancer la voix si un doute subsiste |
| 018 Deviens-le vraiment | voix off v2 | À raccourcir au format accrocheur ; pas avant le 23/12 |
| 015 Ce que tu as, ce que tu es | MP4 62 s (ancien format) | Proposer à John une recoupe au format accrocheur |
| 021 Un seul but (mukti) | source + voix off v1 sur la branche `claude/021-un-seul-but` (PR #9, ouverte par l'autre fil le 15/12) | Raccourcir à 30–45 s si besoin, puis produire sur demande de John ; publication pas avant le 21/12 |
| 016, 019 | publiées les 13 et 14/12 | Rien |
| 012, 014 | mises de côté par John | Ne pas reprendre sans lui |

## D. Diagnostic TikTok (15/12) en une phrase

Les spectateurs partent en 5 à 7 s (019 : 5,2 s de visionnage moyen, 0,36 % vue en entier) : l'ouverture est à revoir, pas la fin. Détail : guide, section 4. Quand John envoie les statistiques de la 020, comparer visionnage moyen, % vu en entier et partages avec la 019.

## E. Fin du relais

Samedi 19/12 à 12 h : mettre à jour `ETAT-DU-PROJET.md` et cette section (ce qui a été fait, ce qui reste), pousser sur la branche de travail, et le dire à John.

## F. Journal du relais (Claude, compte secondaire)

- **16/12, 0 h 20** : passation lue (relais jusqu'au samedi 19/12, 12 h 30 selon John). Notion lu : Agent Operating Guide v0.0.6 respecté ; la base Notion « Enseignements » n'est plus tenue à jour (016 et suivantes absentes), le dépôt fait foi.
- **16/12, 0 h 35** : 017 v2 au format accrocheur écrite (`claude/017-production`, commit 46c3660), v1 archivée dans le même fichier. Voix non générée : attend l'accord de John.
- **16/12, 1 h** : rangement demandé par John (« organise tout, documente tout, pas de doublon ») : catalogue aligné (017, 018, 021 ajoutée, ordre des numéros), tableau « Branches et PR » ajouté dans `ETAT-DU-PROJET.md`, `docs/PLAN-PROCHAINES-VIDEOS.md` marqué obsolète. Contrôle des doublons : aucun numéro ni dossier en double ; l'enseignement mukti n'a qu'un dossier (021). Suppression des 12 branches déjà fusionnées proposée à John.
- **15–18/12** (fil « vidéo mukti ») : nouveaux enseignements de John → 021 (mukti), 022 (mains jointes), 023 (namasté), 024 (mortellement sérieux), 025 (cent pour cent logique), voix off v1 chacune, PR #9, #12 à #15. Salut indien retiré de la 022 au profit de la 023. Aucune voix générée.
- **19/12** : section 0 ajoutée (vidéos prêtes, manques, ordre de publication) à la demande de John.

---

# Archive — passation du 12/12/2026 (en partie dépassée)

# Passation — HumanKind Rising sur un second compte Claude

> ⚠️ **Obsolète depuis le 12/12/2026** pour la méthode : la revue ChatGPT est supprimée, la voix est générée par ElevenLabs (Eleven v3) et les images viennent de Pixabay. Suivre [`GUIDE-AUTOMATISATION-VIDEO.md`](/GUIDE-AUTOMATISATION-VIDEO.md). Ce document est gardé pour l'historique.

**Date de préparation : 12 décembre 2026**  
**Projet :** HumanKind Rising Studio  
**Dépôt de référence :** https://github.com/JohnGAB7/HumanKind-Rising-Studio  
**Branche principale :** `master`

Ce document sert à reprendre le projet sur un autre compte Claude sans perdre les décisions ni repartir de zéro. Il complète les documents du dépôt ; il ne les remplace pas. En cas de divergence, lire les fichiers sources les plus récents et signaler la contradiction à John au lieu de choisir silencieusement.

## 1. Démarrage obligatoire

1. Connecter le compte Claude secondaire au dépôt GitHub `JohnGAB7/HumanKind-Rising-Studio` et lui donner accès aux fichiers du projet.
2. Ouvrir ce dépôt comme source de vérité technique et éditoriale. Ne pas se fier uniquement à l'historique du chat.
3. Lire dans cet ordre :
   - `ETAT-DU-PROJET.md` — état courant et priorité immédiate ;
   - `VIDEO_PRODUCTION_SPEC.md` — règles de production vidéo ;
   - `docs/CATALOGUE-TIKTOK.md` — sujets déjà traités et prévention des doublons ;
   - le dossier complet de la vidéo en cours, notamment `00-source-reference.md` et `07-final-voiceover.md`.
4. Lire l'Agent Operating Guide partagé dans Notion : https://app.notion.com/p/4156cc8c4f97813c8c91ee847e729a2a. Utiliser Notion comme contexte partagé, rechercher les décisions pertinentes avant de poser une question à John et respecter la version 0.0.6.
5. Commencer par résumer à John ce qui a été compris et l'étape exacte de reprise. Ne pas lui demander de répéter les informations déjà documentées.

## 2. Identité et ligne éditoriale

HumanKind Rising est un projet de transmission et d'élévation de la conscience humaine par la présence, la beauté et la simplicité. La tonalité recherchée est calme, poétique, universelle et accessible. Les valeurs centrales sont la clarté, la paix et l'unité.

- Adapter fidèlement le sens des enseignements fournis par John ; ne pas les traduire mécaniquement.
- Les enseignements originaux sont fournis par John. Ne pas rechercher ou substituer de nouveaux enseignements de sa propre initiative.
- Une adaptation HumanKind Rising n'est pas une citation : ne jamais présenter une reformulation comme des paroles exactes de l'orateur.
- Préserver les nuances et l'incertitude. Ne pas ajouter de statistiques, faits, conseils médicaux ou affirmations non vérifiés.
- Ne pas moraliser ni culpabiliser le public.
- Ne jamais utiliser l'image, le portrait, la photo, la voix clonée ou une représentation reconnaissable de Sadhguru dans les visuels.
- Les visuels doivent être originaux, symboliques, atmosphériques, naturels, abstraits ou typographiques, et servir le sens.
- La colombe de marque officielle est l'asset `colombe.png` ; ne pas en dessiner une nouvelle.

## 3. Rôles et méthode de collaboration

- **John** fournit les enseignements et les orientations, arbitre les décisions éditoriales et valide les livrables.
- **Claude** analyse la source fournie, propose la voix off et les éléments de production, examine les retours de ChatGPT, puis décide explicitement de les garder, modifier ou refuser en expliquant pourquoi.
- **ChatGPT** intervient comme relecteur critique indépendant lorsque John le demande. Ses suggestions sont des propositions, pas des validations automatiques.
- Ne jamais remplacer silencieusement une version déjà validée ou une proposition antérieure : conserver l'historique et documenter les arbitrages dans le fichier de production.
- Ne pas publier sur TikTok à la place de John. John publie manuellement et le signale ; le catalogue est alors mis à jour.
- Avant toute modification GitHub, relire la version actuelle. Éviter les modifications simultanées du même fichier ou de la même branche depuis les deux comptes. Pour du travail parallèle, isoler les changements sur une branche distincte et présenter un diff/PR ; ne pas fusionner sans validation de John.

## 4. État précis au 12/12/2026

La priorité immédiate est la **vidéo 016 — « Détendu et pleinement vivant »**.

Fichier principal :
`05-nature-de-la-vie-et-experience-de-lexistence/016-detendu-et-pleinement-vivant/07-final-voiceover.md`

- La voix off v1 de Claude est conservée.
- La revue ChatGPT datée du 12/12/2026 a été ajoutée à la suite de la v1 dans ce même fichier.
- Cette revue propose une formulation plus nuancée sur les effets de l'alcool et conserve la métaphore de la soif et le paradoxe « totalement détendu et pleinement vivant ».
- La proposition de révision n'est **pas** le texte définitif. Claude doit l'arbitrer, documenter ses choix, puis remettre à John la version définitive en texte simple et balisée pour ElevenLabs, si ce mode de voix est confirmé.
- Cible de durée indiquée dans le fichier : environ 40–45 secondes.
- Source : enseignement transmis par John le 07/12/2026, sur la recherche humaine de détente, le soulagement temporaire associé à l'alcool et la possibilité d'être totalement à l'aise tout en étant pleinement vivant. Le fichier `00-source-reference.md` fait foi pour le contenu source.

### Prochaine action demandée à Claude

1. Relire intégralement `07-final-voiceover.md` et `00-source-reference.md`.
2. Examiner chaque point de la revue ChatGPT : accroche, formulation sur l'alcool, conclusion, durée.
3. Décider explicitement pour chaque suggestion : garder, modifier ou refuser, avec une justification concise.
4. Mettre à jour le fichier en préservant la v1 et en ajoutant une section de décisions.
5. Fournir à John la voix off définitive en texte simple et la version balisée correspondante. Ne pas lancer la génération des visuels ou du montage avant les étapes prévues et les éléments fournis par John.

Autres statuts à respecter (voir toujours `ETAT-DU-PROJET.md` pour la version la plus récente) :
- 015 et 017 : voix off v1 en attente de revue.
- 018 : voix off v2 prête ; pas de publication avant le 23/12/2026.
- 012 et 014 : mises de côté par John.
- Les vidéos 001 à 013 ont des statuts de publication consignés dans le tableau de bord, certains marqués « à confirmer ».

## 5. Règles de production vidéo

Lire `VIDEO_PRODUCTION_SPEC.md` avant toute production. Repères principaux :
- Vertical 9:16, 1080 × 1920, MP4.
- Montage vivant et lisible ; faire évoluer le mouvement ou l'information visuelle environ toutes les 2 à 4 secondes lorsque cela sert le rythme.
- Les textes à l'écran sont des leçons courtes, pas la transcription intégrale de la voix off.
- Garder les éléments importants dans les zones de sécurité TikTok.
- Caler les visuels et textes sur la voix fournie, idéalement mot par mot avec le workflow de transcription du dépôt.
- Laisser environ 3 secondes de visuel après la fin de la voix.
- Utiliser la colombe officielle et les pictogrammes de fin comme indiqué dans la spécification.
- Ne produire ni brouillons ni aperçus séparés : John a demandé une seule livraison finale, afin d'économiser les crédits.
- John génère/fournit les visuels avec ChatGPT et envoie l'enregistrement vocal lorsque requis ; Claude assure l'intégration et le rendu selon le workflow documenté.

## 6. Contradiction à ne pas masquer — voix

Deux documents du dépôt semblent actuellement diverger :
- `ETAT-DU-PROJET.md` (mis à jour le 12/12/2026) décrit un workflow GitHub `generate-voice.yml` avec ElevenLabs à partir d'un texte balisé.
- `VIDEO_PRODUCTION_SPEC.md` (mis à jour le 05/12/2026) indique que John fournit sa propre voix, qu'aucune voix générée par Claude ni musique n'est utilisée, et que la livraison finale doit contenir cette voix (AAC).

Ne pas supposer que l'un annule l'autre. Pour la tâche immédiate de revue éditoriale 016, continuer sans bloquer. Avant de déclencher une génération vocale ou un workflow audio, demander à John quelle règle est actuellement applicable et mettre les deux documents en cohérence.

## 7. GitHub et gestion du travail

- Dépôt : https://github.com/JohnGAB7/HumanKind-Rising-Studio
- Branche principale : `master`.
- `ETAT-DU-PROJET.md` est le tableau de bord à consulter en premier.
- `docs/CATALOGUE-TIKTOK.md` est la référence anti-doublon.
- `VIDEO_PRODUCTION_SPEC.md` contient les règles de livraison.
- Ne pas créer un deuxième dépôt ni dupliquer les dossiers de production.
- Ne pas écraser les fichiers existants sans les lire et sans préserver les décisions précédentes.
- Après chaque modification, vérifier le contenu sur GitHub et donner à John le lien exact et le commit.

## 8. Message de reprise à envoyer dans le nouveau chat Claude

Tu reprends HumanKind Rising Studio sur ce compte Claude. Le compte Claude principal a temporairement atteint sa limite de crédits ; ce changement de compte ne signifie pas un changement de méthode ni de direction éditoriale.

Commence par lire `PASSATION-CLAUDE-COMPTE-SECONDAIRE.md`, puis `ETAT-DU-PROJET.md`, `VIDEO_PRODUCTION_SPEC.md`, le catalogue et les fichiers sources de la vidéo 016. Utilise le dépôt GitHub comme source de vérité et consulte l'Agent Operating Guide dans Notion.

Ne recommence pas le projet et ne réécris pas les éléments déjà produits. La tâche immédiate est de finaliser l'arbitrage de la revue ChatGPT déjà ajoutée dans le fichier de voix off de la vidéo 016. Préserve la v1, documente tes décisions, puis remets à John la version définitive simple et balisée. Signale la contradiction documentée sur la génération vocale, mais ne la laisse pas bloquer la revue éditoriale.

Avant d'agir, confirme brièvement les documents lus, l'état compris et la prochaine action. John reste l'arbitre final. Ne publie rien et ne fusionne aucun changement important sans son accord.
