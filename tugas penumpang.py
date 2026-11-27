# a. Buat satu buah object list untuk menampung keseluruhan orang yang ingin berlibur
penumpang = ["William", "Kate", "Anderson", "Jame", "Mady"]
print("a. List awal:", penumpang)

# b. Tambahkan "Jones" pada posisi tempat duduk terakhir (nomor 6 / index ke-5)
penumpang.append("Jones")
print("b. Setelah Jones masuk:", penumpang)

# c. Di Ciamis, Anderson digantikan oleh Grace (tempat duduk ke-3 / index ke-2)
index_anderson = penumpang.index("Anderson")
penumpang[index_anderson] = "Grace"
print("c. Setelah Anderson diganti Grace:", penumpang)

# d. Di Kebumen, cek apakah ada "Thompson" menggunakan membership operator (True/False)
ada_thompson = "Thompson" in penumpang
print("d. Apakah ada Thompson?", ada_thompson)

# e. Urutkan tempat duduk sesuai abjad nama orang
penumpang.sort()
print("e. List terurut abjad:", penumpang)

# f. Tampilkan siapa saja 6 orang tersebut menggunakan perulangan (for/while)
print("f. Daftar 6 penumpang di Yogyakarta:")
for i, nama in enumerate(penumpang, start=1):
    print(f"   {i}. {nama}")

# g. Kosongkan list secara keseluruhan setelah turun di Yogyakarta
penumpang.clear()
print("g. Setelah list dikosongkan:", penumpang)