"""Musique et bruitages ElevenLabs pour une production HumanKind Rising (repris d'Actu-Basics, outils/elevenlabs/sons.py).

Entrée : <production>/animation/sons-demande.json
  {"musique": {"nom": "musique", "texte": "...", "duree": 35, "modele": "music_v2_5"},   ("modele" facultatif)
   "effets": [{"nom": "coeur", "texte": "...", "duree": 6, "boucle": false}]}
Sortie : <production>/animation/sons/<nom>.mp3 + <nom>.txt (provenance). Un son déjà présent n'est pas recréé
(pour ne pas dépenser deux fois les crédits) : supprimer le fichier pour le refaire.
Musique : interface « Eleven Music » (/v1/music, instrumentale). Bruitages : « text to sound effects ».
La clé vient du secret ELEVENLABS_API_KEY, jamais du dépôt.
"""
from __future__ import annotations

import datetime
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

SFX = "https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128"
MUSIQUE = "https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128"
MODELE_SFX = "eleven_text_to_sound_v2"


def appeler(url: str, corps: dict, cle: str) -> bytes:
    req = urllib.request.Request(url, data=json.dumps(corps).encode(), method="POST",
                                 headers={"xi-api-key": cle, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return r.read()


def main(production: str) -> None:
    cle = os.environ.get("ELEVENLABS_API_KEY", "")
    if not cle:
        raise SystemExit("secret ELEVENLABS_API_KEY absent")
    anim = Path(production) / "animation"
    demande = json.loads((anim / "sons-demande.json").read_text(encoding="utf-8"))
    out = anim / "sons"
    out.mkdir(exist_ok=True)
    taches = []
    if demande.get("musique"):
        m = demande["musique"]
        corps = {"prompt": m["texte"], "music_length_ms": int(float(m.get("duree", 30)) * 1000), "force_instrumental": True}
        if m.get("modele"):
            corps["model_id"] = m["modele"]
        taches.append((m.get("nom", "musique"), m["texte"], "musique", corps))
    for e in demande.get("effets", []):
        corps = {"text": e["texte"], "model_id": MODELE_SFX, "prompt_influence": 0.5, "loop": bool(e.get("boucle"))}
        if e.get("duree"):
            corps["duration_seconds"] = max(0.5, min(30.0, float(e["duree"])))
        taches.append((e["nom"], e["texte"], "effet", corps))
    erreurs = 0
    for nom, texte, genre, corps in taches:
        if (out / f"{nom}.mp3").exists():
            print(f"{nom} : déjà présent, pas recréé")
            continue
        try:
            audio = appeler(MUSIQUE if genre == "musique" else SFX, corps, cle)
        except urllib.error.HTTPError as e:
            print(f"{nom} : refus {e.code} {e.read()[:400]!r}")
            erreurs += 1
            continue
        (out / f"{nom}.mp3").write_bytes(audio)
        service = "Eleven Music (/v1/music, instrumental)" if genre == "musique" else f"text to sound effects, modèle {MODELE_SFX}"
        (out / f"{nom}.txt").write_text(
            f"Son « {nom} » créé par ElevenLabs ({service}) le {datetime.date.today().isoformat()}, via sons.yml.\n"
            f"Description : {texte}\nParamètres : {json.dumps({k: v for k, v in corps.items() if k not in ('text', 'prompt')})}\n"
            "Licence : usage commercial couvert par la formule payante de John.\n", encoding="utf-8")
        print(f"{nom} : {len(audio)} octets")
    if erreurs:
        raise SystemExit(f"{erreurs} son(s) refusé(s)")


if __name__ == "__main__":
    main(sys.argv[1])
