"""Boucle visuelle de 60 s, sans raccord visible, pour les musiques longues (16:9, 1920x1080, 24 i/s, sans son).

Usage : python3 boucle-visuelle.py <image.jpg> <sortie.mp4> [--horizon 0.63] [--haut 60]
Une photo de ciel et d'eau prend vie : respiration lente du cadre, étoiles qui scintillent, eau qui ondule.
Tous les mouvements ont une période qui divise 60 s : la boucle peut être répétée des heures.
Dépendances : numpy, opencv-python-headless, ffmpeg.
"""
import argparse
import subprocess

import cv2
import numpy as np

L, H, IPS, DUREE = 1920, 1080, 24, 60

a = argparse.ArgumentParser()
a.add_argument("image")
a.add_argument("sortie")
a.add_argument("--horizon", type=float, default=0.63, help="ligne d'eau, en fraction de la hauteur du cadre")
a.add_argument("--haut", type=int, default=60, help="première ligne gardée dans l'image source")
a = a.parse_args()

src = cv2.imread(a.image)
h = round(src.shape[1] * 9 / 16)
haut = min(a.haut, src.shape[0] - h)
img = cv2.resize(src[haut:haut + h], (L, H), interpolation=cv2.INTER_LANCZOS4)
img = cv2.convertScaleAbs(img, alpha=0.88)

# Étoiles : petits points clairs du ciel, répartis en 3 groupes qui scintillent en décalé
gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
points = cv2.morphologyEx(gris, cv2.MORPH_TOPHAT, np.ones((9, 9), np.uint8))
points[int(H * 0.5):] = 0
points = np.where(points > 22, points, 0).astype(np.uint8)
zones = cv2.resize(np.random.default_rng(7).integers(0, 3, (90, 160), np.uint8), (L, H), interpolation=cv2.INTER_NEAREST)
etoiles = [cv2.merge([cv2.GaussianBlur(np.where(zones == k, points, 0).astype(np.uint8), (0, 0), 1.2)] * 3) for k in range(3)]

yy, xx = np.mgrid[0:H, 0:L].astype(np.float32)
prof = np.clip((yy / H - a.horizon) / (1 - a.horizon), 0, 1)
ph1 = 2 * np.pi * (11 * np.sqrt(prof)) + xx * 0.004
ph2 = 2 * np.pi * (7 * np.sqrt(prof)) - xx * 0.007
ampl = 5.0 * prof ** 0.7

ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L}x{H}", "-r", str(IPS), "-i", "-",
                       "-vf", "noise=alls=3:allf=t", "-c:v", "libx264", "-profile:v", "high", "-preset", "veryfast", "-crf", "20",
                       "-g", str(IPS * 2), "-pix_fmt", "yuv420p", a.sortie], stdin=subprocess.PIPE)
for i in range(IPS * DUREE):
    t = 2 * np.pi * i / (IPS * DUREE)
    im = img
    for k, e in enumerate(etoiles):
        im = cv2.addWeighted(im, 1, e, 0.55 * np.sin(t * (9 + 2 * k) + 2 * k), 0)
    z = 1.045 - 0.025 * np.cos(t)            # respiration du cadre
    dx = 10 * np.sin(t)
    mx = (xx - L / 2 - dx) / z + L / 2 + ampl * np.sin(ph1 - 12 * t)
    my = (yy - H * a.horizon) / z + H * a.horizon + 0.5 * ampl * np.sin(ph2 - 8 * t)
    im = cv2.remap(im, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    ff.stdin.write(cv2.cvtColor(im, cv2.COLOR_BGR2RGB).tobytes())
ff.stdin.close()
raise SystemExit(ff.wait())
