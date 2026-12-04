website = "http://www.sadikturan.com"
course = "python kursu: baştan sona python programlama rehberiniz (40 saat)" 

print(len(course))
print(website[7:10])
print(website[22:25])
print(course[0:15]+course[50:65])
print(course[::-1])

name, surname, age, job = "zeri", "kara", "32", "student"
print(f"my name is {name} {surname} and i am {age} years old also i am a {job}")

s = "hello world"
s = s[0:6] + "W" + s[-4:]
print(s)

s.replace("w", "W")
print(s)

result = "abc" * 3  #abc yi 3 kere yan yana yazdırmayı sağlar
print(result)