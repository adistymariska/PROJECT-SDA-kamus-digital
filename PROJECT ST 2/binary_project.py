import csv

FILE_CSV = "kamus.csv"

# LOAD DATA DARI CSV
def load_data():
    kamus = []

    try:
        with open(FILE_CSV, "r", encoding="utf-8") as file:
            reader = csv.reader(file)

            next(reader)

            for row in reader:
                kamus.append(row)

    except FileNotFoundError:
        print("File kamus.csv tidak ditemukan")

    return sorted(kamus, key=lambda x: x[0])

# SIMPAN DATA KE CSV
def save_data(kamus):
    with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Kata", "Arti"])

        writer.writerows(kamus)


kamus = load_data()

# BINARY SEARCH
def binary_search(kata):

    kiri = 0
    kanan = len(kamus) - 1

    langkah = 0

    while kiri <= kanan:

        langkah += 1

        tengah = (kiri + kanan) // 2

        kata_tengah = kamus[tengah][0]

        print("\n--- PROSES BINARY SEARCH ---")
        print("Kiri   :", kiri)
        print("Tengah :", tengah)
        print("Kanan  :", kanan)

        print("Bandingkan:", kata, "dengan", kata_tengah)

        if kata_tengah == kata:

            print(">> DATA DITEMUKAN")
            print("Jumlah langkah:", langkah)

            return tengah

        elif kata < kata_tengah:

            print(">> Geser pencarian ke KIRI")

            kanan = tengah - 1

        else:

            print(">> Geser pencarian ke KANAN")

            kiri = tengah + 1

    print("Jumlah langkah:", langkah)

    return -1

# TAMPILKAN SEMUA DATA
def tampil():

    print("\n===== DATA KAMUS =====")

    for i, data in enumerate(kamus, start=1):

        print(f"{i}. {data[0]} = {data[1]}")

# CARI DATA
def cari():

    kata = input("Masukkan kata: ").lower()

    hasil = binary_search(kata)

    if hasil != -1:

        print("Arti:", kamus[hasil][1])

    else:

        print("Kata tidak ditemukan")

# TAMBAH DATA
def tambah():

    kata = input("Kata baru: ").lower()

    # VALIDASI DUPLIKAT
    cek = binary_search(kata)

    if cek != -1:

        print("Kata sudah ada")

        return

    arti = input("Arti: ")

    kamus.append([kata, arti])

    kamus.sort(key=lambda x: x[0])

    save_data(kamus)

    print("Data berhasil ditambahkan")

# HAPUS DATA
def hapus():

    kata = input("Masukkan kata yang ingin dihapus: ").lower()

    hasil = binary_search(kata)

    if hasil != -1:

        kamus.pop(hasil)

        save_data(kamus)

        print("Data berhasil dihapus")

    else:

        print("Kata tidak ditemukan")

# EDIT DATA
def edit():

    kata = input("Masukkan kata yang ingin diedit: ").lower()

    hasil = binary_search(kata)

    if hasil != -1:

        arti_baru = input("Masukkan arti baru: ")

        kamus[hasil][1] = arti_baru

        save_data(kamus)

        print("Data berhasil diupdate")

    else:

        print("Kata tidak ditemukan")

# STATISTIK DATA
def statistik():

    print("\n===== STATISTIK =====")

    print("Jumlah data:", len(kamus))

# MENU PROGRAM
while True:

    print("\n===================================")
    print(" KAMUS DIGITAL BINARY SEARCH")
    print("===================================")

    print("1. Tampilkan Semua Data")
    print("2. Cari Kata")
    print("3. Tambah Kata")
    print("4. Hapus Kata")
    print("5. Edit Kata")
    print("6. Statistik")
    print("7. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":

        tampil()

    elif pilih == "2":

        cari()

    elif pilih == "3":

        tambah()

    elif pilih == "4":

        hapus()

    elif pilih == "5":

        edit()

    elif pilih == "6":

        statistik()

    elif pilih == "7":

        print("Program selesai")

        break

    else:

        print("Menu tidak tersedia")