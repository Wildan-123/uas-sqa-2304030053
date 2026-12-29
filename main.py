
from calculator import tambah, kurang, kali, bagi, pangkat


def main():
    print("=== KALKULATOR SEDERHANA ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Pangkat")

    pilihan = input("Pilih operasi (1-5): ")

    if pilihan not in ["1", "2", "3", "4", "5"]:
        print("Pilihan tidak valid.")
        return

    try:
        angka1 = float(input("Masukkan angka pertama: "))
        angka2 = float(input("Masukkan angka kedua: "))

        if pilihan == "1":
            hasil = tambah(angka1, angka2)
        elif pilihan == "2":
            hasil = kurang(angka1, angka2)
        elif pilihan == "3":
            hasil = kali(angka1, angka2)
        elif pilihan == "4":
            hasil = bagi(angka1, angka2)
        elif pilihan == "5":
            hasil = pangkat(angka1, angka2)

        print("Hasil perhitungan:", hasil)

    except ValueError as error:
        print("Terjadi kesalahan:", error)


if __name__ == "__main__":
    main()
