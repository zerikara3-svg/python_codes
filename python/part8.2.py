#inheritance

class Person():
    def __init__(self):
        self.firstname = self.fname
        self.lastname = self.lname
        print("person created")

    def who_am_i(self):
        print("i am a person")

    def eat(self):
        print("i am eating")

class Student(Person):    #student classı person classından türetilmiş
    def __init__(self, fname, lname, number):
        Person.__init__(self, fname, lname)
        self.studentnumber = number       #studenta özel oluyor
        print("Student created")

    #override
    def who_am_i(self):        #person classındaki methodla aynı isimde olmasına rağmen ekrana i am a student yazar
        print("i am a student")

    def sayhello(self):
        print("hello i am a student")

class Teacher(Person): 
    def __init__(self, fname, lname, branch):
       super().__init__(fname, lname)   #student da yaptığımzı gibi uzun uzn yapmak yerine super kullandım ve böylece self kullanmama gerek kalmadı
       self.branch = branch

    def who_am_i(self):
        print(f"i am a {self.branch} teacher")


p1 = Person("zeri", "kara")
p2 = Student("dila", "çelik", 25325)    #ekrana person created yazdırır
p3 = Teacher("esra", "korkmaz", "math")

p3.who_am_i()

print(p1.firstname + p1.lastname)
print(p2.firstname + p2.lastname + str(p2.studentnumber))

p1.who_am_i()
p2.who_am_i()

p1.eat()
p2.eat()

p2.sayhello()

################
#special methods

class Movie():
    def __init__(self, title, director, duration):
        self.title = title
        self.director = director
        self.duration = duration
        print("move object created")

    def __str__(self):
        return f"{self.title} by {self.director}"

    def __len(self):
        return self.duration

    def __del(self):      #kullanıcıya silindiğinii söylemek için 
        print("movie is deleted")

m = Movie("name", "director", 120)
print(str(m))   #str mthodu oluşturulmadan hata verir
print(len(m))   #str metodu oluşturulmadan hata verir

del m 
print(m)  #del ile objecti sildiğim için error verir

##################

class Question():
    def __init__(self, text, choices, answer):
        self.text = text
        self.choices = choices
        self.answer = answer

    def checkanswer(self, answer):
        return self.answer == answer

q1 = "which one is the best programing language ? ", ['C#', 'Python', 'js', 'C++'] , 'C++'
q2 = "which one is most popular programing language ? ", ['C#', 'Python', 'js', 'C++'] , 'C++'
q3 = "which one is the highest-paying programing language ? ", ['C#', 'Python', 'js', 'C++'] , 'C++'

print(q1.checkanswer("python"))
print(q2.checkanswer("C++"))
print(q3.checkanswer("C#"))
