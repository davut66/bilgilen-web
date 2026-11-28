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

## Konu dönüşümü (haftanın gününe göre)
- Pazartesi: Türkçe yazım / noktalama (bitişik-ayrı yazım, sık yapılan hatalar)
- Salı: Kafadan matematik (temiz sayılar, ≤2 adım)
- Çarşamba: Tarih (Kurtuluş Savaşı, Cumhuriyet, Osmanlı - kesin tarih/olgu)
- Perşembe: Coğrafya (Türkiye'nin illeri, dağları, gölleri, iklim)
- Cuma: Fen (fizik/kimya/biyoloji temel kavram, formül değil fikir)
- Cumartesi: Genel kültür / "Bunu biliyor muydun?" karışık
- Pazar: Karışık mini deneme (her dersten 1 soru)

## İçerik kuralları
- Hepsi Türkçe, sade ve günlük dil; ders anlatır gibi değil, yarışma havasında.
- 5-7 soru, her soru 2 şıklı (A/B), tek ve tartışmasız doğru cevap; soru+şıklar kısa.
- Kaynak gösterme yok; ama kaynaksız sayı/iddia da yok — emin olunmayan bilgi kullanılmaz.
- Kapak başlığı güçlü bir kanca olsun (soru sayısı + meydan okuma), uydurma yüzde/istatistik yok.
- Kapanış her zaman yorum çağrısı (puan / süre).
- Açıklama: 2-3 kısa satır + "Bilgilen yakında App Store ve Google Play'de." + 4-5 etiket (#yks #tyt ...).
