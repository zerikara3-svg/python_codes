#1-100 arasında rastgele üretilecek bir sayıyı aşağı yukarı ifadeleri ile buldurmay açalışın
#random madülü için python random şeklinde arama yapın
#100 üzerinden puanlama yapın. her sour 20 puan
#hak = 5

import random
number = random.randint(1, 100)

print("enter a number")


tries = 5
count = 0
while tries > 0:
    tries -= 1
    count += 1
    enterednumber = int(input("entered number: "))

    if number == enterednumber:
        print(f"founded and your score is {100 - count * 20}")
        break 

    elif number > enterednumber:
        print("more")
    else:
        print("less")

    if tries == 0:
        ("you're out of guesses")

#girilen bir sayının asal olup olmadığını bulun

number2 = int(input("entered number: "))
prime = True
if number2 == 1:
    print("1 is not a prime number")

for i in range(2, number2):
    if number % i == 0:
        prime = False
        break
if prime:
    print("the number is a prime number")
else:
    print("the number is not a prime number")
