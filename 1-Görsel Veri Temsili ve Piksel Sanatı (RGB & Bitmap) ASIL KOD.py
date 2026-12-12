
# AMAC=P3 (metin tabanli) formatinda bir .ppm resim dosyasi olusturmak 


def renk_al(renk_adi):
    # Kullanicidan 0 ile 255 arasinda gecerli R, G B degerlerini girmesini isteriz.
    while True:
        print("\n" + renk_adi + " icin RGB degerlerini giriniz (0 - 255 arasi):")
        r = int(input("Kirmizi (R): "))
        g = int(input("Yesil (G): "))
        b = int(input("Mavi (B): "))

        # Girilen degerlerin 0-255 araliginda olup olmadigini kontrol ederiz
        if 0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255:
            return r, g, b
        else:
            print("Hatali giris!!! Lutfen 0 ile 255 arasinda sayilar giriniz.")


def piksel_rengi_bul(secim, x, y, genislik, yukseklik, renk1, renk2, renk3):
    # Secilen desene gore (x, y) noktasindaki pikselin rengini belirlerizz

    if secim == 1:
        # 1. Desen: Pencere Bolmesi
        orta_x = genislik // 2
        orta_y = yukseklik // 2
        kalinlik = 3

        # Piksel orta dikey cizgiye veya orta yatay cizgiye yakinsa ikinci renk olur
        dikey_cizgi = (x >= orta_x - kalinlik) and (x <= orta_x + kalinlik)
        yatay_cizgi = (y >= orta_y - kalinlik) and (y <= orta_y + kalinlik)

        if dikey_cizgi or yatay_cizgi:
            return renk2
        else:
            return renk1

    elif secim == 2:
        # 2. Desen: Yatay Uc Seritli Bayrak Deseni
        serit_boyu = yukseklik // 3

        # Ust, orta ve alt bolgelere gore renk secimi yapmamızı saglar
        if y < serit_boyu:
            return renk1
        elif y < serit_boyu * 2:
            return renk2
        else:
            return renk3

    else:
        # 3. Desen: Yukaridan Asagiya Iki Renk Arasi Dikey Gecis yaparız
        if yukseklik <= 1:
            return renk1

        # y degeri yukaridan asagiya arttikca gecis orani da 0'dan 1'e dogru artar
        oran = y / (yukseklik - 1)
        r = int(renk1[0] + (renk2[0] - renk1[0]) * oran)
        g = int(renk1[1] + (renk2[1] - renk1[1]) * oran)
        b = int(renk1[2] + (renk2[2] - renk1[2]) * oran)
        return r, g, b


def ppm_dosyasi_olustur(dosya_adi, genislik, yukseklik, secim, renk1, renk2, renk3):
    # PPM dosyasini yazma (w) writing modunda açmayı sağlar.
    dosya = open(dosya_adi, "w")

    # P3 formati icin zorunlu baslik satirlarini dosyaya yazar
    dosya.write("P3\n")
    dosya.write(str(genislik) + " " + str(yukseklik) + "\n")
    dosya.write("255\n")

    # Dis dongu satirlari (y), ic dongu ise o satirdaki pikselleri (x) gezer
    for y in range(yukseklik):
        for x in range(genislik):
            r, g, b = piksel_rengi_bul(
                secim, x, y, genislik, yukseklik, renk1, renk2, renk3
            )
            # Her pikselin R G B degerini dosyaya yazar
            dosya.write(str(r) + " " + str(g) + " " + str(b) + " ")

        # Bir satirin tum pikselleri bitince alt satira gecer
        dosya.write("\n")

    # Dosyayi kapatmayı saglar
    dosya.close()


def main():
    # Kullaniciya desen seceneklerini gosterir
    print("Desen Secenekleri:")
    print("1 - Pencere Bolmesi")
    print("2 - Yatay Uc Seritli Bayrak Deseni")
    print("3 - Yukaridan Asagiya Renk Gecisi")

    # Gecerli bir desen secimi alana kadar sorar bu sayede geçersiz girilmesini engeller
    while True:
        secim = int(input("Desen seciniz (1, 2 veya 3): "))
        if secim in [1, 2, 3]:
            break
        else:
            print("Lutfen 1, 2 veya 3 giriniz.")

    # Kullanicidan gorsel boyutunu input sayesinde alır
    genislik = int(input("Genislik giriniz (orn. 120): "))
    yukseklik = int(input("Yukseklik giriniz (orn. 120): "))

    # Kullanicidan renkleri alir
    renk1 = renk_al("1. Renk")
    renk2 = renk_al("2. Renk")

    # Sadece 2. desende 3. renge ihtiyac vadır
    if secim == 2:
        renk3 = renk_al("3. Renk")
    else:
        renk3 = (0, 0, 0)

    # Dosya adini alir ve sonuna .ppm ekler
    dosya_adi = input("\nDosya adi giriniz (orn. resim): ")
    if not dosya_adi.endswith(".ppm"):
        dosya_adi = dosya_adi + ".ppm"

    # PPM dosyasini olusturur
    ppm_dosyasi_olustur(dosya_adi, genislik, yukseklik, secim, renk1, renk2, renk3)
    print("\nDosya olusturuldu:", dosya_adi)

    # Pencerenin hemen kapanmamasi icin Entere basınız dememiz lazım
    input("Cikmak icin Enter tusuna basiniz...")


# Programi calistirmamızı saglarr
main()

