import cv2
import numpy as np
from color_processing import daltonize

# Hangi renk görme eksikliği profiline göre işlenecek?
# "protanopi" veya "doteranopi" yazabilirsin
PROFIL = "protanopi"

# Kamerayı aç (0 = bilgisayarın varsayılan kamerası)
kamera = cv2.VideoCapture(0)

# Kamera açılamadıysa kullanıcıyı bilgilendir ve çık
if not kamera.isOpened():
    print("Hata: Kamera açılamadı.")
    exit()

print("Kamera açıldı. Çıkmak için ESC tuşuna bas.")

while True:
    # Kameradan tek bir kare (frame) oku
    basarili, kare = kamera.read()

    # Kare alınamadıysa döngüden çık
    if not basarili:
        print("Hata: Kameradan görüntü alınamadı.")
        break

    # Kareyi renk görme eksikliği için iyileştir
    iyilestirilmis = daltonize(kare, PROFIL)

    # İki görüntüyü yan yana birleştir (aynı boyutta olmaları gerekir)
    yan_yana = np.hstack((kare, iyilestirilmis))

    # Hangi görüntünün hangisi olduğunu yaz (sarı, BGR = (0, 255, 255))
    genislik = kare.shape[1]
    cv2.putText(yan_yana, "Orijinal", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    cv2.putText(yan_yana, "Iyilestirilmis", (genislik + 10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    # Birleşik görüntüyü tek pencerede göster
    cv2.imshow("ColorVision", yan_yana)

    # 1 milisaniye bir tuşa basılmasını bekle
    tus = cv2.waitKey(1)

    # 27 = ESC tuşunun kodu
    if tus == 27:
        break

# Kamerayı serbest bırak ve pencereleri kapat
kamera.release()
cv2.destroyAllWindows()