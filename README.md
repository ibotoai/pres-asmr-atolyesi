# Pres ASMR Atölyesi

Hidrolik pres ve çoğalan toplar: milyonlarca izlenen "satisfying / ASMR" videolarını kendin yap. 1080 × 1920, sesli MP4; Reels, TikTok ve Shorts'a doğrudan yüklenir. Ücretsiz, hesap ya da kurulum yok.

@ibotoai YouTube videosu için hazırlandı.

## En kolay yol: linki yapay zekana ver

Bu sayfanın linkini kopyala, kullandığın yapay zekaya (Claude, ChatGPT, Gemini...) yapıştır ve şunu yaz:

> Bu repoyu kullanarak bana pres ASMR videosu yap.

O sana iki yol sunar:
- **Hazır atölye:** tek topla başlar, her ezilmede çoğalır. 7 makine (yatay, dikey, çapraz, çift, dörtlü pres, dişli kollar, kepçe ezici), 3 kap, 9 renk teması, 5 zemin, 5 top görünümü, 8 ses, 3 final, kendi yazın. İndir, seç, videonu al.
- **Senin tarzın:** ne istersen o ezilir, o çoğalır. Çay bardakları, şekerler, logon... Top bile şart değil.

## Hazır atölyeyi kendin indir

1. **[Atolye.html'i indir](https://github.com/ibotoai/pres-asmr-atolyesi/releases/latest/download/Atolye.html)** (tek tık).
2. İnen dosyaya çift tıkla, bilgisayarda **Chrome** ya da **Edge** ile açılsın. Telefonda çalışmaz.
3. Ayarlarını seç; istersen kullanıcı adını ve üst yazıyı yaz. **Dinle** ile önizle. Aynı ayarla başka akış için **Başka varyasyon**, karar veremezsen **Sürpriz ayar**.
4. **Video oluştur**'a bas, bitince **Videoyu indir**.

Bir uyarı: aynı ayarlarla çok sayıda benzer video atarsan platformlar bunu tekrar eden içerik sayabilir. Renkleri, yazıyı ve süreyi değiştir, kendi tarzını kat.

## Claude'a beceri olarak kur (isteğe bağlı)

- **claude.ai:** [pres-asmr-atolyesi.zip](https://github.com/ibotoai/pres-asmr-atolyesi/releases/latest/download/pres-asmr-atolyesi.zip) dosyasını indir (açma). Ayarlar'da kod çalıştırma açık olsun, Skills bölümünden ZIP'i yükle. Sonra yeni sohbette "pres ASMR videosu yapalım" yaz.
- **Claude Code / Codex:** bu repoyu klonla ve klasöründe "pres ASMR videosu yapalım" yaz; talimatları kendisi okur.

## Videodaki akış: viral videoyu Claude'la yeniden yap

Videoda kullandığım promptlar ve akış [`viral-video-yeniden-yap/`](viral-video-yeniden-yap/SKILL.md) klasöründe: referans videoları çözümlet, kısa bir istekle yaptır, sonucu kıyaslayıp düzelttir, en sonda skill dosyasına çevir. Pres dışındaki viral videolarda da işe yarar. Claude'a kurmak için [viral-video-yeniden-yap.zip](https://github.com/ibotoai/pres-asmr-atolyesi/releases/latest/download/viral-video-yeniden-yap.zip) dosyasını yukarıdaki gibi yükle.

## Videonun sonunda hazırlattığım skill

Video bitince Claude'a "bunu başka varyasyonlarla ve bu kalitede tekrar yapabilmem için gereken skill dosyasını hazırlar mısın?" dedim. Çıkan skill [`pres-fizik-simulasyonu/`](pres-fizik-simulasyonu/SKILL.md) klasöründe: fizik simülasyonu, kodla üretilen ses, döngü kontrolü ve bilinen tuzaklar, betikleriyle birlikte. Claude Code'da bu klasörü açıp "pres videosu yap" ya da "renkleri değiştir" demen yeter. Python ve ffmpeg gerekir.

## Yapay zekalar için

Bu repoyu okuyan bir yapay zeka isen: talimatların tamamı [`pres-asmr-atolyesi/SKILL.md`](pres-asmr-atolyesi/SKILL.md) dosyasında ([ham hali](https://raw.githubusercontent.com/ibotoai/pres-asmr-atolyesi/main/pres-asmr-atolyesi/SKILL.md)). Önce onu oku ve adım adım uygula; kullanıcıya ilk olarak hazır atölyeyi mi yoksa kendi tarzında özgün bir videoyu mu istediğini sor.

## Dosyalar

- `Atolye.html`: hazır atölye (internetsiz çalışır)
- `pres-asmr-atolyesi/`: atölyenin yapay zeka talimatları ve rehberi
- `viral-video-yeniden-yap/`: videodaki akış ve promptlar
- `pres-fizik-simulasyonu/`: videonun sonunda Claude'a hazırlattığım skill ve betikleri

mp4-muxer (MIT) dosyanın içinde kullanılır.
