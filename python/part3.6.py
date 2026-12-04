#key value  

cities = ["istanbul", "kocaeli"]
plakalar = [34 , 41]

print(plakalar[cities.index("kocaeli")])  #kocaelinin indeksi yani 0 bize plakalardan 41 ı getircek

#print(plakalar["kocaeli"])

#plakalar = {"key" : "value"}

plakalar = {"istanbul" : 34, "kocaeli" : 41}
print(plakalar["kocaeli"])  #istanbul keyword valuemiz ise 34

plakalar["ankara"] = 6   #plakalara keyrod olarak ankara ve valuesi 6 eklenir
plakalar["koceli"] = 13  #koceli keywordüne yeni value assignment
print(plakalar)

users = {
    "zeri" : {
        "age" : 20,
        "roles" : ["queen"],
        "email" : "zerikara3@gmail.com",
        "adress" : "istanbul",
        "phone" : "123123"
    },
    "dila" : {
            "age" : 20,
            "roles" : ["queen", "diva"],
            "email" : "dila3@gmail.com",
            "adress" : "istanbul",
            "phone" : "12341234"
        }
}

print(users["zeri"]["roles"][0])
'''
students = {
    "120" : {
        "name" : "zeri",
        "surname" : "kara",
        "grade" : "50"
    },
    "125" : {
        "name" : "dila",
        "surname" : "çelik",
        "grade" : "60"
    },
    "128" : {
        "name" : "emir",
        "surname" : "kılıç",
        "grade" : "40"
    },
}
'''
# bilgileri verilen öğrencileri kullanıcıdan aldığınız bilgilerle dictionary içinde saklayınız
#kullanıcı numarasını kullanıcıdan alıp ilgili öğrenci bilgisini gösterin

students = {}

number = input("student id: ")
name = input("student name: ")
surname = input("student surname: ")
grade = input("student grade: ")

students[number] = {
    "name" : name,
    "surname" : surname,
    "grade" : grade,
}
'''
students.update ({    aynı şekilde update methodunu da kullanabilirim
    number:{          ama her öğrenci için yeniden update kullanılmalı
    "name" : name,
    "surname" : surname,
    "grade" : grade,
    })
'''

print(students)

stdno = input("öğrenci no: ")
student = students[number]

print(student)