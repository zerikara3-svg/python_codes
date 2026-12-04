'''numbers = ["1, 10, 5, 16, 4, 9, 0"]
letters = ["a", "b", "g", "s", "a"]

val = min(numbers)  #numbersaki en küçük değeri bulur
val2 = max(numbers) #numbersaki en büyük değeir bulur

numbers.append(49) #yeni eleman ekler
numbers.insert(3, 56)  #3 numaralı indeksten önce 56 ekler
numbers.pop()  #son eleman silinir indeks belirtirsek o silinir
numbers.remove(16) #istenilen eleman silinir
numbers.sort() #liste sayısal olarak sıralanır
numbers.reverse() #liste sayısal olarak tersten sıralanır
numbers.count(4)  #listede kaç tane 4 olduğunu söyler
numbers.clear()  #tüm elemanları siler
'''

names = ["ali", "yağmur", "hakan", "deniz"]
years = [1998, 2000, 1998, 1987]
names.insert(4,"cenk") 
names.insert(0,"sena")
names.remove("deniz")
result = "ali" in names
result2 = names[::-1] 
result2 = names.reverse()
result3 = names.sort()
print(result3)

lsit = [1, 2, 3]
tuple = (1, "iki", 3, 3)   #parantez kullanmayabiliriz de

#listte kullandığımız methodları aynı şekilde tuplede de kullanabiliyoruz
print(list[1])
print(tuple[2])

print(type(tuple))
print(len(tuple))

tuple[0] = "3"  # hata verir çünkü tuplenin içeriği değiştirilemez ama tüm tuplenin içeriğini değiştirebiliriz

tuple.count(3)  #count methodu kullanabirliz
tuple.index(1)  #indeks methodu kullanabiliriz

names = ("zeri", "can") + tuple
print(names)
