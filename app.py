import json

harga = {
    "ayam": 15000,
    "sapi": 12000,
    "babi": 10000
}

def hitung_diskon(jenis, kg, subtotal):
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

    return diskon

def simpan_data(data):
    try:
        with open("menu.json", "r") as file:
            isi = json.load(file)
    except:
        isi = []

    isi.append(data)

    with open("menu.json", "w") as file:
        json.dump(isi, file, indent=4)

total_kotor = 0
total_diskon = 0

print("Ayam : Rp15.000/kg")
print("Sapi : Rp12.000/kg")
print("Babi : Rp10.000/kg")
print("Ketik 'cukup' untuk selesai")

while True:
    jenis = input("Masukkan jenis daging (Ayam/Sapi/Babi): ").lower()

    if jenis == "cukup":
        break

    if jenis not in harga:
        print("Jenis daging tidak tersedia, Hanya tersedia Ayam, Sapi, dan Babi")
        continue

    kg = float(input("Masukkan jumlah (kg): "))

    subtotal = harga[jenis] * kg
    diskon = hitung_diskon(jenis, kg, subtotal)
    total = subtotal - diskon

    total_kotor += subtotal
    total_diskon += diskon

    transaksi = {
        "jenis": jenis,
        "kg": kg,
        "subtotal": subtotal,
        "diskon": diskon,
        "total": total
    }

    simpan_data(transaksi)

    print("Subtotal : Rp {:.0f}".format(subtotal))
    print("Diskon   : Rp {:.0f}".format(diskon))
    print("Total    : Rp {:.0f}".format(total))
    print()

total_bersih = total_kotor - total_diskon

print("Total Kotor  : Rp {:.0f}".format(total_kotor))
print("Total Diskon : Rp {:.0f}".format(total_diskon))
print("Total Bayar  : Rp {:.0f}".format(total_bersih))