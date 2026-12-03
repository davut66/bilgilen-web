# Günlük @bilgilen.app paylaşım görevi

Bu dosya her gün çalışan zamanlanmış görevin talimatıdır. Davut (sahibi) her gün otomatik paylaşım istedi, her post için ayrıca onay istemiyor.

## Akış
1. `ig/gecmis.md` dosyasını oku; son 14 günde işlenen konuları ve soruları tekrar etme.
2. Bugünün konusunu seç (aşağıdaki dönüşüm), soru setini yaz.
3. Her cevabı tek tek doğrula (hesaplamaları Python'la çalıştır; Türkçe yazımı TDK kurallarına göre kontrol et; tarih/coğrafya bilgisini emin değilsen web'de ara). Emin olamadığın soruyu çıkar.
4. `python3 ig/tools/carousel.py spec.json ig/YYYY-MM-DD/<konu-slug>` ile görselleri üret, birkaçını aç ve taşma / bozuk karakter var mı bak.
5. Commit + push (`main`). GitHub Pages yayını 1-2 dk sürer; bekle.
6. Windsor `create_carousel_post` ile hesap 17841448883372145'e paylaş. URL: `https://davut66.github.io/bilgilen-web/ig/YYYY-MM-DD/<konu-slug>/01.jpg` ... Instagram görseli çekemezse 2 dk bekleyip bir kez daha dene.
7. `ig/gecmis.md`'ye satır ekle (media id ile), commit + push.
8. Davut'a Türkçe kısa mesaj: ne paylaşıldı, konu, link/ID. Sorun çıktıysa ne olduğunu ve yayınlanmadığını açıkça yaz.

## Haftalık plan (ders + post türü)
Davut sürekli test paylaşılmasını istemedi; haftada yalnızca 2 gün test, diğer günler farklı türler.
- Pazartesi: Türkçe yazım / noktalama → **Sık yapılan hata** (yanlış/doğru kartları)
- Salı: Matematik → **Ezber kodu / ipucu** (kafadan işlem kısayolları, pratik yollar; her kartta bir örnek)
- Çarşamba: Tarih → **Mini konu özeti** (tek konu, 5-6 kartta sırayla: Kurtuluş Savaşı, Cumhuriyet, Osmanlı)
- Perşembe: Coğrafya → **Test** (5-7 soru, 2 şık)
- Cuma: Fen → **Bunu biliyor muydun?** (temel kavram, formül değil fikir)
- Cumartesi: Genel kültür → **Bunu biliyor muydun?** (karışık)
- Pazar: Karışık mini deneme → **Test** (her dersten 1 soru)

Test günleri `questions` spec'i, diğer günler `"type": "cards"` spec'i kullanılır (biçim `ig/tools/carousel.py` başında). `gecmis.md`'deki "Tür" sütununa post türünü yaz (Test / Sık yapılan hata / İpucu / Konu özeti / Bunu biliyor muydun?).

## İçerik kuralları
- Hepsi Türkçe, sade ve günlük dil; ders anlatır gibi değil, yarışma havasında.
- Test: 5-7 soru, her soru 2 şıklı (A/B), tek ve tartışmasız doğru cevap; soru+şıklar kısa.
- Kart türleri: 5-7 kart; başlık kısa, açıklama 1-3 cümle. Her bilgi/kural tek tek doğrulanır (test cevapları gibi).
- Kaynak gösterme yok; ama kaynaksız sayı/iddia da yok — emin olunmayan bilgi kullanılmaz.
- Kapak başlığı güçlü bir kanca olsun (soru/kart sayısı + merak), uydurma yüzde/istatistik yok.
- Kapanış: testte yorum çağrısı (puan / süre); kart türlerinde kaydet / arkadaşına gönder çağrısı.
- Açıklama: 2-3 kısa satır + "Bilgilen yakında App Store ve Google Play'de." + 4-5 etiket (#yks #tyt ...).
