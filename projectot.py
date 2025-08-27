#Password Generator Project
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']



# print('welcome to the pypassword generator')

# nr_letters=int(input("How many letters would you like in your password? \n"))


# nr_numbers=int(input('how are your numbers would you like in your password  \n'))

# nr_symbols=int(input('how many symbols would you like in your password  \n'))


# password=""

# for char in range(1,nr_letters+1):
#     password += random.choice(letters)


# for char in range(1,nr_numbers+1):
#     password+=random.choice(numbers)

# for char in range(1,nr_symbols+1):
#     password+=random.choice(symbols)

# print(password)





password_list=[]
nr_letters=int(input('how many letters woulf you like your password to have'))

nr_symbols=int(input('how many symbols would you like your password to have'))

nr_numbers=int(input('how many numbers woulfd you like your password to have '))

for char in range(1,nr_letters+1):
    password_list.append(random.choice(letters))


for char in range(1,nr_numbers+1):
    password_list.append(random.choice(numbers))

for char in range(1,nr_symbols+1):
    password_list.append(random.choice(symbols))

print(password_list)

##WE WILL THEN MAKE IT ABIT MORE COMPLWX BY SHUFFLING IT

random.shuffle(password_list)
print(password_list)


##CONVERT BACK TO STRING USING LOOP
password_new=''
for char in password_list:
    paswassword_new+=char
    
