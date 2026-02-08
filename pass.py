import random
import string

print("------ Password Generator ------")

length = int(input("Enter desired password length: "))

# Characters to use in password
characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print("\nGenerated Password:")
print(password)
