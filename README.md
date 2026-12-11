# ColorVision

Renk görme eksikliği olan bireyler için gerçek zamanlı görüntü iyileştirme sistemi (üniversite görüntü işleme dersi dönem projesi).

## Yöntem
Görüntüye daltonizasyon uygulanır:
1. sRGB görüntü doğrusal RGB'ye çevrilir.
2. Viénot, Brettel ve Mollon (1999) matrisleriyle protanopi/döteranopi simülasyonu yapılır.
3. Orijinal ile simülasyon arasındaki fark (kaybolan renk bilgisi) hesaplanır.
4. Bu fark, Fidaner, Lin ve Ozguven (2005) hata dağıtım matrisiyle yeşil ve mavi kanallara kaydırılıp orijinale eklenir.

## Kaynaklar
- Viénot, F., Brettel, H., Mollon, J. D. (1999). Digital video colourmaps for checking the legibility of displays by dichromats. Color Research & Application.
- Fidaner, O., Lin, P., Ozguven, N. (2005). Analysis of Color Blindness. Stanford Psych 221 proje raporu.

## Sınırlamalar
- Tıbbi bir araç değildir; renk körlüğünü tedavi etmez.
- Matrisler tam protanopi/döteranopi içindir, hafif renk zayıflıkları için birebir uygun değildir.
- Gerçek renk görme eksikliği olan kullanıcılarla test edilmemiştir.

## Kurulum
1. Sanal ortam oluştur: `python -m venv my_env`
2. Etkinleştir (Windows): `my_env\Scripts\activate`
3. Kütüphaneleri kur: `pip install -r requirements.txt`

## Çalıştırma
`python main.py` (çıkmak için ESC)
