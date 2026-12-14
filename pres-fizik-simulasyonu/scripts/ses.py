"""Sesi simülasyon olaylarından kodla üretir (dış ses dosyası yok): veri/ses.wav, 48 kHz stereo.
  python scripts/ses.py"""
import json
import math
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

sys.path.insert(0, str(Path(__file__).parent))
from ortak import *  # noqa

KOK = Path.cwd()  # çalışma klasörü: veri/ ve cikti/ burada açılır
(KOK / "veri").mkdir(exist_ok=True)
SR = 48000
L = int(SURE * SR)
rng = np.random.default_rng(5)
olay = json.loads((KOK / "veri" / "olaylar.json").read_text())

sol = np.zeros(L)
sag = np.zeros(L)


def bant(x, a=None, b=None, derece=4):
    if a and b:
        sos = butter(derece, [a, b], "bandpass", fs=SR, output="sos")
    elif a:
        sos = butter(derece, a, "highpass", fs=SR, output="sos")
    else:
        sos = butter(derece, b, "lowpass", fs=SR, output="sos")
    return sosfilt(sos, x)


def koy(sinyal, t, kazanc=1.0, pan=0.0):
    i = int(t * SR)
    if i >= L or i + len(sinyal) <= 0:
        return
    s = sinyal[: max(0, L - i)]
    gl = math.cos((pan + 1) * math.pi / 4) * math.sqrt(2)
    gr = math.sin((pan + 1) * math.pi / 4) * math.sqrt(2)
    sol[i:i + len(s)] += s * kazanc * gl
    sag[i:i + len(s)] += s * kazanc * gr


def zarf(n, atak, bozunma):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(atak, 1e-4)) * np.exp(-t / bozunma)


# 1) hidrolik motor: pres hızına bağlı alçak uğultu
t = np.arange(L) / SR
dd = np.array([pres_d(x) for x in np.arange(0, SURE, 1 / 600)])
hiz = np.abs(np.gradient(dd)) * 600
hiz = np.interp(t, np.arange(len(dd)) / 600, hiz) / 1100
kapaniyor = np.interp(t, np.arange(len(dd)) / 600, (np.gradient(dd) < 0).astype(float))
f0 = 46 + 26 * hiz * kapaniyor
faz = 2 * np.pi * np.cumsum(f0) / SR
motor = (np.sin(faz) + 0.45 * np.sin(2 * faz) + 0.2 * np.sin(3.01 * faz))
hisirti = bant(rng.standard_normal(L), 180, 900, 2) * 0.35
motor = (motor * 0.55 + hisirti) * np.clip(hiz, 0, 1) ** 0.8
koy(motor * 0.16, 0.0)

# 2) her ezme: derin güm + metal tak + çatırtı
for e in olay["ezme"]:
    k = e["asama"]
    g = 0.55 + 0.07 * k
    n = int(0.7 * SR)
    tt = np.arange(n) / SR
    frek = 38 + 95 * np.exp(-tt / 0.05)
    gum = np.sin(2 * np.pi * np.cumsum(frek) / SR) * zarf(n, 0.002, 0.16 + 0.02 * k)
    koy(gum, e["t"], 0.95 * g)
    m = int(0.25 * SR)
    tak = bant(rng.standard_normal(m), 1800, 6500) * zarf(m, 0.0005, 0.018)
    tak += np.sin(2 * np.pi * 1320 * np.arange(m) / SR) * zarf(m, 0.0005, 0.05) * 0.25
    koy(tak, e["t"] - 0.004, 0.55 * g)
    # çatırtı: ezilen top sayısı ve aşamayla uzar
    sure_c = 0.09 + 0.045 * k
    nc = int(sure_c * SR) + int(0.05 * SR)
    tane = 30 + 18 * k + min(e["sayi"], 400) // 2
    for pan in (-0.85, 0.85):   # iki kanala ayrı çatırtı: üst üste binip yankı yapmasın
        cat = np.zeros(nc)
        for _ in range(tane):
            p = int(rng.random() ** 1.6 * sure_c * SR)
            gl = int(rng.uniform(0.0015, 0.006) * SR)
            if p + gl > nc:
                continue
            cat[p:p + gl] += rng.standard_normal(gl) * np.exp(-np.arange(gl) / (gl / 4)) * rng.uniform(0.3, 1)
        cat = bant(cat, 700, 12000) * np.exp(-np.arange(nc) / SR / (sure_c * 0.7))
        cat /= np.abs(cat).max() + 1e-9
        koy(cat, e["t"], 0.5 * g, pan=pan)

