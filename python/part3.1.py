print("merhaba") 
print(2+2)

maas = 5000
maas2 = 4000
vergi = 0.27
print(maas-(maas2*vergi))

#değişken tanımlama kuralları   comment line
#rakam ile başlayamaz
#değer atanmalı
#case sensitive

student = True  #bool type

letter1 = "a"
letter2= "b"
print(letter1 + letter2)  #output ab

name = "Zeri"
surname = "kara"
namesurname = name + surname
gender = True
costİD = "11080803832"

cost1 = 1
cost2 = 3
cost3 = 4
total = cost1 + cost2 + cost3
print("total:" , total)

#type conversion
'''
x = input("1.sayi:")
y = input("2.sayi:")

print(type(x))
print(type(y))

sum = int(x) + int(y)

print(sum)
'''

x = 5
y = 2.5
name = "zeri"
isOk = True

#int to float 
x = float(x)
print(x)
print(type(x))

#float to int
y = int(y)
print(y)
print(type(y))


pi = 3.14
yaricap = float(input("yaricap: "))
alan = pi * (yaricap ** 2)
cevre = 2 * pi * yaricap

print("alan:", alan)
print("çevre:", cevre)   #float type string birleştirmede kullanılamaz
