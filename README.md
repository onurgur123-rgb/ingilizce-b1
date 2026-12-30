# İngilizce B1 – Kelime Öğren

Türkçe konuşanlar için sıfırdan B1 düzeyine İngilizce kelime ve dil bilgisi çalışma uygulaması.
Kurulum ve üyelik gerektirmez; ilerleme yalnızca kullanıcının kendi cihazında saklanır.

## İçerik

- 2.384 kelime (A1, A2, B1): Türkçe karşılık, okunuş, örnek cümle ve seslendirme
- Aralıklı tekrar (FSRS algoritması, `ts-fsrs`)
- 24 dil bilgisi dersi ve cümle kurma alıştırmaları
- Zorlanılan kelimeler listesi, pratik modları, yedek alma ve yükleme

## Kullanım

- **Telefonda (internetsiz):** Yayımlanan adresi tarayıcıda açın, ardından “Ana Ekrana Ekle”yi seçin.
  İlk açılıştan sonra internet gerekmez.
- **Bilgisayarda (internetsiz):** `ingilizce-b1.html` dosyasını indirip çift tıklayın.

## Klasörler

| Klasör / dosya | Açıklama |
|---|---|
| `docs/` | Yayımlanan site (GitHub Pages bu klasörü sunar) |
| `ingilizce-b1.html` | Tek dosyalık çevrimdışı sürüm |
| `build/app.html` | Uygulamanın kaynak şablonu |
| `build/words.json` | Kelime verisi |
| `build/grammar.js` | Dil bilgisi dersleri |
| `build/build.py` | Çıktıları üreten betik |

## Yeniden üretme

```bash
cd build
npm install
npx esbuild fsrs-entry.js --bundle --minify --format=iife --outfile=fsrs.min.js
python3 build.py
```

İçerik değiştiğinde `docs/sw.js` içindeki `CACHE` sürümünü artırın; aksi hâlde telefonlar eski sürümü göstermeye devam eder.

## Kaynaklar

- Kelime listesi ve seviyeler: Oxford 3000 (A1–B1) temel alınmıştır.
- Sıklık sıralaması: hermitdave/FrequencyWords
- Türkçe karşılıklar, örnek cümleler ve dil bilgisi dersleri bu proje için yazılmıştır.
