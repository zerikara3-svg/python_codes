#dosya açmak ve oluşturmak  için open() kullanılrı 
#w yazma modu
  #dosyayı konumda oluşturur ve dosya içeriğini siler ev yeniden ekleme yapar
#a ekleme modu
#x oluşturma mdou
#r okuma modu
#ikinci parametre boş kalsa bile default olrak r atanır

#w
#açılan dosyayı resulta atadım dosyaya yapcağım işlemleri result üzerinden yapabilmek için
result = open("newfile.txt", "w")   #open(dosya ismi, yapmak istediğimzi işlem)
result.close()    #dosyayı kapattım

file = open("C:/users/zerikara/desktop/newfile2.txt", "w")
print(result)   

#a bilgi ekler dosyaya her çalıştırıldığında
file = open("newfile.txt", "a")
file.write("zeri")
file.close()

#x
file = open("newfile.txt", "x")
#hata verir çünkü ztn olan dosyayı açmaya çalışırız

#r read file
try:
    file = open("newfile","r")
    print(file)
except FileNotFoundError:
    print("dosya okuma hatası")
finally:
    print("dosya kapandı")
    file.close()

file2 = open("newfile3.txt", "r")

#for loop ile her satırı yazdırırız
for i in file2:
    print(i)
file.close()

#for döngüsü ile yaptığımzı işlemi read() func ile de yapabiliriz

content = file2.read()
print(content)
file.close()

#########
content2 = file2.read(5)   #ilk 5 karakterleri alıp okur yani 5 byte
print(content)
file.close()

#readline() func bir satır okur

content3 = file2.readlines()    #bir satırı okur
print(content3)
file2.close()

#her satırdaki karakterleir listenin bir elamanı yapıp liste oluşturur
liste = file2.readlines()
print(liste)
file2.close()





