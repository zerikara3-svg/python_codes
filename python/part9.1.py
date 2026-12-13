#modüller
#1-kendi hazırladığımız modüller
#2-hazır mödüller
 #a-standart kütüphane modülleri
 #b-üçüncü şahıs modülleri
    #pip install package-name

#hazır modül kullanımı
#yöntem 1
import math      #math modülüünü dahil ettik

#value = dir(math)    #math modülündeki her şeyi value variableye atadık
#value = help(math)   #modüldeki tüm fonksiyonları açıklamasıyla birlikte verir
#value = help(math.factorial)    #factorial fonksiyonunun nasıl çalıştığını gösterir

value = math.sqrt(49)   # 49 ün karekökü
print(value)

import math as islem   #başka bir alternatif
#istediğimiz fonksiyona math modül ismiyle değilde istediğimiz isimle erişebilriz
value = islem.factorial(5)


#yöntem 2

from math import *     #kütüphane içinden tüm fonksiyonları import ettim
value2 = factorial(8)


from math import factorial, sqrt    #kütüphane içinden sdc factorial ve sqrt fonksiyonlarını import ettim sdc

def sqrt(x):
    print(str(x))

#import edilmiş fonksiyonla aynı isimde bir fonksiyon varsa en son tanımlanan fonksiyon çağırılır
#yani ekrana 8 yazdırır
#sqrt fonksiyonu math modülünden önce declare edilmiş olsaydı modülün fonksiyonu çağırılırdı
value3 = sqrt(8)
value4 = ceil(9.8)     #import edilmediği için hata verir

#random modülü

import random

#result1 = dir(random)
#result1 = help(random)

result = random.random()  #0.0 ve 1.0 arası random bir sayı üretir 
result = random.random() * 100 #üretilen random sayıyı 100 le çarpar
result = int(random.uniform(1, 10))  #1-10 arası ondalıklı sayı üretir inte çevirirsek tam sayı verir
result = random.randint(1, 100)   #kısa yoldan 1 100 arası random tam sayı üretir

names = ["ali", "ahmet", "zeri"]
result2 = names[random.randint(0, len(names) - 1)]    #listeden rastgele bir eleman verir  range listenin index sayısıını geçmemeli
result2 = random.choice(names)   #listeden rastgele bir eleman seçer

liste = list(range(10))  #10 kdr olan sayılardan liste yapar
random.shuffle(liste)    #10 a kdr sayıların olduğu lsiteyi sayıları random şekilde listeler
result3 = liste

liste2 = range(100)
rsult4 = random.sample(liste2, 3)    # 1den 100 e kdr sayıların olduğu listeden rasgele 3 sayı verir
result3 = random.sample(names, 2)    #names listesinden rastgele 3 sayı alır
print(result2)
