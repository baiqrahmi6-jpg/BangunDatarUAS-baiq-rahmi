#Nama: Baiq Rahmi
#NPM: 250305025
#Kelas: 1B Pendidikan Informatika


print("~~~ Ini Adalah Aplikasi Bangun Datar ~~~")
print("Hallo Mahasiswa Hamzanwadi")


nama = input(" Silahkan masukkan nama anda: ")
print("Hallo Hayy", nama)

ulang = "yes"
while ulang == "yes":

    print("\n Mau Hitung Bangun Datar Apa:")
    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Segitiga")
    print("4. Lingkaran")
    print("5. Jajar Genjang")
    print("6. Trapesium")
    print("7. Belah Ketupat")
    print("8. Layang-Layang")

    pilih = input(" Silahkan pilih (1-8): ")

    if pilih == "1":
        sisi = float(input("Masukkan sisi: "))
        luas = sisi * sisi
        keliling = 4 * sisi

    elif pilih == "2":
        panjang = float(input("Masukkan panjang: "))
        lebar = float(input("Masukkan lebar: "))
        luas = panjang * lebar
        keliling = 2 * (panjang + lebar)

    elif pilih == "3":
        alas = float(input("Masukkan alas: "))
        tinggi = float(input("Masukkan tinggi: "))
        luas = 0.5 * alas * tinggi
        keliling = 3 * alas

    elif pilih == "4":
        r = float(input("Masukkan jari-jari: "))
        pi = 3.14
        luas = pi * r * r
        keliling = 2 * pi * r

    elif pilih == "5":
        alas = float(input("Masukkan alas:"))
        tinggi = float(input("Masukkkan tinggi:"))
        sisi = float(input("Masukkkan sisi miring:")) 
        luas = alas * tinggi
        keliling = 2 * (alas + tinggi)

    elif pilih =="6":
        a = float(input("Masukkan sisi sejajar a: "))
        b = float(input("Masukkan sisi sejajar b: "))
        tinggi = float(input("Masukkan tinggi: "))
        luas = 0.5 * (a + b) * tinggi

    elif pilih == "7":
        d1 = float(input("Diagonal 1: "))
        d2 = float(input("Diagonal 2: "))
        luas = 0.5 * d1 * d2

    elif pilih =="8":
        d1 = float(input("Diagonal 1: "))
        d2 = float(input("Diagonal 2: "))
        luas = 0.5 * d1 * d2


    
    else:
        print("Mohon maaf, pilihan anda tidak tersedia")
        continue
        

    print("\nHasilnya:")
    print("Luas =", luas)
    print("Keliling =", keliling)

    ulang = input("\nMau hitung lagi? (yes/no): ")

print("\nTerima kasih, sudah menggunakan aplikasi ini ")
