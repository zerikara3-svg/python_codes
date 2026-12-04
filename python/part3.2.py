name = "zeri"
surname = "kara"
age = 20

greeting = "name is"+ name + "surname is"+ surname +"age is"+ str(age)

# \n new line 

print(greeting[0])  #stringler birer array aynı zamanda
print(len(greeting))  # stringin uzunluğunu verir
print(greeting[2:5]) # 2.indeksten 5.indekse kdr
print(greeting[2:30:2]) # 2.indeksten 30.indekse kdr 2 li indeks al

name2 = "zeri can"
surname2 = "kara"
age2 = "20"
print("my name is {} {}".format(name2, surname2))  #format methodunun içindeki parametre printin içindeki {} yerine gelir
print("my name is {1} {0}".format(name2, surname2))   #0. ve 1. indekslerin yerinin belirtip değiştirebildim
print("my name is {n} {s}".format(n = name2, s = surname2))   #değişkenleri isimlendirip çağırdım

result = 200 / 700
print("the result is {r:1.3}".format(r = result))  # ekrana resultin virgülden önce bir karakterlik boşluk virgülden sonra 3 basamağını printler

print(f"my name is {name2} {surname2} and i am {age2} years old") #printin içine "" önce f koyup variableleri parantez içine yaazbildim
