nama = ["A", "m", "r", " ", "R", "a", "s", "h", "a", "d"]

cari = "a"

posisi = -1

for i in range(len(nama)):
    if nama[i] == cari:
        posisi = i
        break

if posisi != -1:
    print("Huruf 'a' pertama ditemukan pada index", posisi)
else:
    print("Huruf tidak ditemukan")
