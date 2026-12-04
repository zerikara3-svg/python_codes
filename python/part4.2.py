#comparison operators
a , b, c, d = 5, 5, 10, 4

result = (a == b)  #true
result = (a == c)  #false

result = (a != b)  #false
result = (a != c)  #true

#examples
print("please enter the first midterm grade")
fmid = float(input("first midterm: "))

print("please enter the second midterm grade")
smid = float(input("second midterm: "))

print("please enter the final grade")
final = float(input("final: "))

average = (0.3 * (fmid + smid) + 0.4 * final)
result2 = average > 50
print(f"your average is {average} and your course pass status is {result2}")

#girilen sayı tek mi çift mi
print("please enter a number")
n1 = int(input("number: "))

result3 = (n1 % 2 == 1)

print(f"{n1} is odd {result3}")

#girilen sayın negatif mi pozitif mi?
print("please enter a number")
n2 = int(input("number: "))

result4 = n2 >= 0

print(f"{n2} is positive {result4}")

#and 
x = 5
andd = (x > 5) and (x < 10)

#or
orrr = (x > 0) or (x % 2 == 0)

#not
nottt = not(x > 0)

