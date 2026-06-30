daging = "daging ayam"
harga = 20000
kg=int(input("Berapa kilogram yang ingin dibeli?:"))
total = (harga*kg)
def harga_awal():
    print("harga dari", daging, "sebanyak", kg, "kg adalah Rp.", total)
harga_awal()
def diskon(total, kg):
    if kg > 5:
        print("Selamat anda mendapatkan diskon sebesar Rp. 7000")
        print("Total yang harus dibayar adalah Rp.", total-7000)
    elif kg >= 2:
        print("Selamat anda mendapatkan diskon sebesar Rp. 5000")
        print("Total yang harus dibayar adalah Rp.", total-5000)
    else:
        print("Total yang harus dibayar adalah Rp.", total)
diskon(total, kg)