# 3) doğan her top: küçük çıt (sol/sağ)
pop_n = int(0.012 * SR)
tp = np.arange(pop_n) / SR
for d in olay["dogma"]:
    tk = d["kare"] / FPS
    for yan, adet in ((-0.6, d["sol"]), (0.6, d["sag"])):
        if not adet:
            continue
        kazanc = 0.11 / math.sqrt(max(1, adet / 3))
        for _ in range(min(adet, 25)):
            f = rng.uniform(1500, 4200)
            pop = np.sin(2 * np.pi * f * tp * (1 - 0.35 * tp / tp[-1])) * zarf(pop_n, 0.0004, 0.0022)
            koy(pop, tk + rng.uniform(0, 1 / FPS), kazanc * rng.uniform(0.5, 1.1), pan=yan + rng.uniform(-0.3, 0.3))

# 4) kırılma: gerilme, patlama, cam saçılması
if olay["kirilma"]:
    tk = olay["kirilma"]["t"]
    n = int(0.25 * SR)
    ger = bant(rng.standard_normal(n), 300, 3000) * np.linspace(0, 1, n) ** 2
    koy(ger, tk - 0.25, 0.25)
    n = int(1.4 * SR)
    tt = np.arange(n) / SR
    bum = np.sin(2 * np.pi * np.cumsum(30 + 80 * np.exp(-tt / 0.08)) / SR) * zarf(n, 0.003, 0.45)
    koy(bum, tk, 1.1)
    for pan in (-0.85, 0.85):
        kum = bant(rng.standard_normal(n), 200, 5000) * zarf(n, 0.004, 0.35)
        koy(kum, tk, 0.55, pan)
        cam = np.zeros(n)
        for _ in range(260):
            p = int(rng.random() ** 2.2 * 1.0 * SR)
            gl = int(rng.uniform(0.004, 0.03) * SR)
            if p + gl > n:
                continue
            f = rng.uniform(2500, 9000)
            cam[p:p + gl] += np.sin(2 * np.pi * f * np.arange(gl) / SR) * np.exp(-np.arange(gl) / (gl / 5)) * rng.uniform(0.2, 1)
        cam = bant(cam, 1800, None) * np.exp(-tt / 0.5)
        cam /= np.abs(cam).max() + 1e-9
        koy(cam, tk + 0.01, 0.45, pan)

# 5) dönüş: halka çizilirken ince tını, turuncu top belirir
if olay["donus"]:
    tk = olay["donus"]["t"]
    n = int(0.6 * SR)
    tt = np.arange(n) / SR
    tini = (np.sin(2 * np.pi * 880 * tt) + 0.4 * np.sin(2 * np.pi * 1320 * tt)) * zarf(n, 0.02, 0.18)
    koy(tini, tk, 0.12)
    pop = np.sin(2 * np.pi * np.cumsum(500 + 700 * np.exp(-tt / 0.02)) / SR) * zarf(n, 0.001, 0.04)
    koy(pop, tk + 0.05, 0.25)

ses = np.stack([sol, sag], 1)
ses = np.tanh(ses * 1.3) / np.tanh(1.3)
# başı ve sonu çok kısa yumuşat (döngüde tık olmasın)
k = int(0.004 * SR)
ses[:k] *= np.linspace(0, 1, k)[:, None]
ses[-k:] *= np.linspace(1, 0, k)[:, None]
ses *= 10 ** (-1 / 20) / np.abs(ses).max()
sf.write(KOK / "veri" / "ses.wav", ses.astype(np.float32), SR, subtype="PCM_24")
print("ses.wav", len(ses) / SR, "sn")
