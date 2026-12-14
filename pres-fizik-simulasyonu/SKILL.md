---
name: pres-fizik-simulasyonu
description: Siyah zeminde neon toplu "pres ve renk savaşı" fizik videosu üretir (1080x1920, 60 fps, dikişsiz döngü, kodla üretilmiş ses). Bir pres kapanıp içindeki topları ezer, ezilen her dalganın yerine katlanarak çoğalan yeni renkte toplar fışkırır, sonunda çember taşıp kırılır ve video başa sarar. "Pres videosu yap", "aynısından bir tane daha", "renkleri değiştir", "30 saniyelik sürümü", "başka makineyle yap" gibi isteklerde kullan.
---

# Pres fizik simülasyonu

Bu skill, Instagram'da on milyonlarca izlenen sessiz, yazısız fizik videolarının bir türünü sıfırdan üretir. Dış görsel, dış ses ya da hazır fizik motoru kullanılmaz: her şey koddan çıkar, telif riski yoktur.

Kullanıcı kod bilmiyor olabilir. Komutları sen çalıştır, ona yalnız sonucu (video dosyası, kısa açıklama) ve zevke bağlı seçimleri göster.

## Videonun anatomisi (neden izleniyor)

- **Tek top, sonra patlama:** Video tek turuncu topla başlar. Gri iki köşeli çene ("[ ]") yatay bir çubuk üstünde kayıp kapanır, içindeki topu ezer, beyaz bir parlama olur ve yanlardan yeni renkte toplar fışkırır.
- **Katlanan büyüme:** Her ezme bir öncekinden çok top doğurur (10, 14, 45, 170, 460, 700, 760, 2700). İzleyici "sonunda ne olacak" diye bekler.
- **Renk savaşı:** Her dalga yeni bir neon renk. Turuncu, lacivert, yeşil, pembe, mavi, sarı, mor, nane, kırmızı.
- **Final:** Son dalga çemberi taşırır, çember gerilir ve kırılır, binlerce top ekrandan saçılır.
- **Dikişsiz döngü:** Çember yeniden çizilir, ortada tek turuncu top belirir. Son kare ilk kareyle aynıdır, video başa sardığında fark edilmez, izleyici ikinci turu izler.
- **Dil yok:** Yazı ve konuşma olmadığı için her ülkede izlenir. Ses (güm, tak, çatırtı, cam kırılması) tatmin hissini taşır.

Bir çevrim 2,4 sn, 8 ezme, toplam 19,2 sn.

## Kurulum (bir kez)

Gerekenler: Python 3.10 ve üstü, `ffmpeg` (komut satırında çalışmalı).

```
pip install numpy numba pillow scipy soundfile
```

Bir çalışma klasörü aç ve komutları hep o klasörün içinden çalıştır. Aşağıda `scripts/` bu skill'in `scripts` klasörü demek; çalışma klasörü başka yerdeyse tam yolunu yaz. Betikler verilerini çalışma klasöründe `veri/` altına, videoyu senin verdiğin yola yazar.

## Üretim, adım adım

1. **Ayarları seç.** Varyasyon isteniyorsa `scripts/ortak.py`'yi düzenle (bkz. "Varyasyonlar"). Her düğmenin anlamı `references/ayarlar.md`'de.
2. **Tohum seç.** `python scripts/tohum_ara.py 1 12`. Her tohum için 8 ezmede kaç top ezildiğini yazar. "iyi" diyenlerden ilk ezmeleri boş olmayan ve sayıları düzgün artanı seç. Mevcut ayarlarda 8 iyi sonuç verir: `1, 2, 2, 9, 27, 213, 333, 341`.
3. **Simülasyon.** `python scripts/sim.py 8` (8 yerine seçtiğin tohum). Birkaç saniye sürer, `veri/sim.npz` ve `veri/olaylar.json` yazar. Çıktının sonunda kırılma ve dönüş karelerini kontrol et: kırılma dönüşten önce olmalı.
4. **Deneme kareleri.** `python scripts/kurgu.py` seçili kareleri `veri/deneme/` altına PNG olarak yazar. `python scripts/montaj.py veri/deneme veri/deneme.jpg` hepsini tek görsele dizer. Bu görsele bak: baştaki turuncu top görünüyor mu, pres ezerken içinde top var mı, sonda çember kırılıyor mu, son karede ekran boş ve tek turuncu top mu var.
5. **Ses.** `python scripts/ses.py` simülasyon olaylarından `veri/ses.wav` üretir. Ses sim'e bağlıdır: sim yeniden çalışınca ses de yeniden üretilir.
6. **Render.** `python scripts/render.py cikti/pres.mp4`. Kareleri işlemcinin çekirdeklerinde paralel çizer, ffmpeg'e verir. 10 çekirdekte yaklaşık 30 sn. Hızlı bakmak için sona `--onizleme` ekle (paylaşım için kullanma).
7. **Kalite kontrolü** (aşağıda), sonra teslim.

