"""Kare çizimi: veri/sim.npz'deki top konumlarını, presi, çemberi ve parlamayı çizer.
kare(i) yalnız i'ye bağlıdır; render.py kareleri paralel çizer.
  python scripts/render.py cikti/pres.mp4"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from numba import njit
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
from ortak import *  # noqa

KOK = Path.cwd()  # çalışma klasörü: veri/ ve cikti/ burada açılır
(KOK / "veri").mkdir(exist_ok=True)
N = N_KARE
_v = np.load(KOK / "veri" / "sim.npz")
POS, CANLI, RENK, DOGUM = _v["pos"], _v["canli"], _v["renk"], _v["dogum"]
OLAY = json.loads((KOK / "veri" / "olaylar.json").read_text())
EZME_KARE = [e["kare"] for e in OLAY["ezme"]]
KIRILMA_KARE = OLAY["kirilma"]["kare"] if OLAY["kirilma"] else 10 ** 6
DONUS_KARE = OLAY["donus"]["kare"] if OLAY["donus"] else 10 ** 6

SS = 4  # süper örnekleme


def _kucult(im, olcek=SS):
    return im.resize((im.width // olcek, im.height // olcek), Image.LANCZOS)


# --- top sprite'ları: renk x ölçek ---
OLCEKLER = np.linspace(0.3, 1.0, 8)
SP = int(2 * r + 6)


def _top_sprite(renk, olcek):
    b = SP * SS
    im = Image.new("RGBA", (b, b), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rr = r * olcek * SS
    c = b / 2
    # hafif koyu kenar, parlak gövde
    kenar = tuple(int(v * 0.86) for v in renk)
    d.ellipse((c - rr, c - rr, c + rr, c + rr), fill=kenar + (255,))
    ri = rr * 0.84
    d.ellipse((c - ri, c - ri, c + ri, c + ri), fill=tuple(renk) + (255,))
    ah = rr * 0.32
    hx, hy = c - rr * 0.3, c - rr * 0.3
    acik = tuple(min(255, int(v + (255 - v) * 0.45)) for v in renk)
    d.ellipse((hx - ah, hy - ah, hx + ah, hy + ah), fill=acik + (255,))
    a = np.asarray(_kucult(im), np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]   # önçarpımlı
    return a


SPRITE = np.stack([np.stack([_top_sprite(c, o) for o in OLCEKLER]) for c in RENKLER]).astype(np.float32)


@njit(cache=True)
def _toplari_ciz(kare, pos, idx, renk, olcek_i, sprite):
    h, w = kare.shape[0], kare.shape[1]
    sp = sprite.shape[2]
    yari = sp // 2
    for k in range(idx.shape[0]):
        i = idx[k]
        x0 = int(round(pos[i, 0])) - yari
        y0 = int(round(pos[i, 1])) - yari
        s = sprite[renk[i], olcek_i[k]]
        for yy in range(sp):
            y = y0 + yy
            if y < 0 or y >= h:
                continue
            for xx in range(sp):
                x = x0 + xx
                if x < 0 or x >= w:
                    continue
                a = s[yy, xx, 3]
                if a <= 0.0:
                    continue
                ia = 1.0 - a
                kare[y, x, 0] = kare[y, x, 0] * ia + s[yy, xx, 0]
                kare[y, x, 1] = kare[y, x, 1] * ia + s[yy, xx, 1]
                kare[y, x, 2] = kare[y, x, 2] * ia + s[yy, xx, 2]


# --- pres çenesi (sol), sağ ayna ---
GRI = (126, 127, 133)
GRI_ACIK = (176, 177, 184)
GRI_KOYU = (78, 79, 84)


def _cene():
    pay = 6
    gw, gh = FLANS_U + KOL_K / 2 + 2 * pay, KOL_Y + 2 * pay
    im = Image.new("RGBA", (int(gw * SS), int(gh * SS)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = SS
    ox, oy = pay, pay
    kutular = [
        (ox, oy, ox + KOL_K, oy + KOL_Y),
        (ox, oy, ox + KOL_K / 2 + FLANS_U, oy + FLANS_K),
        (ox, oy + KOL_Y - FLANS_K, ox + KOL_K / 2 + FLANS_U, oy + KOL_Y),
    ]
    for x0, y0, x1, y1 in kutular:
        d.rounded_rectangle((x0 * s, y0 * s, x1 * s, y1 * s), radius=3 * s, fill=GRI_KOYU + (255,))
    for x0, y0, x1, y1 in kutular:
        d.rounded_rectangle(((x0 + 2) * s, (y0 + 2) * s, (x1 - 2) * s, (y1 - 2) * s), radius=2 * s, fill=GRI + (255,))
        d.rectangle(((x0 + 3) * s, (y0 + 3) * s, (x1 - 3) * s, (y0 + 6) * s), fill=GRI_ACIK + (255,))
    # iç yüzde ince altın çizgi
    xi = ox + KOL_K - 5
    d.rectangle((xi * s, (oy + FLANS_K) * s, (xi + 2) * s, (oy + KOL_Y - FLANS_K) * s), fill=(214, 176, 92, 255))
    # perçinler
    for py in (oy + 50, oy + KOL_Y / 2, oy + KOL_Y - 50):
        cx_, rr = ox + KOL_K / 2 - 2, 2.6
        d.ellipse(((cx_ - rr) * s, (py - rr) * s, (cx_ + rr) * s, (py + rr) * s), fill=(58, 59, 64, 255))
    for py in (oy + FLANS_K / 2, oy + KOL_Y - FLANS_K / 2):
        px, rr = ox + KOL_K / 2 + FLANS_U - 16, 2.6
        d.ellipse(((px - rr) * s, (py - rr) * s, (px + rr) * s, (py + rr) * s), fill=(58, 59, 64, 255))
    a = np.asarray(_kucult(im), np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]
    return a, pay + KOL_K / 2  # kolun merkezinin sprite içindeki x'i


CENE_SOL, CENE_X0 = _cene()
CENE_SAG = CENE_SOL[:, ::-1].copy()


def _cubuk():
    im = Image.new("RGBA", (W * SS, 40 * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = SS
    yc = 20
    d.rounded_rectangle((0, (yc - 6) * s, W * s, (yc + 6) * s), radius=6 * s, fill=GRI_KOYU + (255,))
    d.rounded_rectangle((0, (yc - 4) * s, W * s, (yc + 4) * s), radius=4 * s, fill=(150, 151, 158, 255))
    d.rectangle((0, (yc - 3) * s, W * s, (yc - 1) * s), fill=(196, 197, 204, 255))
    for x in (CX - R, CX + R, 14, W - 14):
        d.rounded_rectangle(((x - 9) * s, (yc - 11) * s, (x + 9) * s, (yc + 11) * s), radius=3 * s, fill=GRI_KOYU + (255,))
        d.rounded_rectangle(((x - 7) * s, (yc - 9) * s, (x + 7) * s, (yc + 9) * s), radius=2 * s, fill=GRI + (255,))
    a = np.asarray(_kucult(im), np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]
    return a


CUBUK = _cubuk()

_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
UZAK = np.sqrt((_xx - CX) ** 2 + (_yy - CY) ** 2)
del _yy, _xx
# parlama alanı (pres ortası)
_gy, _gx = np.mgrid[-200:201, -120:121].astype(np.float32)
PARLAMA = np.exp(-(_gx / 34.0) ** 2 - (_gy / 120.0) ** 4 * 0.9).astype(np.float32)
PARLAMA_GENIS = np.exp(-(_gx / 90.0) ** 2 - (_gy / 190.0) ** 2).astype(np.float32)


def _yapistir(kare, sp, x0, y0):
    h, w = sp.shape[:2]
    xa, ya = max(0, x0), max(0, y0)
    xb, yb = min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb:
        return
    s = sp[ya - y0:yb - y0, xa - x0:xb - x0]
    k = kare[ya:yb, xa:xb]
    k *= 1.0 - s[..., 3:4]
    k += s[..., :3]


def _halka(kare, yaricap, kalinlik, alfa, renk=(1.0, 1.0, 1.0)):
    if alfa <= 0:
        return
    y0, y1 = int(max(0, CY - yaricap - 30)), int(min(H, CY + yaricap + 30))
    u = UZAK[y0:y1]
    a = np.clip(kalinlik / 2 - np.abs(u - yaricap) + 0.5, 0, 1) * alfa
    k = kare[y0:y1]
    for c in range(3):
        k[..., c] = k[..., c] * (1 - a) + renk[c] * a


def _parlak(kare, maske, guc, renk=(1.0, 1.0, 1.0)):
    h, w = maske.shape
    y0, x0 = int(CY) - h // 2, int(CX) - w // 2
    k = kare[y0:y0 + h, x0:x0 + w]
    for c in range(3):
        k[..., c] += maske * guc * renk[c]


def kare(i):
    t = i / FPS
    img = np.zeros((H, W, 3), np.float32)

    # toplar
    idx = np.nonzero(CANLI[i])[0]
    yas = i - DOGUM[idx]
    olcek = np.where(DOGUM[idx] == 0, 1.0, np.clip(0.55 + yas / 4.0 * 0.45, 0.3, 1.0))
    oi = np.clip(np.round((olcek - 0.3) / 0.7 * 7), 0, 7).astype(np.int64)
    _toplari_ciz(img, POS[i], idx.astype(np.int64), RENK.astype(np.int64), oi, SPRITE)

    # çember
    if i < KIRILMA_KARE:
        rr = OLAY["duvar_R"][i]
        gerilme = (rr - R) / (0.12 * R)
        _halka(img, rr, 3.2 + 5 * gerilme, 0.92)
        if gerilme > 0:
            _halka(img, rr, 26 * gerilme + 4, 0.25 * gerilme)
    elif i < KIRILMA_KARE + 10:
        # kırılma anı: halka parlayıp dağılır
        u = (i - KIRILMA_KARE) / 10
        _halka(img, R * 1.12 + 160 * u, 6 + 30 * u, 0.9 * (1 - u) ** 2)
    if i >= DONUS_KARE:
        u = min(1.0, (i - DONUS_KARE) / (0.3 * FPS))
        e = 1 - (1 - u) ** 3
        _halka(img, R * (0.9 + 0.1 * e), 3.2, 0.92 * e)

    # pres
    d = pres_d(t)
    _yapistir(img, CUBUK, 0, int(round(CY - CUBUK.shape[0] / 2)))
    ust = int(round(CY - CENE_SOL.shape[0] / 2))
    _yapistir(img, CENE_SOL, int(round(CX - d - CENE_X0)), ust)
    _yapistir(img, CENE_SAG, int(round(CX + d + CENE_X0 - CENE_SAG.shape[1])), ust)

    # ezme parlaması
    for fe in EZME_KARE:
        a = (i - fe) / FPS
        if -0.05 <= a < 0.5:
            g = math.exp(-max(a, 0) / 0.11) if a >= 0 else (a + 0.05) / 0.05
            _parlak(img, PARLAMA, 0.85 * g)
            _parlak(img, PARLAMA_GENIS, 0.22 * g)

    return Image.fromarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8))


if __name__ == "__main__":
    out = KOK / "veri" / "deneme"
    out.mkdir(exist_ok=True)
    for k in [int(x) for x in sys.argv[1:]] or [0, 30, 40, 200, 470, 620, 800, 1000, 1060, 1090, 1140]:
        kare(k).save(out / f"k{k:04d}.png")
    print("yazildi", out)
