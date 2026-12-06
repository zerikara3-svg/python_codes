#map and filter

def square(num): return num ** 2

numbers = [1, 3, 5, 9]

result = list(map(square, numbers))  #listdeki tüm elementleri tekr teker square fonksiyonun ayollar ve karesini alır

for item in map(square, numbers):
    print(item)

print(result)

numbers2 = [1, 2, 3, 4]

result2 = list(map(lambda num2: num2 ** 2, numbers2))
#üsttekiyle aynı şeyi yapar
print(result2)

#başka bir kullanım
#lamba expression olan square3 ü normal bir fonksiyon olarak da kullanabilriz
square2 = lambda num3: num3 ** 2

numbers3 = [1, 3, 5, 9]
result = square2(3)