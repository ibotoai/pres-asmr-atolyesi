<p align="center">
  <img src="assets/kapak.jpg" alt="Pres ASMR Atölyesi: tek top, her ezilmede çoğalır" width="100%">
</p>

<p align="center">
  <a href="https://github.com/ibotoai/pres-asmr-atolyesi/releases/latest/download/Atolye.html"><img src="https://img.shields.io/badge/at%C3%B6lye-indir-FC7428" alt="Atölyeyi indir"></a>
  <a href="https://www.youtube.com/@ibotoai"><img src="https://img.shields.io/badge/YouTube-@ibotoai-1F1C19?logo=youtube&logoColor=white" alt="YouTube @ibotoai"></a>
  <br><sub>Ücretsiz · hesap yok · kurulum yok · 1080 × 1920 sesli MP4</sub>
</p>

Hidrolik pres kapanır, top ezilir, yerine renk renk yenileri fışkırır. Instagram'da 55, 33 ve 27 milyon izlenen bu videoların aynı tarzını sen de yap: Reels, TikTok ve Shorts'a doğrudan yüklenir. [YouTube kanalımdaki](https://www.youtube.com/@ibotoai) video için hazırladım.

## 1. Yol: linki yapay zekana ver

<p align="center">
  <img src="assets/link.jpg" alt="Linki ve isteği Claude'a yapıştır, sana hazır atölyeyi mi kendi tarzını mı istediğini sorsun" width="100%">
</p>

Aşağıdaki kutunun sağ üstündeki **kopyala** düğmesine bas. Claude, ChatGPT ya da Gemini'yi aç, yapıştır ve gönder:

```
https://github.com/ibotoai/pres-asmr-atolyesi bu repoyu kullanarak bana pres ASMR videosu yap.
```

Yapay zekan sana iki yol sunar:
- **Hazır atölye:** aşağıdaki sayfayı indirmeni ve ayarları seçmeni anlatır.
- **Senin tarzın:** ne istersen o ezilir, o çoğalır. Çay bardakları, şekerler, logon... Top bile şart değil. Sana kendi atölyeni yazar.

## 2. Yol: hazır atölyeyi kendin indir

<p align="center">
  <img src="assets/atolye.jpg" alt="Pres Atölyesi: makine, kap, renk, zemin ve ses seçilir, video indirilir" width="100%">
</p>

<p align="center">
  <a href="https://github.com/ibotoai/pres-asmr-atolyesi/releases/latest/download/Atolye.html"><img src="assets/indir.png" alt="Atolye.html'i indir" width="300"></a>
</p>

1. Yukarıdaki düğmeye bas, `Atolye.html` iner.
2. İnen dosyaya çift tıkla, bilgisayarda **Chrome** ya da **Edge** ile açılsın. Telefonda çalışmaz.
3. Makineyi, kabı, renkleri, zemini ve sesi seç. İstersen kullanıcı adını ve üst yazıyı yaz. **Dinle** ile önizle; aynı ayarla başka akış için **Başka varyasyon**, karar veremezsen **Sürpriz ayar**.
4. **Video oluştur**'a bas, bitince **Videoyu indir**.

<p align="center">
  <img src="assets/cesit.jpg" alt="Aynı atölyeden çıkan yedi farklı pres videosu" width="100%">
</p>

> Aynı ayarlarla çok sayıda benzer video atarsan platformlar bunu tekrar eden içerik sayabilir. Renkleri, yazıyı ve süreyi değiştir, kendi tarzını kat.

## Videoda kullandıklarım

**Viral videoyu Claude'la yeniden yapma akışı:** videoda kullandığım promptlar [`viral-video-yeniden-yap/`](viral-video-yeniden-yap/SKILL.md) klasöründe. Referans videoları çözümlet, kısa bir istekle yaptır, sonucu kıyaslayıp düzelttir, en sonda skill dosyasına çevir. Pres dışındaki viral videolarda da işe yarar.

**Videonun sonunda hazırlattığım skill:** video bitince Claude'a "bunu başka varyasyonlarla ve bu kalitede tekrar yapabilmem için gereken skill dosyasını hazırlar mısın?" dedim. Çıkan skill [`pres-fizik-simulasyonu/`](pres-fizik-simulasyonu/SKILL.md) klasöründe: fizik simülasyonu, kodla üretilen ses, döngü kontrolü ve bilinen tuzaklar, betikleriyle birlikte. Claude Code'da bu klasörü açıp "pres videosu yap" ya da "renkleri değiştir" demen yeter. Python ve ffmpeg gerekir.

<details>
<summary><b>Claude'a beceri olarak kur (isteğe bağlı)</b></summary>

Linki her seferinde vermek istemiyorsan:
- **claude.ai:** [pres-asmr-atolyesi.zip](https://github.com/ibotoai/pres-asmr-atolyesi/releases/latest/download/pres-asmr-atolyesi.zip) dosyasını indir (açma). Ayarlar'da kod çalıştırma açık olsun, Skills bölümünden ZIP'i yükle. Sonra yeni sohbette "pres ASMR videosu yapalım" yaz. Videodaki akış için [viral-video-yeniden-yap.zip](https://github.com/ibotoai/pres-asmr-atolyesi/releases/latest/download/viral-video-yeniden-yap.zip) dosyasını da aynı yolla yükleyebilirsin.
- **Claude Code / Codex:** bu repoyu klonla ve klasöründe "pres ASMR videosu yapalım" yaz; talimatları kendisi okur.

</details>

<details>
<summary><b>Yapay zekalar için ve dosyalar</b></summary>

Bu repoyu okuyan bir yapay zeka isen: talimatların tamamı [`pres-asmr-atolyesi/SKILL.md`](pres-asmr-atolyesi/SKILL.md) dosyasında ([ham hali](https://raw.githubusercontent.com/ibotoai/pres-asmr-atolyesi/main/pres-asmr-atolyesi/SKILL.md)). Önce onu oku ve adım adım uygula; kullanıcıya ilk olarak hazır atölyeyi mi yoksa kendi tarzında özgün bir videoyu mu istediğini sor.

- `Atolye.html`: hazır atölye (internetsiz çalışır)
- `pres-asmr-atolyesi/`: atölyenin yapay zeka talimatları ve rehberi
- `viral-video-yeniden-yap/`: videodaki akış ve promptlar
- `pres-fizik-simulasyonu/`: videonun sonunda Claude'a hazırlattığım skill ve betikleri
- `assets/`: bu sayfanın görselleri

mp4-muxer (MIT) atölye dosyasının içinde kullanılır.

</details>

---

<p align="center"><sub>iboto · <a href="https://www.youtube.com/@ibotoai">YouTube</a> · <a href="https://x.com/ibotoai">X</a></sub></p>
