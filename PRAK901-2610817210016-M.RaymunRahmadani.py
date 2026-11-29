list_shopping = input().split(", ")
new_item = list_shopping.append (input())
purchased_item = (input())

if (purchased_item in list_shopping):
    list_shopping.remove(purchased_item)
else:
    print( purchased_item, "tidak ada di daftar")

print("Daftar belanja : ", list_shopping)
print("Jumlah barang : ", len(list_shopping))