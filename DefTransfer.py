saldo = 5000000

def transfer_uang(pin, norek, nominal):
    result = "gagal"
    global saldo
    if pin==412261:
        norek = 1234567890
        saldo = saldo-nominal
        print("anda berhasil transfer {} ke rekening{}".format(nominal, norek))
        print("sisa saldo {}".format(saldo))
        result ="sukses"
    else:
        print("saldo anda tidak mencukupi")
        print("pin anda salah")
    return result

proses_transfer= transfer_uang(412261, "1234567890", 2000000)
print(proses_transfer)