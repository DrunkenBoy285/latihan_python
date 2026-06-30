harga = {
    "ayam": 15000,
    "sapi": 12000,
    "babi": 10000
}

total_kotor = 0
total_diskon = 0

print("Ketik 'cukup' untuk selesai")

while True:
    jenis = input("Masukkan jenis daging (Ayam/Sapi/Babi): ").lower()

    if jenis == "cukup":
        break

    if jenis not in harga:
        print("Jenis daging tidak tersedia. Silakan pilih Ayam, Sapi, atau Babi.")
        continue



    kg = float(input("Masukkan jumlah (kg): "))

    subtotal = harga[jenis] * kg
    diskon = 0


    if jenis == "ayam":
        if kg >= 5:
            diskon = subtotal * 0.10

    elif jenis == "sapi":
        if kg >= 2:
            diskon = subtotal * 0.15

    elif jenis == "babi":
        if kg >= 3:
            diskon = subtotal * 0.12

    total_kotor += subtotal
    total_diskon += diskon

    print("Subtotal : Rp {:.0f}".format(subtotal))
    print("Diskon   : Rp {:.0f}".format(diskon))
    print()

total_bersih = total_kotor - total_diskon

print("Total Kotor  : Rp {:.0f}".format(total_kotor))
print("Total Diskon : Rp {:.0f}".format(total_diskon))
print("Total Bayar  : Rp {:.0f}".format(total_bersih))
