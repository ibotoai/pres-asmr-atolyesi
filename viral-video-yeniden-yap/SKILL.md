---
name: viral-video-yeniden-yap
description: Çok izlenen kısa bir videoyu (Reels, Shorts, TikTok) referans alıp benzerini kodla, paylaşılmaya hazır MP4 olarak yaparken kullan. "Bu videonun aynısını yap", "şu viral videoyu yeniden yap", "bu videolar neden tutuyor", fizik simülasyonu, satisfying ya da ASMR video isteklerinde.
---
# Viral videoyu yeniden yap

Kullanıcı kod bilmez. Ona dosya değil, Instagram'a doğrudan yüklenecek bir MP4 teslim edersin. Kullanıcının dilinde, sade konuş.

Akış dört adım: çözümle, yap, kendin denetle, teslim et. Kullanıcı sonra "bunun skill dosyasını hazırla" derse beşinci adıma geç.

## 1. Çözümle

Kullanıcı aynı hesabın en çok izlenen 2-3 videosunu bir klasöre koyar ve yollarını verir. Kısa ve maddeler halinde iki şeyi söyle: videolar neden bu kadar izleniyor, aynısını yapmak için ne gerekiyor.

Videoyu izleyemiyorsan (Claude görsel görür, videoyu izleyemez) önce kareye böl:
- `ffprobe` ile süre, kare hızı, çözünürlük ve ses kanalı.
- `ffmpeg` ile saniyede 2 kare ve tek bir kolaj; hareketli anlarda daha sık kare.
- Sesi spektrum görüntüsüne çevir (`ffmpeg -lavfi showspectrumpic`), vuruşların zamanını ve ses yüksekliğini (LUFS) ölç.

Ölçmen gerekenler: ana olayın kaç saniyede bir tekrarlandığı, sayıların nasıl büyüdüğü, renk sırası, sonun ne olduğu, ilk ve son karenin aynı olup olmadığı (döngü), sesin her olayda ne yaptığı. Gemini ya da ChatGPT kullanan biri videoyu doğrudan izletebilir; ikinci göz olarak işe yarar.

## 2. Yap

Kullanıcının kısa isteği yeter, modeli sınırlayan uzun tarif bekleme. Referansta ne olduğunu kendin çıkar, en uygun aracı kendin seç. Tutan yöntem:
- Fizik simülasyonunu tohumlu (seed) yaz: aynı tohum aynı videoyu verir, beğenilen akış sabitlenebilir. Birkaç tohum dene, sayıların en güzel katlandığını seç.
- Kareleri kodla çiz, 1080 × 1920, 60 kare, H.264 ve AAC olarak kodla.
- Sesi kodla üret (darbe, çıtırtı, uğultu, patlama). Dışarıdan müzik ya da ses dosyası kullanma: telif ve Content ID derdi olmaz.
- Videonun ilk ve son karesi aynı olsun: Instagram başa sardığında dikiş görünmez, insanlar fark etmeden bir daha izler.

## 3. Kendin denetle

Teslim etmeden önce çıktıyı referansla yan yana koy ve ölç:
- Olaylar referanstaki sırada ve hızda mı geliyor, sayılar katlanıyor mu?
- Kırılma, boşalma gibi son anlar referanstaki kadar sürüyor mu?
- İlk ve son kare arasındaki fark gözle görülmeyecek kadar küçük mü?
- Ses yüksekliği -14 LUFS civarında, tepe -1 dBFS'nin altında mı?
- Kolajda yazı taşması, siyah kare, donma var mı?

Bulduğun farkı düzelt, yeniden render al. Kusursuz çıkmazsa kalan farkı kullanıcıya dürüstçe söyle; o da izleyip üçüncü göz olarak düzelttirir.

## 4. Teslim et

Dosyanın tam yolunu ver ve kısaca anlat: ne oluyor, sesin içinde ne var, döngü ölçümü. Bir uyarı ekle: birebir kopya video platformlarda "tekrar eden içerik" sayılır, para kazanmayı kapatabilir. Renkleri, makineyi, nesneyi değiştir, kendi tarzını kat. Kullanıcıya bu tarzda başka neler yapılabileceğini öner (başka makine, başka nesne, başka son).

## 5. Skill dosyasına çevir

Kullanıcı "bunun skill dosyasını hazırla" derse bu oturumda neyin işe yaradığını yaz: çözümlemede ölçtüklerin, simülasyonun ayarları, seçilen tohum, render ve ses ayarları, düzeltilen hatalar. Bir sonraki videoda aynı şeyleri baştan anlatmak gerekmesin.

Kullanıcının bu akışta kullandığı promptlar: [references/promptlar.md](references/promptlar.md).
