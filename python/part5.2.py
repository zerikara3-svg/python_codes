#examples
name = input("name: ")
age = int(input("age: "))
degree = input("degree: ")

if age > 18:
    if (degree == "high school") or (degree == "university"):
        print("you can have drivers license")
    else:
        print("you can not have drivers license")
else:
    print("you can not have drivers license")

exam1 = float(input("first grade: "))
exam2 = float(input("second grade: "))
exam3 = float(input("third grade: "))

average = (exam1 + exam2 + exam3) / 3

if (0 < average) and (average < 24):
    print("your score is 0")
elif (25 < average) and (average < 44):
    print("your score is 1")
elif (45 < average) and (average < 54):
    print("your score is 2")
elif (55 < average) and (average < 69):
    print("your score is 3")
elif (70 < average) and (average < 84):
    print("your score is 4")
else:
    print("your score is 1")

#datetime modülü
import datetime 
date = input("date vehicle entred service")
date = date.split("/")
print(date[0])
print(date[1])
print(date[2])

entered_road = datetime.datetime(int(date[0]), int(date[1]), int(date[2]))
noww = datetime.datetime.now()
diff = noww - entered_road
days =diff.days

if days <= 365:
    print("first service")
elif days > 365 and days <= 365*2:
    print("second service")
elif days > 365 * 2 and days <= 365 * 3:
    print("third service")
else:
    print("unvalid days")
