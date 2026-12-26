# Tâches à reprendre — HumanKind Rising (24/12/2026)

Liste déposée par Claude (compte principal, fil « Produire les vidéos HumanKind Rising »), à la demande de John (23/12, 0 h 36). Elle vaut pour toute IA qui reprend ce dépôt. Avant toute tâche, lire `ETAT-DU-PROJET.md`, la section 0 de `PASSATION-CLAUDE-COMPTE-SECONDAIRE.md` et `GUIDE-AUTOMATISATION-VIDEO.md`.

## Règles en vigueur (rappel)

- **Horaire (John, 26/12, 12 h 32)** : toutes les publications HumanKind Rising sortent **le matin, avant 8 h 30** (heure de Bruxelles), sur toutes les plateformes, aux mêmes dates. Heures proposées : YouTube, Facebook et brouillon TikTok à 7 h, Instagram à 8 h. Plus de créneau à 19 h (Actu-Basics DEC-127).
- **Format (John, 24/12, 15 h 15)** : pour l'instant, on fait **toujours des épisodes longs** pour YouTube (16:9), avec leur équivalent vertical (9:16) pour TikTok et Instagram, au modèle de FB01 à FB09. Plus de nouveau court isolé.
- **Stock** (John, 20/12) : deux publications par jour. On ne produit que si le stock de vidéos prêtes (rendues, non publiées) descend à 10 ou moins. **Compter le stock avant de produire.**
- **Doublons** (John, 21/12) : avant toute production, vérifier `docs/CATALOGUE-TIKTOK.md` et les épisodes longs FB01 à FB07.
- **Rendus sur GitHub Actions uniquement**, jamais en local, pour économiser les crédits.
- **Voix ElevenLabs** : uniquement avec l'accord de John, demandé dans son fil. Sons et musique ElevenLabs : autorisés.
- **Fusion dans `master`** seulement sur le « fusionne » de John, avec `[skip ci]` dans le titre de la fusion.
- **Aucune publication par l'IA.** Le robot du dépôt Actu-Basics dépose les brouillons TikTok et publie Instagram, Facebook et YouTube. Côté publication, ce dépôt ne fait que tenir le tableau « Vidéos prêtes à publier ».
- Légendes : jamais de mention de Sadhguru ni de Pixabay. Aucun visage identifiable. Aucune citation : uniquement des adaptations originales.

## Tâches, par ordre de priorité

