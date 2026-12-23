# Tâches à reprendre — HumanKind Rising (24/12/2026)

Liste déposée par Claude (compte principal, fil « Produire les vidéos HumanKind Rising »), à la demande de John (23/12, 0 h 36). Elle vaut pour toute IA qui reprend ce dépôt. Avant toute tâche, lire `ETAT-DU-PROJET.md`, la section 0 de `PASSATION-CLAUDE-COMPTE-SECONDAIRE.md` et `GUIDE-AUTOMATISATION-VIDEO.md`.

## Règles en vigueur (rappel)

- **Stock** (John, 20/12) : deux publications par jour. On ne produit que si le stock de vidéos prêtes (rendues, non publiées) descend à 10 ou moins. **Compter le stock avant de produire.**
- **Doublons** (John, 21/12) : avant toute production, vérifier `docs/CATALOGUE-TIKTOK.md` et les épisodes longs FB01 à FB07.
- **Rendus sur GitHub Actions uniquement**, jamais en local, pour économiser les crédits.
- **Voix ElevenLabs** : uniquement avec l'accord de John, demandé dans son fil. Sons et musique ElevenLabs : autorisés.
- **Fusion dans `master`** seulement sur le « fusionne » de John, avec `[skip ci]` dans le titre de la fusion.
- **Aucune publication par l'IA.** Le robot du dépôt Actu-Basics dépose les brouillons TikTok et publie Instagram, Facebook et YouTube. Côté publication, ce dépôt ne fait que tenir le tableau « Vidéos prêtes à publier ».
- Légendes : jamais de mention de Sadhguru ni de Pixabay. Aucun visage identifiable. Aucune citation : uniquement des adaptations originales.

## Tâches, par ordre de priorité

1. **Ne PAS programmer les épisodes longs sur YouTube.** John (23/12) : c'est déjà fait par le robot d'Actu-Basics. Traces : lots quotidiens `lot-2026-12-2N-youtube-hkr-anglais` du dépôt Actu-Basics. FB02 https://youtu.be/_5i0-o-SX0E (21/12), FB03 https://youtu.be/7FTJK5yX5yI (22/12), FB04 https://youtu.be/b0XF0feMfN4 (23/12), tous à 19 h. Facebook : lot `2026-12-20-humankind-longues` (FB01 à FB07, 19 h, du 20 au 26/12). Pour éviter les doublons, ne toucher à rien côté robot.
2. **PR #27** (épisodes longs FB01 à FB07, `docs/BANQUE-ENSEIGNEMENTS.md`, provenance de la 026) : la garder fusionnable (fusionner `master` dedans en cas de conflit), puis demander à John son « fusionne ». Elle porte la banque d'enseignements S01 et S02, indispensable pour la suite.
3. **Mettre à jour `docs/CATALOGUE-TIKTOK.md` et `ETAT-DU-PROJET.md`** avec ce qui est réellement publié depuis le 19/12 : 020 v2.2 (TikTok le 20/12 au matin, publiée par John), épisodes longs FB01 à FB07, et les courts 021, 026, 027 et 028 s'ils sont sortis. Source : l'inventaire du robot Actu-Basics (`publication.yml` avec `verifier=true`, lu par le fil Diffusion) ou John. Ne jamais deviner une date.
4. **Compter le stock HumanKind.** Le 24/12, le stock prêt est très bas : courts 021, 026, 027, 028 (moins ceux déjà publiés) et épisodes longs FB05 à FB07, programmés jusqu'au 26/12. Il est sous 10, donc la production reprend.
5. **Produire S02 « Ce que tu refuses te gouverne »** (prioritaire, thème le plus neuf), format court accrocheur de 30 à 45 s, sur le gabarit 020 v2.2 / 028. Source et angle dans `docs/BANQUE-ENSEIGNEMENTS.md` (branche de la PR #27). Étapes : dossier `NNN-…` (numéro libre suivant, 029), source et analyse, voix off (relecture documentée dans `07-final-voiceover.md`), légende, images Pixabay, **accord de John pour la voix**, sons ElevenLabs, animation, contrôle qualité, rendu, puis PR.
6. **Terminer les courts déjà écrits**, dans cet ordre, en vérifiant d'abord les doublons :
   - 017 « Qui répond à ta place ? » (voix off v2 prête, branche `claude/017-production`) ;
   - 018 « Deviens-le vraiment » (à raccourcir au format accrocheur) ;
   - 022 à 025 (PR #12 à #15, voix off v1 seulement). Attention : la 022 « Les mains jointes » reprend le geste des mains jointes de la 028 « La première union ». Proposer à John de la fusionner avec la 028, de changer d'angle ou de la retirer.
7. **S01** (« Une relation peut échouer. Ton amour, non. ») : **pas avant la mi-janvier**, pour s'éloigner de FB04 « Aimer n'est pas posséder ».
8. Après chaque vidéo rendue : ajouter une ligne au tableau « Vidéos prêtes à publier » de `PASSATION-CLAUDE-COMPTE-SECONDAIRE.md` (chemin du MP4 sur `master`, légende, date proposée), puis signaler la nouveauté sur l'issue #88 du dépôt Actu-Basics pour que le fil Diffusion la programme.

## Pièges connus

- `fetch-images.yml` écrase `candidats/credits.json` avec la dernière recherche : fusionner les crédits à la main.
- Pixabay limite le débit : un fichier de 19 octets « Rate limit exceeded » n'est pas une image. Le supprimer et relancer plus tard.
- Pousser un fichier `animation/**` relance le rendu : annuler seulement les rendus qu'on a soi-même lancés.
- Whisper entend souvent « En voilà » pour « Envoie-la » : ne pas corriger la voix, seulement les temps.
