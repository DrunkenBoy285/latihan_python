barang=[]
while True:
    beli=input("Masukkan nama barang yang ingin dibeli: ")
    barang.append(beli)
    if beli == "":
        break
print("Barang yang dibeli adalah", barang)