## Kalite nasıl ölçülür

- **Döngü dikişi:** `python scripts/dongu_kontrol.py cikti/pres.mp4`. İlk ve son kareyi karşılaştırır. Hedef: farklı piksel %0,01'in altında. Ölçülen: ortalama fark 0,057, farklı piksel %0,002. Yüksek çıkarsa `TURUNCU_DONUS`, `SURE` ve `T` uyumunu kontrol et.
- **Tohum:** İlk 3 ezmede en az 1 top ezilmeli. Boş pres kapanırsa videonun başı ölü görünür ve izleyici kaçar. Kötü tohumda ayar değil tohum değişir.
- **Ses:** `python scripts/ses_olc.py veri/ses.wav`. Hedef yükseklik -14 ile -12 LUFS arası, wav'da tepe -1 dBFS. Ezme anlarında birer patlama listelenmeli, her ezme 2,4 sn arayla, giderek uzun ve güçlü: son patlama en uzunu (kırılmayla birleşir). Referans videoyla kıyaslamak için iki dosyayı yan yana ver: `python scripts/ses_olc.py cikti/pres.mp4 referans.mp4`.
- **Göz kontrolü:** Bitmiş videodan birkaç kare (`ffmpeg -ss 17.5 -i cikti/pres.mp4 -frames:v 1 kare.png`) ya da 4. adımdaki montaj. Sesi model dinleyemez: kullanıcıya dinlet, yorumunu al.

## Teslim

- Dosya: 1080x1920 (9:16), 60 fps, H.264 High, yuv420p, bt709, `+faststart`, AAC 192k 48 kHz stereo. `render.py` bunu kendiliğinden yazar. Bu ayarlar Instagram, TikTok, YouTube Shorts ve tarayıcıda (Chrome) sorunsuz oynar.
- Boyut 28 MB civarı, süre 19,2 sn.
- Kullanıcıya söyle: dosya yolu, süre, boyut, ezilen top sayıları, döngü ölçümü, sesin tamamen kodla üretildiği (Content ID riski yok) ve sesi dinlemesi gerektiği.
- Yeni sürümde eski dosyanın üstüne yazma: `pres-v2.mp4`, `pres-mavi.mp4` gibi ad ver.

## Varyasyonlar

Hepsi `scripts/ortak.py`'de. Ayrıntı `references/ayarlar.md`.

- **Renk sırası:** `RENKLER` listesindeki RGB değerlerini değiştir ya da sırasını çevir. İlk renk baştaki tek top, son renk kırılmadaki dalga. Siyah zeminde doygun neon renkler en iyi sonucu verir; komşu iki renk birbirine benzememeli.
- **Top sayısı:** `DOGAN`. Katlanarak artmalı. Son değer çemberi taşıracak kadar büyük kalmalı. Toplam top sayısı arttıkça sim ve render yavaşlar (5.000 top sorunsuz).
- **Top boyutu:** `r`. Küçük top daha kalabalık ve "kum gibi" bir final verir.
- **Süre:** `SURE / T` tam sayı olmalı. 30 sn için örnek `references/ayarlar.md`'de.
- **Makine:** Çenenin biçimi `KOL_K, KOL_Y, FLANS_U, FLANS_K` ile, hareketi `pres_d(t)` ile değişir. Tamamen başka bir makine (dişli, kepçe, ezici silindir) için `sim.py` içindeki `presin_kutulari(d)` makineyi dikdörtgenler listesi olarak tanımlar: fizik her karede bu dikdörtgenleri duvar sayar. Yeni makine = yeni dikdörtgen listesi ve hareket fonksiyonu, `kurgu.py`'de de çizimi (çene sprite'ı). Ezme koşulu (`ic[2] - ic[0] < 2 * r * 1.05`) yeni makineye göre yeniden yazılır.
- **Ses:** `scripts/ses.py` katmanlardan oluşur: motor uğultusu, ezmede "güm" ve madeni "tak", ezilen top sayısıyla uzayan çatırtı, doğan toplarda küçük çıtırtılar, kırılmada cam ve patlama, dönüşte ince tını. Her katmanın kazancı `koy(..., kazanc, pan)` çağrısındadır. Daha tok çatırtı için çatırtının bant geçirgen frekanslarını düşür, daha yumuşak için kazancını azalt.
- **Görünüm:** `scripts/kurgu.py`. Ezme parlaması `0.85 * g` ve `0.22 * g` satırlarında, top kenar koyuluğu sprite fonksiyonunda, çember kalınlığı `_halka` çağrılarında.

Her değişiklikten sonra sıra: tohum ara, sim, deneme kareleri, ses, render, kontrol. Zevke bağlı seçimlerde (renk, süre, makine) kullanıcıya önce deneme karelerini göster, render'ı onaylayınca al.

