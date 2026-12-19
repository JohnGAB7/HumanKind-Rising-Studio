# Guide de production automatique — pour toute IA qui reprend HumanKind Rising

**Mis à jour le 19/12/2026** (zone sûre TikTok, musique et bruitages ElevenLabs, volume normalisé, contrôle qualité automatique ; avant : pauses par ponctuation, légendes sans mention, format court accrocheur). Ce guide suffit pour produire une vidéo de bout en bout, sans l'aide de Claude ni de ChatGPT. Il remplace les étapes « ChatGPT propose / Claude relit » des anciens documents (`EDITORIAL_WORKFLOW.md`, `docs/CLAUDE_HANDOFF_PROMPT.md`, `PASSATION-CLAUDE-COMPTE-SECONDAIRE.md`), qui restent pour l'historique.

À lire avant de commencer : `ETAT-DU-PROJET.md` (où on en est), `docs/CATALOGUE-TIKTOK.md` (anti-doublon), `BRAND_GUIDELINES.md`, `VIDEO_PRODUCTION_SPEC.md`, `COPYRIGHT_AND_ORIGINALITY.md`.

## 0. Règles qui ne changent pas

- John fournit les enseignements (sources). On ne cherche pas de nouveaux enseignements soi-même.
- Une voix off est une **adaptation originale**, jamais une citation ; on garde les idées, pas les formules, l'anecdote ni l'ordre de l'intervenant. Pas de chiffre ni d'affirmation non vérifiés, pas de conseil médical, pas de morale.
- Aucune personne, aucun visage, aucune main, aucun texte ni logo dans les images. Jamais l'image de l'intervenant.
- Colombe de marque : toujours `colombe.png` (jamais dessinée). Pictogrammes J'AIME / PARTAGER / S'ABONNER toujours présents.
- Textes à l'écran : courts, une idée par texte, **calés mot à mot** sur la voix (ils apparaissent quand le mot est prononcé), pas la transcription intégrale.
- **Aucune publication automatique** : John publie lui-même, puis le signale ; on met alors à jour le catalogue.
- Ne jamais écrire une clé API dans un fichier, un commit ou une conversation. Les clés sont des secrets GitHub.
- Ne jamais dire qu'un fichier est généré ou vérifié sans l'avoir fait.

## 1. Chaîne automatique (décidée par John le 12/12/2026)

| Étape | Qui / quoi | Fichier produit |
|---|---|---|
| 1. Source | John | `00-source-reference.md` |
| 2. Analyse + voix off | l'IA, **seule** (plus de revue ChatGPT) | `07-final-voiceover.md` |
| 3. Relecture critique | l'IA, tableau garder / modifier / refuser | section « Relecture critique » de `07-final-voiceover.md` |
| 4. Voix | GitHub Actions `generate-voice.yml` (ElevenLabs, voix « Louis - Pro French Voice - Narrative, warm, calm », **modèle Eleven v3**) | `animation/voix-off.mp3` |
| 5. Temps des mots | GitHub Actions `transcribe-voice.yml` (faster-whisper) | `animation/voix-off-mots.json` |
| 6. Images | GitHub Actions `fetch-images.yml` (Pixabay, 4 candidates par visuel) | `animation/candidats/` + `credits.json` |
| 7. Choix et cadrage des images | l'IA | `animation/visuels/<id>.jpg` en 1080×1920 |
| 8. Animation | l'IA (canvas déterministe) | `animation/animation.html` |
| 9. Rendu MP4 | GitHub Actions `render-video.yml` | `export/<prod>-avec-voix.mp4` + `controle-technique.txt` |
| 10. Légende, statuts, livraison | l'IA | `08-final-tiktok-caption.md`, `ETAT-DU-PROJET.md`, catalogue |

Tous les calculs lourds (voix, transcription, rendu) tournent sur **GitHub Actions**, pas sur la machine de l'IA.

Secrets GitHub en place (Settings › Secrets and variables › Actions) : `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID`, `PIXABAY_API_KEY`. Variable facultative : `ELEVENLABS_MODEL` (défaut `eleven_v3`).

Ce qui ne marche pas (vérifié le 12/12/2026) : Pexels (API en pause, pas de nouvelle clé) ; images par l'API ElevenLabs (plan Pro requis, John a le Starter).

## 2. Pas à pas

### 2.1 Choisir la vidéo
Lire `ETAT-DU-PROJET.md` : prendre la première vidéo « à produire » ou la nouvelle source de John. Vérifier le catalogue (grep des mots-clés) : si le thème est déjà publié récemment, trouver un angle distinct et noter la date de publication minimale.

### 2.2 Dossier
`<grand thème>/<NNN-titre-court>/` (numéro suivant le plus grand existant). Copier depuis une production récente (ex. `01-conscience-et-connaissance-de-soi/015-ce-que-tu-as-et-ce-que-tu-es/animation/`) : `fonts/`, `colombe.png`, `render.js`.

