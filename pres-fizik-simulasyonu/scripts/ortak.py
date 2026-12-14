"""Simülasyon, kurgu ve ses için ortak sabitler (1080x1920, 60 fps, 19,2 sn, döngülü)."""
import math

W, H, FPS = 1080, 1920, 60
SURE = 19.2
N_KARE = int(SURE * FPS)
ALT_ADIM = 8

CX, CY = 540.0, 960.0
R = 430.0          # çember yarıçapı
r = 9.0            # top yarıçapı

# pres: iki köşeli çene, çubuk üstünde
T = 2.4            # bir kapanış çevrimi; 19,2 sn = 8 çevrim, video başa kusursuz sarar
D_ACIK = 340.0     # çene dikey kolunun merkezden uzaklığı (açık)
D_KAPALI = 14.0    # tam kapalı ("I" biçimi)
KOL_K = 26.0       # dikey kol kalınlığı
KOL_Y = 300.0      # dikey kol boyu
FLANS_U = 150.0    # üst/alt kanat uzunluğu
FLANS_K = 26.0     # kanat kalınlığı

KAPANMA, BEKLE, ACILMA = 0.65, 0.30, 0.80

RENKLER = [
    (255, 140, 40),   # turuncu (ilk top)
    (70, 50, 255),    # lacivert
    (60, 255, 90),    # yeşil
    (255, 40, 110),   # pembe
    (40, 190, 255),   # gök mavisi
    (255, 235, 20),   # sarı
    (175, 45, 255),   # mor
    (40, 245, 150),   # nane
    (255, 60, 30),    # kırmızı
]
# k. ezmeden sonra çıkan top sayısı (renk k+1)
DOGAN = [10, 14, 45, 170, 460, 700, 760, 2700]
DOGMA_SURE = [0.25, 0.25, 0.25, 0.3, 0.35, 0.4, 0.4, 0.55]
KIRILMA_GECIKME = 0.40   # son ezmeden kaç sn sonra çember kırılır
KIRILMA_SURE = 0.22
TURUNCU_DONUS = 18.70    # döngü için ilk top yeniden belirir


def _yumusak(x):
    return 0.5 - 0.5 * math.cos(math.pi * x)


def pres_d(t):
    u = t % T
    if u < KAPANMA:
        s = u / KAPANMA
        s = s * s * (3 - 2 * s) * 0.35 + s * s * 0.65   # sona doğru hızlanan vuruş
        return D_ACIK + (D_KAPALI - D_ACIK) * s
    u -= KAPANMA
    if u < BEKLE:
        return D_KAPALI
    u -= BEKLE
    if u < ACILMA:
        return D_KAPALI + (D_ACIK - D_KAPALI) * _yumusak(u / ACILMA)
    return D_ACIK