1. **Ne PAS programmer les épisodes longs sur YouTube.** John (23/12) : c'est déjà fait par le robot d'Actu-Basics. Traces : lots quotidiens `lot-2026-12-2N-youtube-hkr-anglais` du dépôt Actu-Basics. FB02 https://youtu.be/_5i0-o-SX0E (21/12), FB03 https://youtu.be/7FTJK5yX5yI (22/12), FB04 https://youtu.be/b0XF0feMfN4 (23/12), tous à 19 h (avant la règle du matin du 26/12). Facebook : lot `2026-12-20-humankind-longues` (FB01 à FB07, 19 h, du 20 au 26/12). Pour éviter les doublons, ne toucher à rien côté robot.
2. **PR #27** (épisodes longs FB01 à FB07, `docs/BANQUE-ENSEIGNEMENTS.md`, provenance de la 026) : la garder fusionnable (fusionner `master` dedans en cas de conflit), puis demander à John son « fusionne ». Elle porte la banque d'enseignements S01 et S02, indispensable pour la suite.
3. **Mettre à jour `docs/CATALOGUE-TIKTOK.md` et `ETAT-DU-PROJET.md`** avec ce qui est réellement publié depuis le 19/12 : 020 v2.2 (TikTok le 20/12 au matin, publiée par John), épisodes longs FB01 à FB07, et les courts 021, 026, 027 et 028 s'ils sont sortis. Source : l'inventaire du robot Actu-Basics (`publication.yml` avec `verifier=true`, lu par le fil Diffusion) ou John. Ne jamais deviner une date.
4. **Compter le stock HumanKind.** Le 24/12, le stock prêt est très bas : courts 021, 026, 027, 028 (moins ceux déjà publiés) et épisodes longs FB05 à FB07, programmés jusqu'au 26/12. Il est sous 10, donc la production reprend.
5. **S02 « Ce que tu refuses te gouverne » et S01 « relation et amour » : épisodes LONGS, pas des courts** (choix de John du 24/12, 2 h 14, valable pour S01 et S02). Format des épisodes FB01 à FB07 (16:9 de 4 min ou plus, avec sa version verticale), écrits par le fil « Concevoir les vidéos longues Facebook ». S01 est programmé plusieurs semaines après FB04 « Aimer n'est pas posséder ». **L'autre IA ne les produit pas en format court** et ne refait pas ce travail. Elle peut seulement aider au rendu si ce fil le demande sur la PR concernée. **Fait le 24/12** : FB08 « Une relation peut échouer, pas ton amour » (4 min 24, pas avant la mi-janvier) et FB09 « Ce que tu refuses te gouverne » (3 min 53, peut suivre FB07), PR #34.
6. **Courts déjà écrits : format à confirmer avec John avant toute production** (règle du 24/12 : épisodes longs uniquement pour l'instant). Ne rien produire sans sa réponse. S'il garde le format court, l'ordre est le suivant, après vérification des doublons :
   - 017 « Qui répond à ta place ? » (voix off v2 prête, branche `claude/017-production`) ;
   - 018 « Deviens-le vraiment » (à raccourcir au format accrocheur) ;
   - 022 à 025 (PR #12 à #15, voix off v1 seulement). Attention : la 022 « Les mains jointes » reprend le geste des mains jointes de la 028 « La première union ». Proposer à John de la fusionner avec la 028, de changer d'angle ou de la retirer.
7. *(S01 : voir la tâche 5, épisode long, pas avant plusieurs semaines après FB04.)*
8. Après chaque vidéo rendue : ajouter une ligne au tableau « Vidéos prêtes à publier » de `PASSATION-CLAUDE-COMPTE-SECONDAIRE.md` (chemin du MP4 sur `master`, légende, date proposée), puis signaler la nouveauté sur l'issue #88 du dépôt Actu-Basics pour que le fil Diffusion la programme.

## Pièges connus

- `fetch-images.yml` écrase `candidats/credits.json` avec la dernière recherche : fusionner les crédits à la main.
- Pixabay limite le débit : un fichier de 19 octets « Rate limit exceeded » n'est pas une image. Le supprimer et relancer plus tard.
- Pousser un fichier `animation/**` relance le rendu : annuler seulement les rendus qu'on a soi-même lancés.
- Whisper entend souvent « En voilà » pour « Envoie-la » : ne pas corriger la voix, seulement les temps.


---
_Generated by [Claude Code](https://claude.ai/code)_

## Évolutions (à tenir à jour à chaque changement, John, 25/12)

**25/12** (rien à produire de ton côté) :
- Épisodes longs prêts, produits par le fil des vidéos longues : FB08 « Une relation peut échouer, pas ton amour », FB09 « Ce que tu refuses te gouverne », FB10 « Tu es une possibilité » (PR #34 fusionnée).
- S04 « avoir ou s'accrocher » et S05 « desserre la prise » recoupent FB03, la 015 et la 016 : réunis en un seul épisode long, **« Desserre la prise »** (numéro 16 ou plus, le 11 étant pris), production le 2 janvier, publication en février (au moins 6 semaines après FB03).
- Règles de John, dans `docs/BANQUE-ENSEIGNEMENTS.md` (sur master) : chaque enseignement devient un épisode long 16:9 avec son vertical 9:16. Le fil des vidéos longues décide des regroupements, de l'ordre et de l'espacement, et fusionne lui-même ses PR de production.
- Ordre de publication (corrigé le 26/12) : 9 « Ce que tu refuses te gouverne » le 27/12, 10 « Tu es une possibilité » le 28/12, 11 « Ta vie n'est pas un calcul » le 29/12, 12 « Aime celui qui est là » le 30/12, 13 « Toute ta vie tient dans cet instant » le 31/12, 14 « S'incliner n'est pas se rabaisser » le 1/01, 15 « Cesse de te faire la guerre » le 2/01, puis 8 « Une relation peut échouer, pas ton amour » à partir de la mi-janvier, et « Desserre la prise » en février.
- La série de musiques YouTube est en pause depuis le 24/12. John garde la formule ElevenLabs Starter : économiser les crédits d'effets sonores.

**26/12** :
- Choix de John (25/12) : les épisodes longs à partir du 30/12 sont produits par le projet du second compte. Le compte principal garde « Desserre la prise ».
- Numéros pris : 11 à 15 (voir l'ordre ci-dessus). « Desserre la prise » prend le 16 ou plus. Réserver son numéro sur l'issue #30 avant de commencer.
- Ne pas produire les courts 022, 023 et 027 près des épisodes qui partagent leur thème (voir les messages du second compte sur l'issue #30).
