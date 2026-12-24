# M01 « Nuit sur l'eau » : provenance et recette

- **Demande** : John, 24/12/2026, musiques longues d'apaisement pour YouTube. Exception à la règle « pas de musique générée », pour cette série seulement.
- **Musique** : Eleven Music `music_v2_5`, 180 s (`animation/sons/musique.txt`). Accordage mesuré : la = 440 Hz, tonalité autour de fa mineur.
- **Mer** : ElevenLabs text to sound effects, 30 s (`animation/sons/mer-nuit.txt`).
- **Image** : Pixabay, https://pixabay.com/photos/ocean-milky-way-boat-sailing-3605547/ (auteur : jplenio). Fichier de 1280 px, à remplacer par l'original de 6000 px pour la version longue.
- **Boucle visuelle** : `outils/musique-longue/boucle-visuelle.py animation/visuels/nuit.jpg boucle.mp4 --horizon 0.70 --haut 60`.
- **Mixage de l'extrait** : niveau de la musique égalisé lentement (dynaudnorm f=1000 g=31 p=0.35 m=3), aigus adoucis au-dessus de 6,5 kHz, mer 7 dB plus bas en boucle fondue de 26 s, gain +8 dB, limiteur, fondus de 5 s et 10 s.

## À régler avant la version longue

1. Durée : à confirmer par John.
2. Licence : la formule Starter d'ElevenLabs autorise l'usage commercial en ligne mais interdit la distribution sur les plateformes de streaming musical ; les conditions ne citent pas YouTube. Creator lève cette interdiction.
3. Variété : plusieurs mouvements différents, enchaînés en fondu, et non un extrait répété (règle YouTube sur le contenu répétitif).
4. `outils/elevenlabs-sons.py` appelle encore le modèle par défaut quand « modele » n'est pas précisé. Eleven Music v1 sera retiré le 31/01/2027 : préciser `music_v2_5` partout avant cette date.

## Série en pause (choix de John, 24/12/2026)

- Aucune génération de musique longue sans une nouvelle demande de John.
- Limites Eleven Music relevées le 24/12/2026 (elevenlabs.io/fr/eleven-music-model-specific-terms) : Starter 17 min générées par mois, Creator 62 min. Ce dépôt a utilisé environ 11 min du 19 au 24/12.
- Pour reprendre : 3 h demandent environ 55 min de musique variée, donc la formule Creator (22 $ en mensuel).
