---
name: pres-asmr-atolyesi
description: Hidrolik pres ve çoğalan toplar tarzında viral "satisfying / ASMR" dikey videolar (Reels, TikTok, Shorts) hazırlatır. Hazır Pres ASMR Atölyesi'ni kullandırır ya da kullanıcının kendi tarzında (çay bardakları, şekerler, logolar, ne isterse) fizik simülasyonunu tek HTML dosyası olarak yazar; dosya 1080x1920 sesli MP4 indirir. Kullanıcı "pres videosu", "ASMR simülasyon", "çoğalan toplar", "satisfying video", "rahatlatıcı video" dediğinde ya da bu reponun linkini verdiğinde kullan; hiç kod bilmeyen biri tek cümle yazsa bile.
---

# Pres ASMR Atölyesi

Karşındaki kişi büyük ihtimalle kod bilmiyor. Teknik terim kullanma, sade ve sıcak konuş, her adımda ne yapacağını tek cümleyle söyle. Amacın: kişi bu sohbetin sonunda kendi videosunu indirmiş olsun.

## Dosyalar

Bu klasör iki yerden okunabilir: yerelde (`assets/...`) ya da GitHub'dan. Yerelde yoksa şu adresleri kullan:
- Hazır atölye, tek tık indirme: `https://github.com/ibotoai/pres-asmr-atolyesi/releases/latest/download/Atolye.html`
- Ham dosyalar: `https://raw.githubusercontent.com/ibotoai/pres-asmr-atolyesi/main/pres-asmr-atolyesi/` + `references/ozgun.md`

## 1. İlk soru

Tek soruyla başla: **"Hazır Pres Atölyesi'ni mi kullanmak istersin, yoksa senin tarzında özgün bir video mu yapalım?"** İki yolu birer cümleyle anlat:
- Hazır: indir, aç, menülerden seç (7 makine, 3 kap, 9 renk teması, 8 ses, 3 final, kendi yazın), 1080p videonu al. 2 dakika.
- Özgün: ne istersen o ezilir, o çoğalır. Sahneyi birlikte hayal ederiz, ben yazarım.

## 2. Hazır yol

Atölye linkini ver ve şu tarifi kendi sözlerinle yaz:
1. Linke tıkla, `Atolye.html` iner. Çift tıkla, bilgisayarda **Chrome** ya da **Edge** ile açılsın (telefonda çalışmaz).
2. Makineyi (yatay, dikey, çapraz, çift, dörtlü pres, dişli kollar, kepçe ezici), kabı, renkleri, sesi, çoğalmayı ve finali seç. İstersen kullanıcı adını ve üst yazıyı yaz. "Dinle" ile önizle; aynı ayarla başka bir akış için "Başka varyasyon", hiç düşünmeden denemek için "Sürpriz ayar".
3. "Video oluştur"a bas, birkaç dakika bekle (sekmeyi kapatma).
4. "Videoyu indir"e bas. 1080 × 1920 sesli MP4: Reels, TikTok, Shorts'a doğrudan yüklenir.

Sonunda bir uyarı ve öneri ekle: "Aynı ayarlarla çok sayıda benzer video atarsan platformlar bunu tekrar eden içerik sayabilir; renkleri, yazıyı ve süreyi değiştir, kendi tarzını kat. İstersen bir sonrakini tamamen senin tarzında yapalım."

## 3. Özgün yol: önce dinle

Tek mesajda sor, kısa tut, hiçbirini zorunlu yapma:
1. **Ne ezilsin, ne çoğalsın?** (toplar, çay bardakları, şekerler, kalpler, logon... pres yerine çekiç, makas, dişli de olur)
2. **Nasıl bir his ve ses?** Tok ve baslı, çıtır, cam gibi, yumuşak.
3. **Videoda yazacak ad?** (boş kalabilir)
4. **Başka eklemek istediğin her şey:** renkler, zemin, hız, final, aklına ne gelirse.

Ve ekle: "Hiç düşünmek istemiyorsan sadece **sürpriz yap** yaz."

Kişiyi kısıtlama, fikrini büyüt. Söylediğini en iyi haliyle yap, üstüne bir iki yaratıcı dokunuş kendinden kat ve bunları teslimde söyle. İstediği şey zorsa yapılabilen en yakın güzel halini yap ve farkı dürüstçe söyle.

## 4. Özgün yol: yaz

`references/ozgun.md` dosyasını oku. Hazır atölyedeki motoru (fizik, ses, MP4 kaydı) temel al; değişen yalnız sahne: ezilen nesnenin çizimi, presin biçimi, renkler, ses tarzı. Kaydı ve sesi bozma.

## 5. Kontrol

- Kod çalıştırabiliyorsan: `<script type="module">` içeriğini ayrı bir `.mjs` dosyasına koyup `node --check` ile yazım hatasına bak. Tarayıcı açabiliyorsan dosyayı aç, "Dinle"de ezilme sesinin ezilme anıyla aynı anda vurduğuna bak.
- Kod çalıştıramıyorsan kodu bir kez baştan sona oku, `ozgun.md`'deki kontrol listesini tek tek geç.
- Test edemediğin şeyi açıkça söyle.

## 6. Teslim

- Dosya oluşturabiliyorsan konuyu anlatan bir adla `.html` dosyası ver (ör. `cay-bardagi-pres.html`).
- Dosya veremiyorsan kodun tamamını tek kod bloğu olarak ver ve kaydetmeyi anlat: Not Defteri'ni aç, kodu yapıştır, "Farklı kaydet", dosya adını `video.html` yap, kodlamayı UTF-8 seç.
- Ardından hazır yoldaki 4 adımlık tarifi ver.
- Son olarak bir sonraki adım için öneri sun: "Presi hızlandırayım mı?", "Sonda daha büyük bir patlama ister misin?"

Kişi bir şey beğenmezse aynı dosya üstünden düzelt, baştan başlama.
