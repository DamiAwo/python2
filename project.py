import random
# letters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','w','x','y','z']
# numbers=['0','1','2','4','5','6','7','8','9']
# symbols=['!','@','#','$','%','*','^']
# print('welcome to the pypassword generator')
# my_letters=int(input('how many letters would you like in your password? \n'))
# my_symbols=int(input(f'how many symbols would you like \n'))
# mY_numbers=int(input(f'how many numbers would you like \n'))
# password=''
# for one in range(1, my_letters +1):
#     random_letters=random.choice(letters)
#     password += random_letters


# for one in range(1, my_symbols+1):
#     random_symbols=random.choice(numbers)
#     password+=random_symbols

# for one in range(1,mY_numbers+1):
#     andom_numbers=random.choice(symbols)
#     password += random_numbers
# print(password)


#Password Generator Project
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n")) 
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

Eazy Level
password = ""

for char in range(1, nr_letters + 1):
  password += random.choice(letters)

for char in range(1, nr_symbols + 1):
  password += random.choice(symbols)

for char in range(1, nr_numbers + 1):
  password += random.choice(numbers)

#for char in range(1, nr_letters + 1):
#becomes
#for char in range(1, 6):

print(password)

#Hard Level
password_list = []

for char in range(1, nr_letters + 1):
    password_list.append(random.choice(letters))

for char in range(1, nr_symbols + 1):
  password_list += random.choice(symbols)

for char in range(1, nr_numbers + 1):
  password_list += random.choice(numbers)

print(password_list)
random.shuffle(password_list)
print(password_list)

password = ""
for char in password_list:
  password += char
##This means: “Take each item (char) one by one from the list password_list.”

#password += char
#+= means add to what is already there.
##First time: password = "A"
##Second time: password = "A$"
##Third time: password = "A$7"
##Fourth time: password = "A$7z"
##At the end, you get one single password string.


print(f"Your password is: {password}")