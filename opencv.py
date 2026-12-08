import cv2

# 1. Baca imej
img = cv2.imread("gambar.jpg")

# Semak jika imej berjaya dibaca
if img is None:
    print("Ralat: Imej tidak ditemui! Semak nama dan lokasi fail.")
else:
    # 2. Paparkan imej dalam tetingkap baharu
    cv2.imshow("Paparan Imej", img)

    # 3. Tunggu sebarang kekunci ditekan (0 = tunggu tanpa had masa)
    cv2.waitKey(0)

    # 4. Tutup semua tetingkap OpenCV
    cv2.destroyAllWindows()
