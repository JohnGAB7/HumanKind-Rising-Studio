"""Mixage final HumanKind Rising : voix + musique et bruitages ElevenLabs, volume normalisé à -14 LUFS.

Usage : python3 outils/mixer-son.py <voix-off.mp3> <durée totale s> <sortie.m4a> [animation/son.json]
son.json (chemins relatifs au dossier animation/) :
  {"musique": {"fichier": "sons/musique.mp3", "db": -30, "fondu_fin": 3},
   "effets": [{"fichier": "sons/coeur.mp3", "debut": 5.8, "db": -30, "duree": 5, "fondu": 0.8}]}
« db » = niveau moyen visé pour ce son, en dBFS, avant normalisation finale (la voix est vers -18) :
chaque fichier est d'abord mesuré, puis amené à ce niveau.
- la musique baisse automatiquement quand la voix parle (ducking) et s'éteint en fondu sur la fin ;
- chaque bruitage est placé à « debut » (s), coupé à « duree » avec un fondu de sortie ;
- sans son.json : la voix seule, normalisée.
Repris de production/lmec/narration.py d'Actu-Basics (loudnorm -14 LUFS, crête -1,5 dB).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

voix, duree, sortie = sys.argv[1], float(sys.argv[2]), sys.argv[3]
conf_path = Path(sys.argv[4]) if len(sys.argv) > 4 else None
conf = json.loads(conf_path.read_text(encoding="utf-8")) if conf_path and conf_path.is_file() else {}
base = conf_path.parent if conf_path else Path(".")


def gain(fichier: Path, cible: float) -> float:
    """« db » = niveau moyen visé (dBFS) : les sons ElevenLabs arrivent à des niveaux très différents."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(fichier), "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    moy = re.search(r"mean_volume: (-?[0-9.]+) dB", r)
    return round(cible - float(moy.group(1)), 1) if moy else 0.0

entrees = ["-i", voix]
graphe = [f"[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={duree:.3f},asplit=2[v][sc]"]
pistes = ["[v]"]
n = 1
m = conf.get("musique")
if m and (base / m["fichier"]).is_file():
    entrees += ["-stream_loop", "-1", "-i", str(base / m["fichier"])]
    ff = float(m.get("fondu_fin", 3))
    graphe.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{duree:.3f},volume={gain(base / m['fichier'], m.get('db', -30))}dB,"
                  f"afade=t=in:d={m.get('fondu_debut', 0.4)},afade=t=out:st={max(0, duree - ff):.3f}:d={ff}[m0]")
    graphe.append("[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=60:release=700[m]")
    pistes.append("[m]")
    n += 1
else:
    graphe[0] = graphe[0].replace(",asplit=2[v][sc]", "[v]")
for i, e in enumerate(conf.get("effets", [])):
    f = base / e["fichier"]
    if not f.is_file():
        print(f"Bruitage absent, ignoré : {e['fichier']}")
        continue
    entrees += ["-i", str(f)]
    d = float(e.get("duree", 30)); fo = float(e.get("fondu", 0.8)); ms = int(float(e["debut"]) * 1000)
    graphe.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d},volume={gain(f, e.get('db', -32))}dB,"
                  f"afade=t=in:d={e.get('fondu_debut', 0.15)},afade=t=out:st={max(0, d - fo)}:d={fo},adelay={ms}|{ms}[e{i}]")
    pistes.append(f"[e{i}]")
    n += 1
graphe.append("".join(pistes) + f"amix=inputs={len(pistes)}:duration=first:normalize=0,"
              f"atrim=0:{duree:.3f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *entrees, "-filter_complex", ";".join(graphe),
                "-c:a", "aac", "-b:a", "192k", sortie], check=True)
mesure = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", sortie, "-af", "ebur128", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
lufs = re.findall(r"^\s+I:\s+(-?[0-9.]+) LUFS", mesure, re.M)
print(f"Son : {len(pistes) - 1} piste(s) sous la voix ; volume intégré : {lufs[-1] if lufs else '?'} LUFS")
