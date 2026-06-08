list = [10, 7, 9, 6, 2, 3, 8, 10, 65, 32, 45, 98, 11, 12]
print("Original List", list)
sum = 0

for i in list:
    if i%2==0:
        print("Even!")
    else:
        print("Odd!")
list.sort()
print("SMALLEST ELEMENT IS", list[0])
print("LARGEST ELEMENT IS", list[-1])         