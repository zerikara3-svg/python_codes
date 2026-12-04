#assignment operators
values = 1, 2, 3

print(values)
print(type(values))

x, y, z = values
#valuesde 3 den fazla eleman varsa value error verir
print(x, y, z)

values2 = 1, 2, 3, 4, 5

x2, y2, *z2 =values2
#3 4 ve 5 olan elemanları * operatorle z ye atar
#z bir list olur ve indeks numaralarıyla istediğimiz elemana ulaşabiliriz
print(x2, y2, z2)   

#example

a, b, c = 2, 5, 107

numbers = 1, 5, 7, 10, 6

print("please enter a number")
n1 = int(input("first number: "))

print("please enter another number")
n2 = int(input("second number: "))

result = n2 * n1 - (a + b + c)
print(result)

result2 = y // x  #kalansız bölme
print(result2)

sum = x + y + z
result3 = sum % 3
print(result3)

result4 = y ** x
print(result4)


x, *y, z = numbers
result5 = z**3
print(result5)

result6 = y[0] + y[1] + y[2]
print(result6)




