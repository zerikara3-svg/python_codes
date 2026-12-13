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

#filter method 
#lsitedeki elemanları yazarken bazı filtrelerden geçirip yazmayı sağlar

numbers4 = [1, 3, 5, 9]
def check_even(num4): return num4 % 2 == 0

result3 = list(filter(check_even, numbers4))
print(result3)

#local and global

x = "global x"

def function():
    x = "local x"
    print(x)
function()   #ekrana local x printler
print(x)     #ekrana global x printler

#functionun içinde x e farklı değer atamamıza rağmen fonksiyon dışında x değişmedi
#foksiyon içinde x e atanan değerle kalır x fonksiyon dışında eksi haline döner

#global name değeri
name = "zeri"
def changename(new_name):
    #local name değeri
    name = new_name
    print(name)

changename("dila")  #dila yazar 
print(name)         #zeri yazar

surname = "kara"

def greeting():
    #surnamenin global değeri bir üstteki yani kara
    surname = "kaya"

    def hello():
        #surname nin global değeri bir üstteki değer yani kaya
        surname = "karam"
        print("hello" + surname)

    hello()

greeting()

y = 50
def test():
    global y    #y yi func içinde global olarak tanımlarsak func içinde yaptığımız değişiklikler func dışına da geçer   
    print(f"changed y to {y}")

    x = 100
    print(f"changed y to {y}")

test(y)
print(y)


