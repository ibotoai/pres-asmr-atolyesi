# Ayarlar: `scripts/ortak.py` içindeki her düğme

Varyasyonların neredeyse hepsi bu dosyadan yapılır. Simülasyon, kurgu ve ses aynı dosyayı okur, yani bir değer değişince üçü birden uyar.

## Video

| Ad | Değer | Ne yapar |
|---|---|---|
| `W, H, FPS` | 1080, 1920, 60 | Dikey 9:16, Reels/Shorts/TikTok için. Değiştirme. |
| `SURE` | 19.2 | Toplam süre (sn). `T` ile birlikte değişir, aşağıya bak. |
| `ALT_ADIM` | 8 | Her karede fiziğin kaç kez çözüldüğü. Toplar birbirinin içine giriyorsa 10-12 yap (sim yavaşlar). |

## Sahne

| Ad | Değer | Ne yapar |
|---|---|---|
| `CX, CY` | 540, 960 | Çemberin ve presin merkezi. |
| `R` | 430 | Çember yarıçapı (piksel). |
| `r` | 9 | Top yarıçapı. Küçültürsen daha çok top sığar, son ezme daha yoğun görünür. |

## Pres (makine)

| Ad | Değer | Ne yapar |
|---|---|---|
| `T` | 2.4 | Bir kapanış çevriminin süresi (sn). |
| `KAPANMA, BEKLE, ACILMA` | 0.65, 0.30, 0.80 | Çevrimin içindeki üç parça. Toplamı `T`'den küçük olmalı; kalan süre pres açık bekler. |
| `D_ACIK` | 340 | Açıkken çenenin merkezden uzaklığı. |
| `D_KAPALI` | 14 | Tam kapalıyken uzaklık ("I" biçimi). |
| `KOL_K, KOL_Y` | 26, 300 | Çenenin dikey kolunun kalınlığı ve boyu. |
| `FLANS_U, FLANS_K` | 150, 26 | Üst ve alt kanadın uzunluğu ve kalınlığı. Kanat uzadıkça kutu daha çok top yakalar. |
| `pres_d(t)` | fonksiyon | Çenenin t anındaki konumu. Kapanış sona doğru hızlanır (vuruş hissi), açılış yumuşaktır. |

## Renk ve sayı

| Ad | Ne yapar |
|---|---|
| `RENKLER` | 9 renk, sırayla. İlki baştaki tek top, sonuncu kırılmadan önceki son dalga. Siyah zeminde parlayan doygun neon renkler kullan; iki komşu renk birbirine benzemesin. |
| `DOGAN` | Her ezmeden sonra yanlardan kaç yeni top çıkacağı (8 ezme = 8 sayı). Katlanarak büyümeli. Son sayı çemberi taşıracak kadar büyük olmalı (2700 civarı). |
| `DOGMA_SURE` | Her dalganın topları kaç saniyede fışkırtması. Kısa = patlama gibi, uzun = akış gibi. |

## Final ve döngü

| Ad | Değer | Ne yapar |
|---|---|---|
| `KIRILMA_GECIKME` | 0.40 | Son ezmeden kaç sn sonra çemberin gerilmeye başladığı. |
| `KIRILMA_SURE` | 0.22 | Gerilme süresi; sonra çember kırılır, toplar dışarı fırlar. |
| `TURUNCU_DONUS` | 18.70 | Ekrandaki her şeyin silinip çemberin yeniden çizildiği ve ilk topun belirdiği an. `SURE`'den 0.5 sn kadar önce olmalı ki son kare ilk kareyle aynı olsun. |

## Süreyi değiştirmek (ör. 30 sn)

Ezme sayısı = `SURE / T`. Bu bölüm tam sayı olmalı, yoksa döngü dikişli olur.

- Aynı 8 ezme, daha yavaş: `T = 3.75`, `SURE = 30.0`, `KAPANMA, BEKLE, ACILMA` değerlerini oranla büyüt (ör. 1.0, 0.45, 1.25). `TURUNCU_DONUS = 29.5`.
- Daha çok ezme: `T` aynı kalır, `SURE = T * ezme_sayisi`; `RENKLER`'e renk, `DOGAN` ve `DOGMA_SURE`'ye birer değer ekle (`RENKLER` hep `DOGAN`'dan bir uzun).

Değiştirdikten sonra mutlaka `tohum_ara.py` ile tohum yeniden seçilir; eski iyi tohum yeni ayarda iyi olmayabilir.

## Simülasyonun içindeki ince ayarlar (`scripts/sim.py`)

| Yer | Değer | Ne yapar |
|---|---|---|
| `cekim` | 0.9 (az top), 0.6 (çok top) | Topları hafifçe merkeze çeker. Düşükse merkez boş kalır, toplar duvara yapışır. Kırılmada 0. |
| `itme` | 2600 | Kırılmadan sonra topları dışarı iten kuvvet. Düşükse ekran geç boşalır, döngü dönüşü topların üstüne biner. |
| kırılma hızı | 250-700 px/sn | Kırılma anında her topa verilen dışa doğru ilk hız. |
| doğma hızı | (120, 420) ilk 4 dalga, (250, 900) sonrası | Yeni topların fırlama hızı. İlk dalgalar yavaş olmalı ki presin içine düşsünler ve bir sonraki ezmede ezilecek top olsun. |
| sönüm | 0.9996 | Hava sürtünmesi. |
