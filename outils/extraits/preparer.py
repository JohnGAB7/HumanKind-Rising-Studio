"""Extrait vertical plein écran (9:16) tiré d'un épisode long : plan de montage et son, sans nouvelle voix.

Usage : python3 outils/extraits/preparer.py outils/extraits/recettes/E09-….json <dossier de travail>
Recette (les repères sont des phrases de la voix de l'épisode, jamais des secondes) :
  episode   : nom du dossier de l'épisode (ex. FB09-ce-que-tu-refuses-te-gouverne)
  branche   : facultatif, branche où se trouve l'épisode tant qu'il n'est pas sur master (lue par le workflow)
  segments  : [[premiers mots, derniers mots], …] passages gardés, dans l'ordre de l'épisode
  hook      : [{t, size?, gold?}] accroche visible dès la première image ; hook_fin : derniers mots de l'accroche
  images    : [{id, at?, x: [départ, arrivée]}] ; id « noir » = rupture sur fond noir ; x = point visé (0 gauche, 1 droite)
  textes    : [{t, at, fin?, size?, gold?}] textes forts ; en leur absence, le sous-titre discret s'affiche
  envoi     : phrase affichée à la fin
Le dossier de travail reçoit plan.json (temps de sortie) et son.m4a (voix coupée + musique de l'épisode, -14 LUFS).
"""
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
PAUSE = 0.45      # respiration entre deux passages (s)
FIN = 4.2         # visuel après la fin de la voix (s)

recette = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
travail = Path(sys.argv[2])
travail.mkdir(parents=True, exist_ok=True)
dossiers = [d for d in RACINE.glob("0*/*") if d.name == recette["episode"]]
if not dossiers:
    sys.exit(f"Épisode introuvable : {recette['episode']}")
anim = dossiers[0] / "animation"
voix = anim / "voix-off.mp3"


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return [m for m in re.split(r"[^a-z0-9]+", s) if m]


def repere(jetons, phrase, depuis=0):
    p = norm(phrase)
    for i in range(depuis, len(jetons) - len(p) + 1):
        if all(jetons[i + j]["n"] == p[j] for j in range(len(p))):
            return i, i + len(p) - 1
    sys.exit(f"Repère introuvable dans la voix : « {phrase} »")


mots = json.loads((anim / "voix-off-mots.json").read_text(encoding="utf-8"))
source = [{"n": n, "w": m["w"], "s": m["start"], "e": m["end"], "m": k} for k, m in enumerate(mots) for n in norm(m["w"])]

# Les temps de la transcription sont approximatifs : chaque coupe est recalée sur le silence le plus proche
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(voix), "-af", "silencedetect=noise=-38dB:d=0.16", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
debuts = [float(x) for x in re.findall(r"silence_start: (-?[0-9.]+)", r)]
fins = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", r)]


def caler(valeur, candidats, avant, apres):
    proches = [c for c in candidats if valeur - avant <= c <= valeur + apres]
    return min(proches, key=lambda c: abs(c - valeur)) if proches else None


jetons, coupes, t, depuis = [], [], 0.0, 0
for debut, fin in recette["segments"]:
    i, _ = repere(source, debut, depuis)
    _, j = repere(source, fin, i)
    depuis = j + 1
    a, b = source[i]["s"], source[j]["e"]
    ca, cb = caler(a, fins, 1.1, 0.8), caler(b, debuts, 1.4, 0.8)
    if a > 0.3 and ca is None or cb is None and j < len(source) - 1:
        print(f"ATTENTION : pas de silence net autour de « {debut} » ({a:.2f}) ou « {fin} » ({b:.2f})")
    a = 0.0 if a <= 0.3 else max(0.0, (ca if ca is not None else a) - 0.06)
    b = (cb if cb is not None else b) + 0.14
    source[i]["s"] = a + 0.05   # le premier mot du passage part avec la coupe
    for x in source[i:j + 1]:
        jetons.append({**x, "s": max(t, x["s"] - a + t), "e": max(t, min(x["e"], b) - a + t)})
    coupes.append((a, b))
    t += b - a + PAUSE
fin_voix = t - PAUSE
duree = round(fin_voix + FIN, 2)

