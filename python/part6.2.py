#while loop
#1-100 kdr çift sayıları  yazdır

x = 0

while x < 100:
    if x % 2 == 0:
       print(x)
    x += 1

print("finish")


name = " "
while not name:
    name = input("enter your name:")

print(f"hi {name}")

#examples
numbers = [1, 2, 3, 5, 7, 12, 19, 21]
#listeyi while ile printle

i = 0
while (i < len(numbers)):
    print(numbers[i])
    i += 1

#başlangıç ve bitiş değerlerini kullanıcıdan alıp aradaki tüm tek sayıları ekrana yazdırın

starts = int(input("initial value: "))
ends = int(input("end value: "))

a = starts
while  ends > a:
    a +=1 
    if a % 2 == 1:
       print(a)

#1-100 arası sayıları azalan şekilde printle

n = 100
while n > 0:
    print(n)
    n -= 1

#kullanıcıdan aldığınız 5 sayıyı ekrana sıralı şekilde yazdır


num = []
k = 0
while k < 5:
    numb = int(input("number: "))
    numbers.append(numb)   #her defasında num a numb ekler
    k += 1

num.sort()
print(num)

#kullanıcıdan alacağınız sınırsız ürün bilgisii ürünler listesi  içinde saklayınız
#ürün sayısını kullanıcıya sorun
#dictionary listes yapısı(name, price) şeklinde
#ürün ekleme işlemi bittiğinde ürünleri ekrana while ile yazınız

products = []
count = int(input("product count"))
m = 0

while m < count:
    name = input("product name: ")
    price = input("product price: ")
    products.append({
        "name": name,
        "price": price
    })
    m += 1

for product in products:
    print(f"product name: {product["name"] }product price: {product["price"]}")
