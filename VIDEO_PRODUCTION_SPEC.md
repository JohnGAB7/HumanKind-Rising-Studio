# Spécification vidéo TikTok

- Format vertical 9:16, cible 1080 × 1920, MP4 H.264.
- Durée communiquée par John avant chaque production.
- Toujours laisser **quelques secondes de visuel (≈ 3 s) après la fin de la voix off** : la vidéo dure la voix + ≈ 3 s (consigne de John, 22/11/2026).
- Voix off : générée avec ElevenLabs (voir la règle du 12/12/2026 ci-dessous). Pas de musique.
- Textes écran : uniquement des leçons courtes issues de l'adaptation HumanKind Rising ; jamais la transcription intégrale de la voix off.
- Montage vivant : travellings, panoramiques, zooms, parallax, changements de plans, animation typographique, transitions et évolution de la lumière.
- Éviter les images fixes prolongées. Faire évoluer mouvement ou information visuelle environ toutes les 2 à 4 secondes lorsque cela sert le rythme, sans règle mécanique.
- Garder les éléments importants dans les zones de sécurité TikTok.
- Vérifier durée, résolution, codec, FPS, présence et calage de la piste voix (AAC), lisibilité, orthographe et lecture complète.

## Consigne de John (02/12/2026) — économie de crédits
- Ne plus produire de brouillons, d'aperçus ni de version silencieuse séparée.
- Attendre l'enregistrement de la voix off de John, puis livrer **une seule vidéo définitive avec la voix off** (H.264 + AAC), calée sur cet enregistrement, avec quelques secondes de visuel après la fin de la voix.
- Cette consigne remplace, pour la livraison, la règle « aucune piste audio ». Pas de musique. *(Source de la voix : remplacée par la règle du 12/12/2026 ci-dessous.)*

## Règles de John du 03/12/2026 (vidéo 011)

- **Signature** : toujours la colombe de la marque (`colombe.png`, l'émoji 🕊️ de la 003), jamais une colombe dessinée par Claude.
- **Appel final** : afficher les pictogrammes j'aime, partager et s'abonner comme dans la 003, même si la voix ne dit pas « like ».
- **Calage** : voix, textes et images alignés mot par mot. Le workflow `transcribe-voice.yml` produit `animation/voix-off-mots.json` (temps de chaque mot) dès que `voix-off.mp3` est déposé ; on cale l'animation sur ce fichier.
- **Visuels** : on n'utilise pas forcément toutes les images ; priorité à l'impact. Les visuels en plus peuvent servir après la voix, pour l'appel et la signature, sans casser l'alignement.

## Règle de John du 04/12/2026

- Le **texte final** de la voix off (simple et balisé pour ElevenLabs) n'est donné à John **qu'après la revue de ChatGPT**. Claude examine cette revue (garder, modifier, refuser, en argumentant), puis livre la version définitive.
- Le catalogue `docs/CATALOGUE-TIKTOK.md` est la référence anti-doublon : on ne retourne pas sur TikTok pour vérifier un sujet. John signale ses publications et Claude met le catalogue à jour.
- Les commentaires GitHub déjà traités sont **supprimés** une fois les décisions reportées dans les fichiers (`07-final-voiceover.md`, tableau « Décisions après la revue »), pour que ChatGPT ne les réanalyse pas. Une seule note d'état reste sur la PR ouverte. Archive des commentaires supprimés : dossier du projet `archives/`.

## Règle de John du 12/12/2026 — voix ElevenLabs

- La voix off est **générée avec ElevenLabs** à partir de la version balisée définitive. Cette règle remplace la mention « voix fournie par John » des consignes du 02/12 et du 05/12.
- Workflow : `.github/workflows/generate-voice.yml`. Les secrets `ELEVENLABS_API_KEY` et `ELEVENLABS_VOICE_ID` sont configurés par John.
- La génération est lancée **uniquement quand John la demande** pour une vidéo dont il a validé le texte. Attention : déposer `animation/voix-off-elevenlabs.txt` déclenche automatiquement le workflow, donc ce fichier n'est déposé qu'avec l'accord de John.
- Si John envoie lui-même un MP3 (`animation/voix-off.mp3`), on l'utilise à la place.
- Ensuite : `transcribe-voice.yml` (calage mot à mot), puis rendu final H.264 + AAC. Toujours pas de musique.


## Règle de John du 12/12/2026 — chaîne automatique

- La revue ChatGPT est supprimée : Claude analyse la source, écrit la voix off, fait une relecture critique documentée dans `07-final-voiceover.md` et produit la vidéo de façon autonome. John reste responsable final et publie lui-même.
- Voix : ElevenLabs, voix « Louis - Pro French Voice - Narrative, warm, calm », **modèle Eleven v3** (`generate-voice.yml`, secrets `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID`). Pauses par ponctuation (choix de John du 12/12) : un `<break>` d'au moins 0,7 s devient un saut de paragraphe, les plus courts sont retirés.
- Mode d'emploi complet : `GUIDE-AUTOMATISATION-VIDEO.md`.
- Images : Pixabay (`fetch-images.yml`, secret `PIXABAY_API_KEY`) : 4 candidates par visuel dans `animation/candidats/`, Claude choisit, crédits dans `credits.json` uniquement. Pexels est en pause ; l'API images d'ElevenLabs demande le plan Pro.
- Légende (`08-final-tiktok-caption.md`) : ne mentionner ni l'intervenant source (ex. Sadhguru) ni Pixabay (décision de John du 14/12/2026). La provenance reste dans `00-source-reference.md` et `credits.json`.
- Ouverture (constat TikTok du 15/12) : la question d'accroche est lisible en grand dès la 1re image, avec un mouvement immédiat ; vidéo de 30 à 45 s ; fin (pictos + signature) d'environ 4 s. Voir `GUIDE-AUTOMATISATION-VIDEO.md`, section « Format court accrocheur ».