graphe = "".join(
    f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=mono,"
    f"afade=t=in:d=0.02,afade=t=out:st={b - a - 0.06:.3f}:d=0.06"
    + (f",apad=pad_dur={PAUSE}" if k < len(coupes) - 1 else "") + f"[s{k}];" for k, (a, b) in enumerate(coupes))
graphe += "".join(f"[s{k}]" for k in range(len(coupes))) + f"concat=n={len(coupes)}:v=0:a=1[v]"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(voix), "-filter_complex", graphe, "-map", "[v]",
                str(travail / "voix.wav")], check=True)
son = json.loads((anim / "son.json").read_text(encoding="utf-8")) if (anim / "son.json").is_file() else {}
musique = {}
if son.get("musique"):
    musique = {"musique": {**son["musique"], "fichier": str((anim / son["musique"]["fichier"]).resolve())}}
(travail / "son.json").write_text(json.dumps(musique), encoding="utf-8")
subprocess.run([sys.executable, str(RACINE / "outils/mixer-son.py"), str(travail / "voix.wav"), str(duree),
                str(travail / "son.m4a"), str(travail / "son.json")], check=True)

# Images et textes, en temps de sortie
plan = {"episode": recette["episode"], "duree": duree, "fin_voix": round(fin_voix, 2), "envoi": recette["envoi"], "images": [], "textes": []}
k = 0
for n, im in enumerate(recette["images"]):
    debut = 0.0
    if n:
        k, _ = repere(jetons, im["at"], k)
        debut = jetons[k]["s"] - 0.25
    plan["images"].append({"id": im["id"], "a": round(debut, 2), "x": im.get("x", [0.45, 0.55])})
k = 0
for tx in recette["textes"]:
    k, f = repere(jetons, tx["at"], k)
    f2 = repere(jetons, tx["fin"], k)[1] if tx.get("fin") else f
    plan["textes"].append({**{c: v for c, v in tx.items() if c not in ("at", "fin")},
                           "a": round(jetons[k]["s"], 2), "b": round(jetons[f2]["e"] + 0.7, 2)})
for x, y in zip(plan["textes"], plan["textes"][1:]):
    x["b"] = min(x["b"], y["a"] - 0.05)
# Accroche : chaque mot s'éclaire quand il est dit
k, accroche = 0, []
for ligne in recette["hook"]:
    parts, dernier = [], 0.0
    for w in ligne["t"].split(" "):
        n = norm(w)
        if n:
            while k < len(jetons) and jetons[k]["n"] != n[0]:
                k += 1
            if k < len(jetons):
                dernier = jetons[k]["s"]
                k += len(n)
        parts.append([w, round(dernier, 2)])
    accroche.append({**ligne, "parts": parts})
plan["hook"], plan["hook_fin"] = accroche, round(jetons[repere(jetons, recette["hook_fin"])[1]]["e"] + 0.35, 2)
# Sous-titres discrets : texte relu du fichier SRT de l'épisode (la transcription contient des fautes)
def secondes(h):
    h, m, s = h.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


lignes = []
for bloc in re.split(r"\n\s*\n", next(dossiers[0].glob("*.srt")).read_text(encoding="utf-8-sig").replace("\r", "").strip()):
    l = bloc.split("\n")
    a, b = (secondes(x.strip()) for x in l[1].split("-->"))
    lignes.append((" ".join(l[2:]).strip(), a, b))
sous, t = [], 0.0
for a, b in coupes:
    for txt, sa, sb in lignes:
        if a - 0.35 <= (sa + min(sb, sa + 1)) / 2 <= b and sa < b - 0.2:
            sous.append([txt, max(t, sa - a + t), min(sb, b) - a + t])
    t += b - a + PAUSE
plan["sous_titres"] = [{"t": x[0], "a": round(x[1], 2), "b": round(min(x[2] + 0.35, sous[n + 1][1] if n + 1 < len(sous) else 1e9), 2)} for n, x in enumerate(sous)]
(travail / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{Path(sys.argv[1]).stem} : {duree} s, voix jusqu'à {fin_voix:.1f} s, {len(coupes)} passages")
