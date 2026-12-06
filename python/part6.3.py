#break and continue
name = "zeri can kara"

for letter in name:
    if letter == "a":
        break         # loop a ya geldiğinde döngü sonlandırılır döngü devam edilmez
    print(letter)

for letter in name:
    if letter == "a":
        continue        # loop a ya geldiğinde döngü o anki dödngü çalışmaz sonraki döngü çalıştırılır

#döngü metotları
#range

for item in range(5, 10):
    print(item)         #rangin başlangıç indeksi sıfır bitiş indeksi 10 olduğu için 1 den 10 a kdr (10 dahil değil) rakamları liste şeklinde yazdırdı

print(list(range(5, 10)))

#enumerate

greeting = "hello"

for items in enumerate(greeting):
    print(items)                  #greeting stringinin elemanların dictionary list şeklinde yazdırmayı sağlar
    #print(f"index: {index} letter: {items}")

#zip

list1 = [1, 2, 3, 4, 5]
list2 = ["a", "b", "c", "d", "e"]

print(list(zip(list1, list2)))    #2 listeyi tek liste haline getirir

for itemss in zip(list1, list2):
    print(itemss)

#list comprehensions

numbers = [x for x in range(5, 10)]
print(numbers)     # x in içindeki elemanlar x in içindeki elemanları temsil ediyor

for n in range(2, 10):
    print(n ** 2)

numbers2 = [n ** 2 for n in range(2, 10)]   #lsitenin içindeki ilk x yapmak istediğimiz işlemler için
print(numbers2)

numbers3 = [x * x for x in range(10) if x %3 == 0 ]
#0 dan 10 a kdr olan ve üçün kat sayılarının karelerinden list oluşturur
print(numbers3)

numbers4 = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
print(numbers4)     #3 elemanlı 3 lü tuple listesi oluşturur
