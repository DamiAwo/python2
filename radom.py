import random as rd
# # 

##CORRECTION
password = 'dami'
input('ENTWER PASSWORD: ')
while password == password:
   print('correct password')
   break
else:
   print('INCORRECT')
 

 ######Wrong
password=int(input('Enter a PASSWORD:'))
num_password=rd. randint(1,11)
if password==num_password:
    print('you are successful')
else: 
 print('try again')
    
# # ###

import random
# print(random.uniform(1,30))
# print(random.random())
print(random.randint(1,20))

random_head_tail=random.randint(0,1)
if random_head_tail==0:
  print('HEAD')
else:
  print('TAILS')



# number=random.random()*10

'''
Write a Python program that:
Prompts the user to enter a password.
If the password is "dami", the program should:
Generate a random float between 0 and 10.
Ask the user to input a number (but do not use it).
Print the generated random number.
If the number is greater than 5, print "TRUE", otherwise print "FALSE".
'''

shola=input('INPUT YOUR PASSWORD: ')
if shola == 'dami':
   number=0
   number=random.random()*10
   enter=int(input('input a number: '))
   print(number)
   if number>5:
     print('TRUE') 
   elif number<10:
     print('FALSE')
   

##############################################################################3333
hola = input('INPUT YOUR PASSWORD: ')
if hola == 'dami':
    number = random.random() * 10
    enter = int(input('Input a number: '))  # Optional, not used
    print(f'Generated number: {number:.2f}')
    
    if number > 5:
        print('TRUE')
    else:
        print('FALSE')

 