"""Pres simülasyonu: fiziği kare kare çözer, her karenin top konumlarını veri/sim.npz'ye,
olayları (ezme, doğma, kırılma) veri/olaylar.json'a yazar. Kurgu ve ses bu dosyaları okur.
  python scripts/sim.py"""
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from numba import njit

sys.path.insert(0, str(Path(__file__).parent))
from ortak import *  # noqa

KOK = Path.cwd()  # çalışma klasörü: veri/ ve cikti/ burada açılır
(KOK / "veri").mkdir(exist_ok=True)
M = int(sum(DOGAN) + 50)
dt = 1.0 / (FPS * ALT_ADIM)
HUCRE = 2 * r + 1
GX, GY = int(W / HUCRE) + 3, int(H / HUCRE) + 3


def presin_kutulari(d):
    """6 dikdörtgen (x0,y0,x1,y1) ve x hız işareti: sol çene +, sağ çene -."""
    y0, y1 = CY - KOL_Y / 2, CY + KOL_Y / 2
    k = []
    for s in (-1, 1):
        xb = CX + s * d
        k.append((xb - KOL_K / 2, y0, xb + KOL_K / 2, y1))
        xa, xb2 = (xb, xb + FLANS_U) if s < 0 else (xb - FLANS_U, xb)
        k.append((xa, y0, xb2, y0 + FLANS_K))
        k.append((xa, y1 - FLANS_K, xb2, y1))
    return np.array(k, np.float64)


@njit(cache=True)
def adim(pos, prev, canli, kapan, n, kutu, kvx, ic, duvar_R, duvar, cekim, itme, dt, r):
    cx, cy = 540.0, 960.0
    sond = 0.9996
    vmax = 2600.0 * dt
    # 1) hareket
    for i in range(n):
        if canli[i] == 0:
            continue
        vx = (pos[i, 0] - prev[i, 0]) * sond
        vy = (pos[i, 1] - prev[i, 1]) * sond
        hz = math.sqrt(vx * vx + vy * vy)
        if hz > vmax:
            vx *= vmax / hz
            vy *= vmax / hz
        ax = 0.0
        ay = 0.0
        if cekim > 0.0:
            ax = cekim * (cx - pos[i, 0])
            ay = cekim * (cy - pos[i, 1])
        if itme > 0.0:
            dx = pos[i, 0] - cx
            dy = pos[i, 1] - cy
            dl = math.sqrt(dx * dx + dy * dy) + 1e-6
            ax += itme * dx / dl
            ay += itme * dy / dl
        prev[i, 0] = pos[i, 0]
        prev[i, 1] = pos[i, 1]
        pos[i, 0] += vx + ax * dt * dt
        pos[i, 1] += vy + ay * dt * dt

    # 2) top-top çarpışması (ızgara)
    hucre = 2 * r + 1
    gx = int(1080 / hucre) + 3
    gy = int(1920 / hucre) + 3
    bas = -np.ones(gx * gy, np.int64)
    sonraki = -np.ones(n, np.int64)
    hc = -np.ones(n, np.int64)
    for i in range(n):
        if canli[i] == 0:
            continue
        ix = int(pos[i, 0] / hucre) + 1
        iy = int(pos[i, 1] / hucre) + 1
        if ix < 1 or iy < 1 or ix >= gx - 1 or iy >= gy - 1:
            continue
        h = iy * gx + ix
        hc[i] = h
        sonraki[i] = bas[h]
        bas[h] = i
    iki_r = 2 * r
    for i in range(n):
        h = hc[i]
        if h < 0:
            continue
        hx = h % gx
        hy = h // gx
        for oy in range(-1, 2):
            for ox in range(-1, 2):
                j = bas[(hy + oy) * gx + hx + ox]
                while j >= 0:
                    if j > i and kapan[i] == kapan[j]:
                        dx = pos[j, 0] - pos[i, 0]
                        dy = pos[j, 1] - pos[i, 1]
                        d2 = dx * dx + dy * dy
                        if d2 < iki_r * iki_r and d2 > 1e-9:
                            d = math.sqrt(d2)
                            fark = (iki_r - d) * 0.5 * 0.85
                            if fark > r * 0.5:
                                fark = r * 0.5
                            nx = dx / d
                            ny = dy / d
                            pos[i, 0] -= nx * fark
                            pos[i, 1] -= ny * fark
                            pos[j, 0] += nx * fark
                            pos[j, 1] += ny * fark
                    j = sonraki[j]

    # 3) pres çeneleri (kapanda olmayan toplar)
    for i in range(n):
        if canli[i] == 0 or kapan[i] == 1:
            continue
        for k in range(kutu.shape[0]):
            x0 = kutu[k, 0]
            y0 = kutu[k, 1]
            x1 = kutu[k, 2]
            y1 = kutu[k, 3]
            px = pos[i, 0]
            py = pos[i, 1]
            qx = min(max(px, x0), x1)
            qy = min(max(py, y0), y1)
            dx = px - qx
            dy = py - qy
            d2 = dx * dx + dy * dy
            if d2 >= r * r:
                continue
            if d2 > 1e-9:
                d = math.sqrt(d2)
                nx = dx / d
                ny = dy / d
                pos[i, 0] += nx * (r - d)
                pos[i, 1] += ny * (r - d)
            else:
                sol = px - x0
                sag = x1 - px
                ust = py - y0
                alt = y1 - py
                m = min(min(sol, sag), min(ust, alt))
                nx = 0.0
                ny = 0.0
                if m == sol:
                    nx = -1.0
                    pos[i, 0] = x0 - r
                elif m == sag:
                    nx = 1.0
                    pos[i, 0] = x1 + r
                elif m == ust:
                    ny = -1.0
                    pos[i, 1] = y0 - r
                else:
                    ny = 1.0
                    pos[i, 1] = y1 + r
            # çenenin hızını topa aktar
            vx = pos[i, 0] - prev[i, 0]
            vy = pos[i, 1] - prev[i, 1]
            vn = vx * nx + vy * ny
            cn = kvx[k] * dt * nx
            if vn < cn:
                vx += (cn - vn) * nx * 1.15
                vy += (cn - vn) * ny * 1.15
            prev[i, 0] = pos[i, 0] - vx
            prev[i, 1] = pos[i, 1] - vy

    # 4) kapandaki toplar kutunun içinde kalır
    for i in range(n):
        if canli[i] == 0 or kapan[i] == 0:
            continue
        xa = ic[0] + r
        xb = ic[2] - r
        if xa > xb:
            xa = (ic[0] + ic[2]) * 0.5
            xb = xa
        ya = ic[1] + r
        yb = ic[3] - r
        px = min(max(pos[i, 0], xa), xb)
        py = min(max(pos[i, 1], ya), yb)
        if px != pos[i, 0]:
            prev[i, 0] = px
        if py != pos[i, 1]:
            prev[i, 1] = py
        pos[i, 0] = px
        pos[i, 1] = py

    # 5) çember duvarı ya da ekran dışı
    for i in range(n):
        if canli[i] == 0:
            continue
        dx = pos[i, 0] - cx
        dy = pos[i, 1] - cy
        if duvar:
            sinir = duvar_R - r
            d2 = dx * dx + dy * dy
            if d2 > sinir * sinir:
                d = math.sqrt(d2)
                nx = dx / d
                ny = dy / d
                pos[i, 0] = cx + nx * sinir
                pos[i, 1] = cy + ny * sinir
                vx = pos[i, 0] - prev[i, 0]
                vy = pos[i, 1] - prev[i, 1]
                vn = vx * nx + vy * ny
                if vn > 0:
                    vx -= 1.8 * vn * nx
                    vy -= 1.8 * vn * ny
                prev[i, 0] = pos[i, 0] - vx
                prev[i, 1] = pos[i, 1] - vy
        else:
            if pos[i, 0] < -40 or pos[i, 0] > 1120 or pos[i, 1] < -40 or pos[i, 1] > 1960:
                canli[i] = 0


