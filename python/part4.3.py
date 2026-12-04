#examples2
number1 = int(input("number: "))
check1 = (0 < number1) and (number1 < 100)

number2 = int(input("number: "))
check2 = (number2 > 0) and (number2 % 2 == 0)

email = "zerikara3@gmail.com"
password = "123456"

email1 = input("email: ")
password1 = input("password: ")

check3 = (email1 == email) and (password1 == password)

numbera = int(input("number1 : "))
numberb = int(input("number2 : "))
numberc = int(input("number3 : "))

check4 = (numbera > numberb) and (numbera > numberc)
print(f"the biggest number is {numbera} {check4}")

check5 = (numberb > numbera) and (numberb > numberc)
print(f"the biggest number is {numberb} {check5}")

check6 = (numberc > numberb) and (numberc > numbera)
print(f"the biggest number is {numberc} {check6}")


midterm1 = float(input("first midterm grade: "))
midterm2 = float(input("second midterm grade : "))
final2= float(input("final grade: "))

average2 =  (0.3 * (midterm1 + midterm2) + 0.4 * final2)
check7 = ((final2 >= 70) or (average2 >= 50)) and (final2 >= 50)
print(f"passed the class {check7}")

name2 = input("name: ")
weight = float(input("weight: "))
height = float(input("height: "))

index = (weight / height) ** 2

slim = (0 <= index) and (index < 18.4)
normal = (18.4 < index) and (index <= 24.9)
fat = (24.9 < index) and (index <= 29.9)

print(f"body mass index is {index} and weight evaluation is slim {slim} ")
print(f"body mass index is {index} and weight evaluation is normal {normal} ")
print(f"body mass index is {index} and weight evaluation is fat {fat} ")


#identity operator : is
x = y = [1, 2, 3]
z = [1, 2, 3]
#objecterlein aynı olup olmadığını yani aynı adresleri tutup turmadıkların bakılır
print( x is y)
print( x is z)

a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)  #true
print(a is b)  #false  is not operatorünü de kullanablriz

#membership operator : in

k = ["apple", "banana"]
print("banana" in x)  # true