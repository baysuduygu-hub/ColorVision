import cv2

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

    # Kareyi ekranda bir pencerede göster
    cv2.imshow("Orijinal Goruntu", kare)

    # 1 milisaniye bir tuşa basılmasını bekle
    tus = cv2.waitKey(1)

    # 27 = ESC tuşunun kodu
    if tus == 27:
        break

# Kamerayı serbest bırak ve pencereleri kapat
kamera.release()
cv2.destroyAllWindows()
