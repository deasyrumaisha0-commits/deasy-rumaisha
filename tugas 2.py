# a. buat 2 set untuk menampung pembelian hari pertama dan hari kedua
hari_pertama = {"keju", "tepung", "garam", "gula", "coklat"}
hari_kedua = {"garam", "gula", "cokalt", "kecap"}
print("a. hari pertama: ", hari_pertama)
print("   hari kedua: ", hari_kedua)

# b. Tambahkan "keju" pada pembelian hari kedua
hari_kedua.add("keju")
print("b. Hari kedua setelah ditambah 'keju': ", hari_kedua)

# c. Cari barang yang sama pada pembelian hari pertama dan hari kedua (interesection)
barang_sama = hari_pertama & hari_kedua # atau hari_pertama.difference(hari_kedua)
print("c. Barang yang sama (hari 1 & hari 2):", barang_sama)

# d. Cari barang yang dibeli di hari pertama tetapi tidak dibeli pada hari kedua (difference)
hanya_hari_pertama = hari_pertama - hari_kedua # atau hari_pertama.difference(hari_kedua)
print("d. Barang di hari pertama tapi tidak dibeli di hari kedua:", hanya_hari_pertama)

# e. Hapus "garam" pada pembelian hari pertama 
hari_pertama.remove("garam") # atau .discard("garam") agar aman jika elemen tidak ada
print("e. hari pertama setelah 'garam' dihapus: ", hari_pertama)

# f. barang yang dibeli di hari kedua tetapi tidak dibeli di hari kedua
hanya_hari_kedua = hari_kedua - hari_pertama # atau hari_kedua.difference(hari_pertama)
print("f. Barang di hari kedua tapi tidak dibeli di hari pertama:", hanya_hari_kedua)

# g. Cari barang yang tidak sama pada pembelian hari pertama dan hari kedua (symmetric difference)
barang_tidak_sama = hari_pertama ^ hari_kedua 
print("g. Barang yang tidak sama:", barang_tidak_sama)

# h. Tampilkan semua keperluan rumah tangga yang dibeli pada hari pertama 
print("h. Semua keperluan hari pertama:", hari_pertama)

# i. Tampilkan semua keperluan rumah tangga yang dibeli pada hari kedua
print("i. Semua keperluan hari kedua:", hari_kedua)