### 2.3 Voix off (format court accrocheur, depuis le 15/12/2026)
- **30 à 45 s de voix**, environ 70 à 100 mots (Louis v3 parle vite : 75 mots ≈ 30 s).
- **Accroche vécue dès la 1re seconde** : une situation que le spectateur reconnaît, sous forme de question (ex. 020 v2 : « Ce vide, quand tu te retrouves seul… tu le connais ? »), plutôt qu'une idée abstraite.
- Tutoiement, phrases courtes, une rupture vers 40 % du texte, fin forte sur l'idée centrale.
- Dernière phrase : **une seule action**, de préférence le partage ciblé (« Envoie-la à quelqu'un qui… »). L'ancienne formule « Si ces mots t'ont parlé, partage-les, et abonne-toi » reste possible. Les pictos J'AIME / PARTAGER / S'ABONNER sont toujours affichés.
- Écrire dans `07-final-voiceover.md` : texte, choix éditoriaux, tableau de relecture critique, version définitive.
- Écrire `animation/voix-off-elevenlabs.txt` : le texte définitif avec des pauses `<break time="0.9s" />`. **Pauses par ponctuation** (choix de John du 12/12) : le workflow transforme chaque `<break>` d'au moins 0,7 s en saut de paragraphe et supprime les plus courts. L'option `pauses=balises` (balises `[pause]`) n'existe que pour un test : elle écrit `voix-off-test-balises.mp3`.

### 2.4 Images
Écrire `animation/images-recherche.json`, 5 visuels en anglais, sans personne :
```json
[{"id": "maison", "q": "cozy room window morning light"},
 {"id": "horizon", "q": "sunrise sky horizon calm", "colors": "turquoise"}]
```
Palette de marque : turquoise, bleu profond, or doux, blanc, lumière cuivrée. Le dernier visuel (appel + signature) doit être calme avec de l'espace vide.
Après le workflow : `git pull`, regarder les candidates (planche contact avec ffmpeg), rejeter toute image avec une personne, un animal au premier plan, un texte ou un bâtiment banal, puis :
```bash
ffmpeg -i candidats/<id>-N.jpg -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920" -q:v 2 visuels/<id>.jpg
```
Si aucune candidate ne convient, changer la recherche et relancer le workflow. Les auteurs restent dans `credits.json` ; **rien dans la légende**.
Si John envoie ses propres images (ChatGPT, 941×1672), les mettre en 1080×1920 avec `scale=1080:1920:flags=lanczos`.

### 2.5 Lancer voix et images
Pousser la branche (`claude/<NNN>-production` ou autre). Le push des fichiers `voix-off-elevenlabs.txt` et `images-recherche.json` lance les workflows ; sur une branche toute neuve, ou en cas de doute, les lancer à la main :
```bash
gh api -X POST repos/JohnGAB7/HumanKind-Rising-Studio/actions/workflows/generate-voice.yml/dispatches -f ref=<branche> -f inputs[production]=<NNN-titre>
gh api -X POST repos/JohnGAB7/HumanKind-Rising-Studio/actions/workflows/fetch-images.yml/dispatches -f ref=<branche> -f inputs[production]=<NNN-titre>
```
La voix lance elle-même la transcription. **Annuler** le run « Rendu vidéo » qui démarre tant qu'il n'y a pas d'`animation.html`.

### 2.6 Animation
Partir d'`animation.html` d'une production récente (015 ou 016) et ne changer que :
- l'en-tête (titre, DURATION = fin de voix + 4 s environ) ;
- **l'accroche** : copier `hook()` / `hookLine()` de la 020 v2 (`01-conscience-et-connaissance-de-soi/020-jamais-seul/animation/animation.html`) : la question entière est lisible en grand au centre **dès t = 0** (c'est aussi la miniature), sur un voile sombre, et chaque mot s'allume quand il est dit ; la 1re image arrive en travelling rapide (`ease: "out"`, zoom 1,42 → 1,10) et commence à `a: -0.6` pour être visible à t = 0 ;
- `STILLS` (images, fenêtres de temps, zoom/dérive) ;
- la scène de **rupture sur fond noir** (métaphore animée propre au sujet) ;
- `lessons(t)` : chaque `words(texte, x, y, t, t0, t1, …)` avec `t0` = temps du premier mot dans `voix-off-mots.json` ;
- `CTA` = trois temps rapprochés à partir du premier mot de la dernière phrase (ex. 020 v2 : `[28.3, 28.8, 29.3]`), `CTA_OUT` ≈ fin de voix + 0,4 à 0,9 s, `SIG` juste après ; fin totale ≈ 4 s après la voix.
**Zone sûre TikTok / Reels / Shorts (19/12/2026, reprise de la charte Actu-Basics)** : tout texte dans x 90–890 et y 250–1440 (les 480 px du bas et les 190 px de droite sont couverts par la légende et les boutons). Partir de la 020 v2.1 : constantes `SAFE`, `TX = 490` (centre des textes), `MAXW = 790` (une ligne trop large est réduite automatiquement) ; textes en haut (y ≈ 430) et en bas (y ≈ 1220 et 1330, jamais plus bas) ; appel (pictos) à y ≈ 1150, signature colombe 1110 / nom 1250 / devise 1320. Jamais de fondu au noir au début.
Aperçu local de quelques images : `node render.js --preview 0.5,10,25 --frames-dir /tmp/apercu` (dans `animation/`).
Si la voix est régénérée après coup, inutile de tout recaler : ajouter une table `TMAP` (temps nouvelle voix → ancienne) et `oldTime()` comme dans la 015 et la 016.

