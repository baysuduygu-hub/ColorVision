import cv2
import numpy as np

# Viénot, Brettel ve Mollon (1999) simülasyon matrisleri (doğrusal RGB için)
PROTANOPI_MATRISI = np.array([
    [0.11238, 0.88762, 0.00000],
    [0.11238, 0.88762, 0.00000],
    [0.00401, -0.00401, 1.00000],
], dtype=np.float32)

DOTERANOPI_MATRISI = np.array([
    [0.29275, 0.70725, 0.00000],
    [0.29275, 0.70725, 0.00000],
    [-0.02234, 0.02234, 1.00000],
], dtype=np.float32)

# Fidaner, Lin ve Ozguven (2005) hata dağıtım matrisi
HATA_DAGITIM_MATRISI = np.array([
    [0.0, 0.0, 0.0],
    [0.7, 1.0, 0.0],
    [0.7, 0.0, 1.0],
], dtype=np.float32)

# Profil adından matrisi bulmak için sözlük
PROFILLER = {
    "protanopi": PROTANOPI_MATRISI,
    "doteranopi": DOTERANOPI_MATRISI,
}


def bgr_to_dogrusal_rgb(kare_bgr):
    # OpenCV görüntüyü BGR verir, bizim matrisler RGB sırasını bekler
    rgb = cv2.cvtColor(kare_bgr, cv2.COLOR_BGR2RGB)
    # 0-255 arası tam sayıları 0.0-1.0 arası ondalık sayılara çevir
    rgb = rgb.astype(np.float32) / 255.0
    # sRGB -> doğrusal RGB (gama düzeltmesini geri al)
    dogrusal = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    return dogrusal.astype(np.float32)


def dogrusal_rgb_to_bgr(dogrusal):
    # Değerleri 0-1 aralığında tut (taşanları kırp)
    dogrusal = np.clip(dogrusal, 0.0, 1.0)
    # Doğrusal RGB -> sRGB (gama düzeltmesini tekrar uygula)
    srgb = np.where(dogrusal <= 0.0031308, dogrusal * 12.92, 1.055 * dogrusal ** (1 / 2.4) - 0.055)
    # 0-1 aralığını 0-255 tam sayılara çevir (+0.5 yuvarlama için)
    rgb = (srgb * 255.0 + 0.5).astype(np.uint8)
    # OpenCV'nin göstermesi için tekrar BGR sırasına çevir
    return cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)


def matris_uygula(goruntu, matris):
    # Her pikseli (R, G, B) matrisle çarpar. .T matrisin devrik (transpoze) halidir
    return goruntu @ matris.T


def daltonize(kare_bgr, profil="protanopi"):
    matris = PROFILLER[profil]                                # 1. profile uygun matrisi seç
    orijinal = bgr_to_dogrusal_rgb(kare_bgr)                  # 2. doğrusal RGB'ye çevir
    simule = matris_uygula(orijinal, matris)                  # 3. renk görme eksikliği olan biri nasıl görür?
    hata = orijinal - simule                                  # 4. kaybolan renk bilgisi
    duzeltme = matris_uygula(hata, HATA_DAGITIM_MATRISI)      # 5. hatayı yeşil ve mavi kanala kaydır
    sonuc = orijinal + duzeltme                               # 6. orijinale ekle
    return dogrusal_rgb_to_bgr(sonuc)                         # 7. ekranda gösterilecek BGR'ye çevir


# Bu bölüm sadece "python color_processing.py" yazınca çalışır (kendi kendini test)
if __name__ == "__main__":
    # BGR sırasıyla iki piksel: saf kırmızı ve saf yeşil
    test_pikselleri = np.array([[[0, 0, 255], [0, 255, 0]]], dtype=np.uint8)

    sonuc = daltonize(test_pikselleri, "protanopi")

    print("Kirmizi piksel (BGR):", test_pikselleri[0, 0], "->", sonuc[0, 0])
    print("Yesil piksel   (BGR):", test_pikselleri[0, 1], "->", sonuc[0, 1])