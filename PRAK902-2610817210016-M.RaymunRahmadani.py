grade = list(map(int, input().split(" ")))
average = sum(grade) / len(grade)

print ("Nilai urut :", sorted(grade))
print ("Tertinggi : %d" % max(grade))
print ("Terendah  : %d" % min(grade))
print ("Rata-rata : %.2f" % average)