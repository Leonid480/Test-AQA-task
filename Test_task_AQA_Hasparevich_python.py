num=int(input("Введите число:"))
if num>7:
    print ("Hello")
name=str(input("Введите имя:"))
if name=="John":
    print ("Hello, John")
else:
    print("There is no such name")
array=input("Введите список чисел:")
array = [int(x) for x in array.split()]
print("Вот элементы, которые кратны 3:")
for num in array:
    if num % 3 ==0:
        print(num)