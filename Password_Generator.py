import string
a = int(input("Enter the length of the password: "))
b = (string.ascii_letters + string.digits + string.punctuation)
remove = '<>.^!(){}[]#%&+*/:;\'", '
for char in remove:
    b = b.replace(char, "")
import random
i = ""
for _ in range(a):
    i += random.choice(b)
print("Your generated password is:", i)
    