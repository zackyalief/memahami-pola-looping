# Case: Memahami Pola Looping

# 1. Hitung banyak angka kelipatan 3 (1–100)
count = 0
for i in range(1, 101):
    if i % 3 == 0:
        count += 1
print("Jumlah kelipatan 3:", count)


# 2. Menjumlahkan input user (5 kali)
total = 0
for i in range(5):
    angka = int(input("Masukkan angka: "))
    total += angka
print("Total jumlah:", total)


# 3. Validasi input dengan while (harus positif)
angka = int(input("Masukkan angka positif: "))
while angka < 0:
    print("Tidak boleh negatif!")
    angka = int(input("Masukkan angka positif: "))
print("Angka yang benar:", angka)


# 4. Rata-rata 5 nilai
total = 0
for i in range(5):
    nilai = int(input("Masukkan nilai: "))
    total += nilai
rata = total / 5
print("Rata-rata:", rata)


# 5. Menu sederhana (while loop)
while True:
    print("\nMenu")
    print("1. Halo")
    print("2. Keluar")

    pilih = input("Pilih: ")

    if pilih == "1":
        print("Halo User")
    elif pilih == "2":
        print("Program berhenti")
        break
    else:
        print("Pilihan salah, ulangi!")
