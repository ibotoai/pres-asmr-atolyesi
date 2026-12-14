# Özgün pres videosu yazmak

Temel: `assets/Atolye.html` (yerelde yoksa SKILL.md'deki indirme adresi). İçinde çalışan fizik motoru, kodla üretilen sesler ve 1080x1920 sesli MP4 kaydı var. Özgün videoda motoru baştan yazma; dosyanın kopyasında yalnız istenen parçayı değiştir.

## Dosyanın yapısı
- `MACH` dizisi: makineler. Her makine bir nesne: `segs(t,p,out)` makinenin parçalarını kalın çizgi olarak (`[x1,y1,x2,y2,yarıçap]`) verir, `p` 0 açık 1 kapalı; `zone(x,y,t)` kapanma anında makinenin tam kapalı iç alanı (yalnız orada sıkışan top çoğalır, alan duvarın içinden ölçülür, bol tutulmaz); `emit(x,y,t)` ezilen topun yerine çıkan topun konumu ve hızı; `center` ve `start` ilk topun yeri; `path(c,t)` ezilme parıltısının şekli; `close` kapanma süresi. Yeni makine bu altı işlevle eklenir ve `<select id=machine>`'e bir seçenek yazılır. Çarpışma, hız ve çizim hazır.
- `THEMES` renk listeleri, `BGS` zeminler, `sprite()` top görünümü (top çizimini burada değiştir: çay bardağı, şeker, kalp, logo; çizim 24 piksellik dairenin içinde kalsın ki fizik doğru görünsün).
- `synth(style,i)` sesler: her ses birkaç satırlık bir dalga formülü. Yeni ses için yeni bir dal yaz, `VAR`'a kaç çeşidi olduğunu, `<select id=voice>`'a adını ekle.
- `setCont()` kap biçimi (çember ya da dışbükey çokgen).
- `crush()` çoğalma kuralı; `NF` son top sayısı.

## Dokunma
- `render()`, `mixdown()` ve mp4-muxer kısmı (video ve ses kaydı).
- Tohumlu rastgelelik: fizikte `Math.random()` kullanma, `rng()` kullan; aynı ayar hep aynı videoyu vermeli.
- Video tek topla başlar ve ilk kapanmada çoğalır; bu açılış viral örneklerin hepsinde var, koru.

## Viral olması için
1. **Tek topla başla:** ilk karede tek top, ilk saniyede ilk ezilme. Kural hemen anlaşılsın.
2. **Katlanarak büyüsün:** her ezilmede sayı artsın, ekran dolsun; "ne zaman patlayacak" merakı sona kadar taşısın.
3. **Ses görüntüye kilitli:** her ezilme anında tok, tatmin edici ses.
4. **Tek odak, güçlü kontrast:** koyu zemin, parlak doygun renkler.
5. **Yazı yok ya da çok az:** en fazla kısa bir üst yazı ve kullanıcı adı.
6. **Dikey güvenli alan:** önemli her şey ekranın orta %75'inde.
7. **Akıcı kalsın:** top sayısı en çok 6.000.

## Kontrol listesi
- [ ] Dosya tek HTML, Chrome'da açılıyor, konsolda hata yok.
- [ ] Video tek topla başlıyor, ilk kapanmada çoğalıyor.
- [ ] "Dinle"de ses ezilme anıyla aynı anda.
- [ ] "Video oluştur" bitiyor, "Videoyu indir" sesli MP4 veriyor.
- [ ] Yazılar boşken ekranda yazı yok.
- [ ] Fizikte `Math.random()` yok.
