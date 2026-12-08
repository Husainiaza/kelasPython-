import cv2

# 0 merujuk kepada kamera utama (built-in webcam)
cap = cv2.VideoCapture(0)

while True:
    # Baca bingkai (frame) demi bingkai
    berjaya, frame = cap.read()
    if not berjaya:
        break

    cv2.imshow("Kamera Web", frame)

    # Tekan kekunci 'q' pada papan kekunci untuk keluar
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Lepaskan kamera dan tutup tetingkap
cap.release()
cv2.destroyAllWindows()
