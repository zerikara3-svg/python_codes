#for loop
numbers =[1, 2, 3, 4, 5]
for num in numbers:   #for variable in list
    print(num)        #listenin içindeki elemanları teker teker num variablee ata sonrada print

names = ["zeri", "can", "kara"]

for name in names:
    print(f"my name is {name}")

myname = "Zeri can"

for n in myname:
    print(n)      #ekrana myname deki karakterleri teker teker printler

tuple = (1, 2, 3, 4, 5)

for t in tuple:
    print(t)

tuple1 = [(1, 2), (2, 3), (3, 4)]

for a, b in tuple1:
    print(a, b)       #a tuple1 listesindeki her elemanın ilk elemanını b ise ikinci elemanını belirtir

#dictionary list
d = {"k1": 1, "k2": 2, "k3": 3}
'''
for item in d:
    print(item)  #sadece key bilgileri yazdırır
'''
for key, value in d.items():
    print(key, value)   #hem keyler hemde valueler ekrana yazılır

#examples
numbers2 = [1, 3, 5, 7, 9, 12, 19, 21]
#3 ün katı olan sayılar
for k in numbers2:
    if (k % 3 == 0):
        print(k)

#sayıların toplamı
result = 0
for y in numbers2:
    result += y
    print(result)

#tek sayıların karesi
for x in numbers2:
    if (x % 2 == 1):
       sqr = x ** 2
       print(sqr) 

cities = ["kocaeli", "istanbul", "ankara", "izmir", "rize"]
#şehirlerden hangileri en fazla 5 karakterlidir ?

for c in cities:
    if (len(c) <= 5):
        print(c)

products = [{"name": "samsung S6", "price": "3000"},
            {"name": "samsung S7", "price": "4000"},
            {"name": "samsung S8", "price": "5000"},
            {"name": "samsung S9", "price": "6000"},
            {"name": "samsung S10", "price": "7000"}
            ]
#productların fiyatları tolamı
total = 0
for valu in products:
    price = int(valu["price"])
    total += price
    print(total)