### 2.7 Rendu et vérification
Avant de pousser, lancer le contrôle qualité : `node outils/controle-qualite.js <dossier de la production>`. Il **bloque** le rendu si un texte sort de la zone sûre et avertit si la voix sort de 30–45 s, si aucun texte n'est lisible à t = 0, si la légende cite Sadhguru ou Pixabay ou n'a pas 6 à 8 hashtags. Le workflow le relance et ajoute son rapport à `controle-technique.txt`.
Son (19/12/2026, demande de John : utiliser ses crédits ElevenLabs pour des rendus impeccables, **plus de nappe synthétique**) : écrire `animation/sons-demande.json` (une musique instrumentale Eleven Music + des bruitages par scène, descriptions en anglais, voir la 020) ; son push lance `sons.yml`, qui crée `animation/sons/*.mp3` (avec provenance) puis relance le rendu. `animation/son.json` place chaque son (début, durée, volume en dB) ; la musique baisse seule quand la voix parle ; le tout est normalisé à -14 LUFS (`outils/mixer-son.py`). Un son déjà créé n'est jamais refait (supprimer le fichier pour le refaire). La voix n'est jamais régénérée par ce flux.
Pousser `animation.html` (et `visuels/`) : `render-video.yml` rend le MP4 et le pousse dans `export/`. Une seule production par push (le workflow prend la première modifiée). Puis :
```bash
ffprobe -v error -show_entries stream=codec_name,width,height:format=duration -of compact export/*-avec-voix.mp4   # h264 1080x1920 + aac
ffmpeg -v error -i export/*-avec-voix.mp4 -f null -   # aucune erreur de décodage
```

### 2.8 Livraison
- `08-final-tiktok-caption.md` : accroche, une invitation (partage ou question), signature 🕊️ HumanKind Rising, 6–8 hashtags. **Ne mentionner ni Sadhguru ni Pixabay** (décision de John du 14/12/2026) ; la provenance reste dans `00-source-reference.md` et `credits.json`.
- Mettre à jour `ETAT-DU-PROJET.md` et `docs/CATALOGUE-TIKTOK.md` (statut « vidéo produite, à publier »).
- Ouvrir une PR vers `master`, mais **ne pas fusionner sans le « fusionne » de John** (depuis son « arrête tout » du 12/12, on lui demande avant chaque fusion).
- Donner à John le MP4, la légende, la durée et ce qui a été vérifié ; lui rappeler d'écouter la prononciation avant de publier.

## 3. Pièges connus

- Deux workflows qui poussent en même temps sur la même branche : le second peut échouer (`cannot lock ref`) ; les workflows réessaient maintenant 5 fois, sinon relancer le job.
- Un workflow lancé à la main doit exister sur `master`.
- Whisper peut mal entendre un mot (« t'a-t-on » pour « t'ont ») : se fier au texte, utiliser seulement les temps.
- Le rendu annule un rendu précédent en cours sur la même branche (concurrence) : attendre la fin d'un rendu avant de pousser une autre production.
- Les commentaires GitHub traités sont supprimés (après archivage) pour ne pas être réanalysés.

## 4. Constat TikTok du 15/12/2026 (pourquoi le format court accrocheur)

Relevé public des 20 dernières vidéos + TikTok Studio fourni par John :
- de mi-novembre au 02/12 : 500 à 680 vues par vidéo ; du 03/12 au 14/12 : 250 à 310 ; presque aucun commentaire ni partage ; 317 abonnés ;
- 019 (14/12, 53 s) : visionnage moyen **5,2 s**, vue en entier **0,36 %** ; 003 (02/12, 64 s) : **7,0 s**, **2,14 %** ;
- aucune restriction sur le compte ; toutes les vidéos portent le label « généré par IA » (déjà le cas pour celles à 600 vues).

Conclusion : les spectateurs partent dans les premières secondes, donc l'ouverture est à revoir, pas la fin. Test validé par John le 15/12 sur la **020 v2** (34 s) : accroche vécue lisible dès la 1re image, travelling, fin de 4 s. À comparer à la 019 une fois publiée (même heure, 8 h) : visionnage moyen, % vu en entier, partages.
