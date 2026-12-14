# Videoda kullanılan promptlar

Claude Code (Opus 5.5, orta düzey), referans videolar `pres-deneme/kaynak/` klasöründe. Kendi kelimelerinle de yazabilirsin.

## 1. Çözümleme

```
Bu üç video Instagram'da 27, 55 ve 33 milyon izlenen üç video. Hepsi aynı hesabın, konuşma da yazı da yok. Bu videolar neden bu kadar izleniyor? Kısa ve maddeler halinde anlat. Sonra bunun aynısını yapmak için neye ihtiyacımız olduğunu söyle.

"<klasör>\kaynak\27M-pres-renk.mp4"
"<klasör>\kaynak\33M-kepce-ezici.mp4"
"<klasör>\kaynak\55M-disli-kollar.mp4"
```

## 2. Yapma

Modeli uzun tarifle sınırlama, istediğin sonucu söyle:

```
Bu videoyu referans alarak yap. 27 milyon izlendi. Bana video dosyası olarak ver.

- Videoda ne olduğuna bak ve kendin anla.
- Bu videoyu yapmak için en uygun araçları kullan.
- Bana tam kalitede ve eksiksiz bir video hazırla.
- Video Instagram'da paylaşılmaya hazır halde teslim edilsin.
```

## 3. Düzeltme (yalnız gerekirse)

Sonucu kendin izle ve referansla kıyasla. Farkı kendi sözünle söyle:

```
Referansla kıyasla: <ne farklı>. Bunu referansa daha çok benzet.
```

Sık görülenler:
- Ses cılızsa: "Ezilme sesi çok cılız. Daha tok, daha baslı olsun; her ezilmede kısa bir çıtırtı ve altında derin bir güm."
- Pres topları ezmiyorsa: "Pres kapanınca aradaki toplar kenara kaçıyor. Arasında kalan her top ezilsin, yerine yeni renkli toplar çıksın."
- Takılıyorsa: "Toplar çoğalınca takılıyor. Binlerce topta da akıcı olsun."

## 4. Skill dosyası

İş bitince:

```
Bana bunun skill dosyasını hazırla.
```

Bir dahaki sefere aynı şeyleri baştan anlatmazsın; model nerede ne yapacağını ilk seferden daha iyi bilir.
