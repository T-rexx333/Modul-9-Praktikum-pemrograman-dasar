n = int(input())
data = ()

for i in range(n):
    city, latitude, longitude = input().split(" ")
    data += ((city, float(latitude), float(longitude)),)

for city, latitude, longitude in data:
    print("%s : lintang %.4f, bujur %.4f" %(city, latitude, longitude))

print("Tujuan pertama :", data[0])