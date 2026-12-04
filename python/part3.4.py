#string methods
'''
message = "hello. world"
message = message.upper()  #message variabledeki tüm kaarkterleri büyük harfe çevrdi
message = message.lower()  #küçük harf yapar
message = message.title()  # her kelimenin baş harfi büyük yapar
message = message.capitalize()   #sdc ilk kelimenin baş harfiin büyük yapar
message = message.strip()   #krakterlein başındaki ve sonundaki boşluk karakterini kaldırır
message = message.split()   #karakterin içindeki boşluk karakterlerinden ayırdı array mantığı
print(message[2])  #ekrana world yazdırır
message = message.split(".") #karakteri noktalardan itibaren ayırır
message = " ".join(message)  #karakterleri birleştirir va araya boşluk bırakarak yapar
print(message)
index = message.find("world")  #variablenin içinden bulmak istediğim karakterleri bulmak için
isfound = message.startswith("h")
isfound = message.endswith("s")
message = message.replace("hello", "hi")
message = message.center(100) #100 karaterlik boşluk bırakıp centerlar

print(isfound)

website = "http://www.zericankara.com"
course = "python kursu: baştan sona ython programlama rehberiniz (40 saat)"

assign = " hello world "
assign.strip()

website.replace("http://www"," ").replace(".com", " ")
print(website)

course = course.lower()
website = website.count("a")
website = website.startswith("www")
website = website.endswith(".com")
website = website.find(".com")

my_list = [1, 2, 3]
my_list = ["bir", 2, True, 5.6]
print(my_list)

list1 = ["bir", "iki", "üç"]
list2 = ["dört", "beş", "alti"]
numbers = list1 + list2
print(numbers)'''

cars = ["bmw", "mercedes", "opel", "mazda"]
length = len(cars)
first = cars[0]
end = cars[len(cars)-1]
cars[3] = "toyota"
result = "mercedes" in cars
print(result)
print(cars[-2])
result2 = cars[0:3] + cars[:3] + cars[-2:]
cars[-2:] = ["toyota,", "renault"]
studenta = ["yiğit", "bilgi", 2010, [70, 60, 70]]
