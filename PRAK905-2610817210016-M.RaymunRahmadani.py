n = int(input())
stock = {}

for i in range(n):
    name_item, value = input().split(" ")
    stock[name_item] = int(value)

m = int(input())
hasil = []

for i in range(m):
    item, sold = input().split(" ")
    sold = int(sold)

    if item not in stock:
        hasil.append("Barang %s tidak ada" % item)
    elif stock[item] < sold:
        hasil.append("Stok %s tidak cukup" % item)
    else:
        stock[item] -= sold
        hasil.append("Terjual %s %d, sisa %d" % (item, sold, stock[item]))

for baris in hasil:
    print(baris)

print("Stok akhir :", stock)