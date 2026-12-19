# Améliorations inspirées du dépôt Actu-Basics (19/12/2026)

Étude du dépôt `JohnGAB7/Actu-Basics` (moteur `production/lmec/`, robot `outils/publication/`) à la demande de John, pour améliorer les vidéos HumanKind Rising. **Rien n'est appliqué tant que John n'a pas validé.** Classement par intérêt (gain attendu / effort).

| # | Amélioration | Ce qu'Actu-Basics fait | Constat chez HumanKind | Effort | Coût |
|---|---|---|---|---|---|
| 1 | **Textes hors des zones masquées par TikTok** | `charte.yaml` : `zones_securite_video` haut 250, bas 480, gauche 90, droite 190 px (TikTok, Reels, Shorts) ; contrôle dans `qc.py` | Dans la 020, les phrases du bas sont à y = 1400–1510 et la signature à 1450–1515 : sous la légende et les boutons TikTok (zone utile y 250–1440, x 90–890) | faible | gratuit (nouveau rendu sans nouvelle voix) |
| 2 | **Son : volume normalisé + nappe discrète** | `narration.py` : `loudnorm` à -14 LUFS ; `son.py` : nappe synthétisée qui s'efface sous la voix (ducking), carillon aux révélations, signature sonore | Voix seule, volume non normalisé, aucune musique | faible | gratuit (synthèse locale, pas d'ElevenLabs) |
| 3 | **Contrôle qualité automatique au rendu** | `qc.py` : rapport bloquant / avertissement (durées, lisibilité, zones, logo, légende) | `controle-technique.txt` ne vérifie que codec et durée | moyen | gratuit |
| 4 | **Publication par le robot Actu-Basics** | Le robot connaît déjà `tiktok_humankind` (brouillon dans la boîte TikTok + légende envoyée à John), `facebook_humankind`, `instagram_humankind` (Reels) | Publication 100 % manuelle, TikTok seulement | moyen (lot YAML par vidéo dans Actu-Basics, compte TikTok à relier par John) | gratuit |
| 5 | **Sous-titres SRT** | `textes.py` : `ecrire_srt` (2 lignes max, calés sur la voix) | Aucun fichier SRT ; utile pour Reels, Shorts, accessibilité | faible (depuis `voix-off-mots.json`) | gratuit |
| 6 | **Effets plus vivants** | Moteur manga : décor tracé trait par trait (`decor_trace`), parallaxe à plusieurs plans (`profondeur`), bruitages | Images fixes avec zoom/dérive ; une seule scène de rupture animée | moyen à fort, à tester sur une vidéo | gratuit (bruitages ElevenLabs seulement avec l'accord de John) |

Recommandation : 1, 2 et 3 ensemble dans le gabarit d'animation et `render-video.yml` (une PR), puis 4.

**Suite (19/12/2026)** : John a validé 1 à 3 et la refonte de la 020. Faits : `outils/controle-qualite.js`, `outils/mixer-son.sh`, `render-video.yml`, 020 v2.1 rendue (contrôle OK, -14 LUFS). 4 à 6 restent à valider.
