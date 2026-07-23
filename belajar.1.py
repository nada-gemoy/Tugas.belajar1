def ganjil_genap():
    while True:
        input_user = input("Masukkan angka (ketik 'c' untuk kembali ke menu): ")

        # Cek apakah mau keluar kembali ke menu utama
        if input_user.lower() == "c":
            print("Kembali ke menu utama...\n")
            break

        # Proses cek ganjil genap
        try:
            number = int(input_user)
            if number % 2 == 0:
                print(f"{number} adalah bilangan genap.\n")
            else:
                print(f"{number} adalah bilangan ganjil.\n")
        except ValueError:
            print("Bukan angka! Silakan masukkan angka.\n")
#
def luas_persegi():
    while True:
        input_user = input(
            "Masukkan panjang sisi (ketik 'p' untuk kembali ke menu): "
        )
        # Cek apakah mau keluar kembali ke menu utama
        if input_user.lower() == "p":
            print("Kembali ke menu utama...\n")
            break

        # Proses hitung luas
        try:
            sisi = float(input_user)
            luas = sisi * sisi
            print(f"Luas persegi adalah: {luas}\n")
        except ValueError:
            print("Bukan angka! Silakan masukkan angka.\n")

# 
def main():
    while True:
        print("MENU")
        print("1. Ganjil Genap")
        print("2. Luas Persegi")
        print("3. Exit")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            print("\n--- Kamu masuk ke Menu Ganjil Genap ---")
            ganjil_genap()
        elif pilihan == "2":
            print("\n--- Kamu masuk ke Menu Luas Persegi ---")
            luas_persegi()
        elif pilihan == "3":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak ada, coba lagi.\n")

# Jalankan program
main()