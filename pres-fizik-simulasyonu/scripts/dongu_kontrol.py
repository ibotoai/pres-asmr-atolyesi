"""Döngü dikişi: videonun ilk ve son karesi ne kadar farklı? python scripts/dongu_kontrol.py video.mp4"""
import subprocess
import sys

import numpy as np


def kare_al(video, secim):
    ham = subprocess.run(["ffmpeg", "-v", "error", *secim, "-i", video, "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(ham, np.uint8).reshape(1920, 1080, 3).astype(int)


v = sys.argv[1]
ilk = kare_al(v, [])
son = kare_al(v, ["-sseof", "-0.02"])
fark = np.abs(ilk - son)
print(f"ortalama fark {fark.mean():.3f}  en büyük {fark.max()}  farklı piksel %{(fark.max(2) > 30).mean() * 100:.3f}")
