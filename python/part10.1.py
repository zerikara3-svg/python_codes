#error

#print(a) name error
#int("1a2")  value error
#print(10/0)  zeridivision error
#print("denem" e) syntax error

#error handling

#hata verebilecek kod bloklarrını try içine alıyrouz
try:
    x = int(input("x: "))
    y = int(input("y: "))
    print(x / y)
    # y 0 olursa zeridivision error verir

#öngördüğüm hatayı yazıyorum
except ZeroDivisionError:
    print("y için 0 girilemez")
#kullanıcı 0 girdiğinde except bloğu çalışır

except ValueError:
    print("y için sayisal değer girmelisiniz")
#kullanıcı sayısal değer dışı değer grdiğinde çalışır

except ZeroDivisionError, ValueError:
    print("yanliş bilgi girdiniz")
#genel bir hata kodu için istediğimiz hataları virgülle ayırıp yazdık

except (ZeroDivisionError, ValueError) as e:
    print("yanliş bilgi girdiniz")
    print(e)
#yanlış girilen bilgiyi alıp ekrana yazdırır

except:
    print("yanliş bilgi girdiniz")
#hata türü yazmayıp genel her hatalara except bloğu çalışır

else:
    print("her şey yolunda")  
#hata olmadığında çalışır
#except bloğu çalışmazsa else bloğu çalışır

while True:
    try:
        a = int(input("a: "))
        b = int(input("b: "))
        print(a / b)
    except:
        print("yanliş bilgi girdiniz")
    else:
        break
    finally:
        print("try except sonlandi")

#yanlış değer girdiğimzi sürece bizden tekrar yeni değer ister

#raising an exception
#belirlediğimiz koşullara uymadığında exception fırlatılır

k = 10

if k > 5:
    raise Exception("k 5 den büyük değer alamaz")

def check_password(psw):
    import re
    if len(psw) < 8:
        raise Exception("parola en az 7 karakter olmalidir")
    elif not re.search(["a-z"], psw):
        raise Exception("parola küçük harf içermelidir")
    elif not re.search(["A-Z"], psw):
            raise Exception("parola küçük harf içermelidir")
    elif not re.search(["0-9"], psw):
                raise Exception("parola rakam içermelidir")
    else:
         print("geçerli parola")

password = "123456"

try:
     check_password(password)
except Exception as ex:
     print(ex)
else:
     print("geçerli parola: else")
finally:
     print("validation tamamlandi")


################################

class Person:
     def __init__(self, name, year):
          if len(name) > 10:
               raise Exception("name alani fazla karakter içeriyor")
          else:
               self.name = name

p = Person("zeriiiiiiiiiiiiiiiiiii", "2006")

#################################
#example
liste = ["1", "2", "5a", "10b", "abc", "10", "50"]

#liste elemanları içindeki sayısal değerleri bulunuz

for x in liste:
    try:
        result = int(x)
        print(result)
    except ValueError:
        continue


#kullanıcı 'q' değerini girmedikçe aldığınız her inputun sayısal değer olup olmadığını kontrol edin aksi halde haat mesajı yazın

while True:
    number = input("sayi giriniz: ")
    if number == "q":
        break
    
    try:
        result2 = int(number)
    except ValueError:
        print("yanliş değer girdiniz")
        continue

#girilen parola içinde türkçe karakter hatası veriniz

def checkPassword(parola):

    turkce_karakterler = "şçğüöiı"
    parola = input("parola")

    for i in parola:
        if i in turkce_karakterler:
            raise TypeError("parola türkçe karakter içermez")
        else:
            pass

print("geçerli parola")

try:
    checkPassword(parola)
except TypeError as err:
    print(err)
 