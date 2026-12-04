fruits = {"orange", "apple", "banana"}
#print(fruits[0])  indekslenemez

for x in fruits:
    print(x)   #normal for loopu

fruits.add("cherry")   #listeye tek eleman eklemek için
fruits.update(["mango", "grape"])   #listeye birden fazla eleman eklemek için zaten olan bir eleman eklemeye çalışırsam eleman tekrarlamaz yani yazılmz tekrar
fruits.remove("apple")  #istediğimiz elemanı sileriz
fruits.pop() #herhangi bir eleman silinir
fruits.clear() # tüm elemanlar silinir
print(fruits)

mylist = ["1, 1, 1, 2, 2, 3"]
print(set(mylist))  #tekrarlanan elemanları birer kez yazar

#reference types lists

a = ["apple", "banana"]
b = ["apple", "banana"]

a = b

b[0] = "grape"  #sdc b üzerinde ddeğişklik yapmama rağmen a da da değişiklik olmuş oldu
#b nin adresi a ya assignment edildiği için b deki değişiklikler a yı etkiledi

print(a, b)