def main():
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    pos = np.zeros((M, 2))
    prev = np.zeros((M, 2))
    canli = np.zeros(M, np.uint8)
    kapan = np.zeros(M, np.uint8)
    renk = np.zeros(M, np.uint8)
    dogum = np.zeros(M, np.int32)
    olum = np.full(M, 10 ** 6, np.int32)
    n = 0

    def ekle(x, y, vx, vy, c, f):
        nonlocal n
        pos[n] = (x, y)
        prev[n] = (x - vx * dt, y - vy * dt)
        canli[n] = 1
        kapan[n] = 0
        renk[n] = c
        dogum[n] = f
        n += 1

    ekle(CX, CY, 0, 0, 0, 0)

    POS = np.zeros((N_KARE, M, 2), np.float32)
    CANLI = np.zeros((N_KARE, M), np.uint8)
    olay = {"ezme": [], "dogma": [], "kirilma": None, "donus": None, "duvar_R": [], "duvar_gorunur": []}

    asama = 0
    son_cevrim = -1
    bekleyen = []          # (renk, kalan sayı, kare başına)
    kirilma_t = None
    duvar = True
    duvar_R = R
    donus_yapildi = False
    t0 = time.time()

    for f in range(N_KARE):
        dogan_bu = [0, 0]
        ezilen_bu = 0
        for s in range(ALT_ADIM):
            t = (f * ALT_ADIM + s) * dt
            d = pres_d(t)
            vd = (pres_d(t + dt) - d) / dt
            kutu = presin_kutulari(d)
            kvx = np.array([-vd] * 3 + [vd] * 3)
            ic = np.array([CX - d + KOL_K / 2, CY - KOL_Y / 2 + FLANS_K, CX + d - KOL_K / 2, CY + KOL_Y / 2 - FLANS_K])

            # kapan: kutu kapanırken içeride kalanlar
            if d <= FLANS_U + 2 and vd < 0:
                a = np.nonzero(canli[:n] & (kapan[:n] == 0))[0]
                p = pos[a]
                icte = (p[:, 0] > ic[0]) & (p[:, 0] < ic[2]) & (p[:, 1] > ic[1]) & (p[:, 1] < ic[3])
                kapan[a[icte]] = 1
            # ezme
            if ic[2] - ic[0] < 2 * r * 1.05 and asama < len(DOGAN) and int(t // T) != son_cevrim and t % T < KAPANMA + BEKLE:
                son_cevrim = int(t // T)
                ez = np.nonzero(canli[:n] & kapan[:n])[0]
                canli[ez] = 0
                kapan[ez] = 0
                olum[ez] = f
                ezilen_bu += len(ez)
                olay["ezme"].append({"kare": f, "t": round(t, 4), "sayi": int(len(ez)), "asama": asama})
                adet = DOGAN[asama]
                bekleyen.append({"renk": asama + 1, "kalan": adet, "birikim": 0.0,
                                 "hiz": adet / (DOGMA_SURE[asama] * FPS * ALT_ADIM)})
                if asama == len(DOGAN) - 1:
                    kirilma_t = t + KIRILMA_GECIKME
                asama += 1
            # doğma
            for b in bekleyen:
                b["birikim"] += b["hiz"]
                k = min(int(b["birikim"]), b["kalan"])
                b["birikim"] -= k
                for _ in range(k):
                    side = -1 if rng.random() < 0.5 else 1
                    x = CX + side * (FLANS_U + 24 + rng.random() * 60)
                    y = CY + float(np.clip(rng.normal(0, 55), -120, 120))
                    hz = (120, 420) if b["renk"] <= 4 else (250, 900)
                    ekle(x, y, side * rng.uniform(*hz), rng.normal(0, 260 if b["renk"] > 4 else 120), b["renk"], f)
                    dogan_bu[0 if side < 0 else 1] += 1
                b["kalan"] -= k
            bekleyen = [b for b in bekleyen if b["kalan"] > 0]

            # kırılma
            itme = 0.0
            if kirilma_t is not None and t >= kirilma_t and not donus_yapildi:
                u = (t - kirilma_t) / KIRILMA_SURE
                if u < 1:
                    duvar_R = R * (1 + 0.12 * u * u)
                elif duvar:
                    duvar = False
                    olay["kirilma"] = {"kare": f, "t": round(t, 4)}
                    a = np.nonzero(canli[:n])[0]
                    dv = pos[a] - (CX, CY)
                    dl = np.linalg.norm(dv, axis=1)[:, None] + 1e-6
                    hiz = rng.uniform(250, 700, (len(a), 1))
                    prev[a] -= dv / dl * hiz * dt
                if not duvar:
                    itme = 2600.0
            if not donus_yapildi and t >= TURUNCU_DONUS:
                donus_yapildi = True
                canli[:n] = 0
                duvar, duvar_R = True, R
                ekle(CX, CY, 0, 0, 0, f)
                olay["donus"] = {"kare": f, "t": round(t, 4)}

            cekim = 0.9 if np.count_nonzero(canli[:n]) < 120 else 0.6
            if not duvar:
                cekim = 0.0
            adim(pos, prev, canli, kapan, n, kutu, kvx, ic, duvar_R, duvar, cekim, itme, dt, r)

        POS[f] = pos
        CANLI[f] = canli
        olay["duvar_R"].append(round(duvar_R, 2))
        olay["duvar_gorunur"].append(1 if duvar else 0)
        if sum(dogan_bu):
            olay["dogma"].append({"kare": f, "sol": dogan_bu[0], "sag": dogan_bu[1]})
        if f % 120 == 0:
            print(f"kare {f}  top {int(np.count_nonzero(canli[:n]))}  {time.time() - t0:.1f} sn", flush=True)

    olay["toplam_top"] = n
    np.savez(KOK / "veri" / "sim.npz", pos=POS[:, :n], canli=CANLI[:, :n], renk=renk[:n], dogum=dogum[:n], olum=olum[:n])
    (KOK / "veri" / "olaylar.json").write_text(json.dumps(olay))
    for e in olay["ezme"]:
        print("ezme", e)
    print("kirilma", olay["kirilma"], "donus", olay["donus"], "toplam", n, f"{time.time() - t0:.1f} sn")


if __name__ == "__main__":
    main()
