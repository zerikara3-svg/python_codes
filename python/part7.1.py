def sayHello(name):        #fonksiyon oluşturmka için def keywordu ondan sonra fonksiyon ismi yazılır
    print("say hello" + name)

sayHello("zeri")     #fonksiyonu declare etme 
#func definitionda parameter olarak variablenin ismi yazılır
#func declare de parametre ksımında varible initialize edilir

def saying(name1 = "zeri"):
    return "hello" + name1

msg = saying()
print(msg)

def changename(n):
    n = "zeri"

name = "can"
print(name)    #name değişmez ekrana can yazdrırı

def change(n):
    n[0] = "istanbul"

cities = ["ankara", "izmir"]
change(cities)
print(cities)   #anakra yerine istanbu yazar

#reference ve value type farkı olduğu için 
#reference typde adress kopyalanadığı için bilgiler değişir

def add(a, b):
    return sum((a, b))  #sum fonksiyonu gönderilen parametreleri toplar

print(add(10, 20))   #3 parametre girersem hata verir

'''
def add(*params):   tuple kullanmak istiyorsak tek * 
    return sum((params)))
    
print(add(10, 20, 20, 40))
#params kullanarak istediğim kdr parametre kullanabilirm
'''
def displayusers(**args):   #dictionary listesi kullanmak istiyrosak çift*
    for key, value in args.items():
        print("{}is {}".format(key,value))

displayusers(name = "zeri", age = 20, city = "istanbul")
displayusers(name = "dila", age = 21, city = "izmir")
displayusers(name = "emir", age = 20, city = "istanbul")

#examples
#gönderlien bir kelimeyi belirtilen kes ekranda gösteren foksiyon yazın

def showword(word, times):
        print(word * times)

showword("zeri ", 3)

#kendine gönderilen sınırsız sayıdaki parametreyi listeye çeviren fonksiyon

def dolist(*params):
    list = []

    for param in params:
        list.append(param)

    return list

result = dolist(10, 20, 30, 40, 50)
print(result)

