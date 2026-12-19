#!/usr/bin/env bash
# Habillage sonore HumanKind Rising (inspiré de production/lmec/son.py et narration.py d'Actu-Basics, 19/12/2026).
# Usage : outils/mixer-son.sh <voix-off.mp3> <durée totale en s> <sortie.m4a> [animation/son.json]
# - nappe : accord tenu très doux (la, mi, la, do#), synthétisé ici (aucun fichier ni droit à payer),
#   qui s'efface quand la voix parle (ducking) et s'éteint en fondu sur la fin ;
# - volume final normalisé à -14 LUFS, crête -1,5 dB (référence TikTok / YouTube / Reels).
# son.json facultatif : {"nappe": false} pour s'en passer, {"nappe_db": -22} pour la régler (défaut -24).
set -euo pipefail
VOIX="$1"; DUREE="$2"; SORTIE="$3"; CONF="${4:-}"
NAPPE=1; NDB=-24
if [ -n "$CONF" ] && [ -f "$CONF" ]; then
  grep -q '"nappe"[[:space:]]*:[[:space:]]*false' "$CONF" && NAPPE=0
  V=$(grep -oP '"nappe_db"\s*:\s*\K-?[0-9.]+' "$CONF" || true); [ -n "$V" ] && NDB="$V"
fi
FIN=$(awk -v d="$DUREE" 'BEGIN{printf "%.2f", d-3}')
if [ "$NAPPE" = 1 ]; then
  ffmpeg -y -loglevel error -i "$VOIX" \
    -f lavfi -i "aevalsrc='(0.5*sin(2*PI*110*t)+0.35*sin(2*PI*164.81*t)+0.3*sin(2*PI*220*t)+0.18*sin(2*PI*277.18*t)+0.12*sin(2*PI*329.63*t))*(0.8+0.2*sin(2*PI*0.08*t))':s=48000:d=${DUREE}" \
    -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=${DUREE},asplit=2[v][sc];\
[1:a]lowpass=f=900,aformat=channel_layouts=stereo,volume=${NDB}dB,afade=t=in:d=2.5,afade=t=out:st=${FIN}:d=3[n0];\
[n0][sc]sidechaincompress=threshold=0.02:ratio=6:attack=40:release=600[n];\
[v][n]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" \
    -c:a aac -b:a 192k "$SORTIE"
else
  ffmpeg -y -loglevel error -i "$VOIX" -af "apad=whole_dur=${DUREE},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k "$SORTIE"
fi
ffmpeg -hide_banner -nostats -i "$SORTIE" -af ebur128 -f null - 2>&1 | grep -oP '^\s+I:\s+\K-?[0-9.]+ LUFS' | tail -1 | sed 's/^/Volume intégré : /'
