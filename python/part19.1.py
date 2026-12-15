#numpy

import numpy as np
'''
#python list
py_list = [1, 2, 3, 4, 5, 6, 7, 8]

#numpy array
np_array = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])

py_multi = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
np_multi = np_array.reshape(3, 3)    #3 e 3 lük bir matris

size = np_multi.ndim    #size verir
print(np_multi)

######################

result = np.arange(1, 10, 2)    #array oluşturur 1 den 10 a kdr 2şer artan sayılardan oluşan array
result = np.zeros(10)     #10 tane 0
result = np.ones(10)      #10 tane 1
result = np.linspace(0, 100, 5)    #0 dan 100 e 5 tane elemanalrı düzenli artışlı array
result = np.random.randint(0, 10)
result = np.random.randint(1, 10, 3)   # 1 den 10 kdr 3 tane random sayı
result = np.random.rand(5)   # 1 le 0 arası 5 sayı

##########################

numbers = np.array([1, 2, 3], [4, 5, 6], [7, 8, 9])
result2 = numbers[5]   #5 indeksli elemana ulaşır
result2 = numbers[1, 2]    #1.satır 2.sütun
print(result2)

arr1 = np.arange(0, 10)
arr2 = arr1 #referans yoluyla kopyalama
arr2 = arr1.copy()  #arr2 de deki değişiklikler sdc rr2 yi etkiler
arr2[0] = 20   #arr2 ve arr1 değerleri değişir

##########################

numbers1 = np.random.randint(10, 100, 6)
numbers2 = np.random.randint(10, 100, 6)

print(numbers1)
print(numbers2)

result3 = numbers1 + numbers2   #indeksleri aynı olan elemanları toplayıp array yapar
#diğer işlemleri de yapabiliriz

result3 = np.sin(numbers1)     #elemanları sinusunu alır

mnumbers1 = numbers1.reshape(2, 3)

result = np.vstack((numbers1, numbers2))   #matrisleri dikey olsrak birleştirir
result = np.hstack((numbers1, numbers2))   #matrisleri yatay olsrak birleştirir

result = numbers1 >= 5   #numbers1 in elemanlarının hepsinin 5 den büyük olup olmadığına bakar ona göre boolean değer döndürür
'''
#######################################

num = np.array([10, 15, 30, 45, 60])

num2 = np.arange(5, 15)

num3 = np.arange(50, 100, 5)

num4 = np.zeros(10)

num5 = np.ones(10)

num6 = np.linspace(0, 100, 5)

num7 = np.random.randint(10, 30, 5)

num8 = np.random.randn(10)

num9 = np.random.randint(10 , 50, 15).reshape(3, 5)
print(num9)

