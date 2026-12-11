saldo = 8000000

def tarik_tunai(pin, nominal):
    result = "gagal"
    global saldo
    if pin==412261:
        saldo = saldo-nominal
        print("anda berhasil tarik uang {}".format(nominal))
        print("sisa saldo {}".format(saldo))
        result ="sukses"
    else:
        print("pin anda salah")

    return result

proses_tarik= tarik_tunai(412261, 3000000)
print(proses_tarik)