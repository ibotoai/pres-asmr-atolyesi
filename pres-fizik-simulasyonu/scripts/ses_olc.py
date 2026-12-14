"""Sesin yüksekliğini ve ezme anlarındaki patlamaları ölçer.
  python scripts/ses_olc.py veri/ses.wav            (ya da bitmiş video: cikti/pres.mp4)
  python scripts/ses_olc.py cikti/pres.mp4 referans.mp4   (ikisini yan yana kıyaslar)
Hedef: yaklaşık -14 / -12 LUFS, tepe -1 dBFS altı; ezme patlamaları sırayla uzayıp güçlenmeli."""
import re
import subprocess
import sys

import numpy as np

SR = 48000


def oku(yol):
    ham = subprocess.run(["ffmpeg", "-v", "error", "-i", yol, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(ham, np.float32)


def lufs(yol):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", yol, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    tepe = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
    return (float(i[-1]) if i else None), (float(tepe[-1]) if tepe else None)


def patlamalar(x):
    """Yüksek frekans (2 kHz üstü) enerjisinin 50 ms'lik pencerelerdeki zirveleri: çatırtı anları."""
    fark = np.diff(x, prepend=0)          # kaba yüksek geçiren
    p = int(0.05 * SR)
    n = len(fark) // p
    e = 10 * np.log10((fark[: n * p].reshape(n, p) ** 2).mean(1) + 1e-12)
    esik = np.median(e) + 12
    sonuc, i = [], 0
    while i < n:
        if e[i] > esik:
            j = i
            while j < n and e[j] > esik - 6:
                j += 1
            sonuc.append((i * 0.05, (j - i) * 0.05, e[i:j].max()))
            i = j
        else:
            i += 1
    return sonuc


for yol in sys.argv[1:]:
    I, tepe = lufs(yol)
    print(f"\n{yol}\n  yükseklik {I} LUFS, tepe {tepe} dBFS")
    for t, sure, db in patlamalar(oku(yol)):
        print(f"  patlama {t:6.2f} sn  süre {sure:.2f} sn  {db:6.1f} dB")