## Bilinen tuzaklar

1. **Çember döngüde ikinci kez kırılıyordu.** Dönüş anında (`TURUNCU_DONUS`) çember yeniden kuruluyor, ama kırılma kodu hala "kırılma zamanı geçti" diye görüp çemberi tekrar kırıyordu; son karelerde turuncu top bir anda dışarı fırlıyordu. Düzeltme: kırılma bloğu `and not donus_yapildi` koşuluyla korunur, dönüşten sonra bir daha çalışmaz. Kırılmayla ilgili kodu değiştirirsen bu koşulu kaldırma.
2. **Patlamadan sonra ekran çabuk boşalmıyordu.** Kırılmadan sonra toplar ekrandan yeterince hızlı çıkamıyor, dönüşte yeni çember topların üstüne çiziliyor ve döngü dikişli oluyordu. Düzeltme: çevrim 2,5'ten 2,4 sn'ye, süre 20'den 19,2 sn'ye indi (8 tam çevrim), son ezmeden kırılmaya geçen süre 0,62'den 0,40 sn'ye kısaldı, dönüş 19,35'ten 18,70 sn'ye alındı (toplara 0,6 sn uçuş süresi kalsın diye), kırılma sonrası dışa itme kuvveti (`itme`) 1400'den 2600'e çıktı. Süreyi ya da çevrimi değiştirirsen kırılma ile dönüş arasında en az 0,6 sn bırak ve dönüş karesinde ekranda top kalmadığını deneme karesiyle kontrol et.
3. **Aynı bekleyişte birden çok ezme.** Pres kapalı beklerken ezme koşulu her alt adımda doğru olduğu için bir çevrimde birkaç dalga doğuyordu. `son_cevrim` koruması çevrim başına tek ezme sağlar.
4. **Baştaki turuncu top görünmüyordu.** Yeni doğan toplar küçükten büyüyerek belirir; ilk kare 0. karede doğduğu için 0,3 boyutta, neredeyse görünmezdi. Düzeltme: 0. karede doğan top tam boyutta çizilir. Döngü için de önemli, çünkü ilk kare son kareyle eşleşmeli.
5. **İlk ezmelerde pres boş kapanıyordu.** İlk dalgalar hızlı fırlarsa toplar presin dışına kaçar, sonraki ezmede ezilecek top kalmaz. Düzeltme: ilk 4 dalga yavaş fışkırır, merkeze hafif çekim (`cekim`) vardır ve tohum `tohum_ara.py` ile seçilir.
6. **Merkez boş, toplar duvara yapışık.** Merkez çekimi zayıfken (0,25) kalabalık dalgalarda ortada delik açılıyordu. 0,6 yeterli.
7. **Stereo çatırtıda metalik ses.** Sağ kanalı sol kanalın kaydırılmış kopyası yapınca tarak filtresi etkisi oluşuyor. Her kanalın gürültüsü ayrı üretilir.
8. **AAC tepe aşımı.** Wav'da tepe -1 dBFS iken AAC'ye çevrilince gerçek tepe +1 dBFS'e çıkabiliyor. Platformlar sesi yeniden kodladığı için sorun çıkmadı; daha temiz isteniyorsa `ses.py`'nin son satırlarındaki `-1` değerini `-2` yap.
9. **Parlama ve kenarlar çok sert.** Ezme parlaması 1,3 iken ekran tamamen beyaza dönüyordu, 0,85 dengeli. Top kenarı rengin 0,72'si iken toplar kirli görünüyordu, 0,86 temiz.

## Dosyalar

- `scripts/ortak.py`: bütün ayarlar (video, sahne, pres, renk, sayı, final zamanlaması).
- `scripts/sim.py`: fizik. numba ile kendi Verlet motoru: ızgarayla çarpışma, kare başına 8 alt adım, hareketli dikdörtgen pres, çember duvarı, kapana kısılan toplar ve ezme, kırılma ve dönüş. Girdi: tohum. Çıktı: `veri/sim.npz`, `veri/olaylar.json`.
- `scripts/kurgu.py`: kare çizimi. `kare(i)` yalnız kare numarasına bağlıdır, bu yüzden paralel çizilir. Doğrudan çalıştırılırsa deneme kareleri yazar.
- `scripts/ses.py`: kodla ses, `veri/ses.wav` (48 kHz, 24 bit, stereo).
- `scripts/render.py`: paralel çizim ve ffmpeg ile teslim MP4'ü.
- `scripts/tohum_ara.py`: tohum seçimi.
- `scripts/dongu_kontrol.py`: ilk ve son kare farkı.
- `scripts/ses_olc.py`: yükseklik, tepe ve ezme patlamaları.
- `scripts/montaj.py`: deneme karelerini tek görsele dizer.
- `references/ayarlar.md`: her ayarın anlamı ve süre değiştirme tarifi.
