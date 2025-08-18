import random
letters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','w','x','y','z']
numbers=['0','1','2','4','5','6','7','8','9']
symbols=['!','@','#','$','%','*','^']
print('welcome to the pypassword generator')
my_letters=int(input('how many letters would you like in your password? \n'))
my_symbols=int(input(f'how many symbols would you like \n'))
mY_numbers=int(input(f'how many numbers would you like \n'))
password=''
for one in range(1, my_letters +1):
    random_letters=random.choice(letters)
    password += random_letters


for one in range(1, my_symbols+1):
    random_symbols=random.choice(numbers)
     password+=random_symbols

for one in range(1,mY_numbers+1):
      random_numbers=random.choice(symbols)
      password += random_numbers
print(password)








