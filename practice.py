# ##calculate0r

# print("Hello world!")
# print('My is Damilare')
# name = 'Damilare'
# print(name)
# age = 20
# print= 30
# print(print)



# # types of casing
# # pascal casing
# # snake casing
# # camel casing
# # pascalcasing
# TheCar = "Toyota"
# # snake casing
# the_car = "Toyota"
# # camel casing
# theCar = "Toyota"
# TheCar
# TheCar
# TheCar
# TheMoney="pascal casing"
# snake_casing ="snakecasing"
# snake_in_the_mokey_shadow="food"
# snake_case=

# var1 = 5, 6, 9
# print(var1)
# '''
# types of operators
# Arithmetic operators
# additon
# subtraction
# division
# multiplication
# %MOULUS
# '''





# 0 - 39  -> F
# 40 - 44 -> E
# 45 - 49 -> D
# 50 - 59 -> C
# 60 - 69 -> B
# 70 - 100 -> A
# score = int(input('Enter a score: '))
# if score >= 70 and  score <= 100:
#     print("A")
# elif score >= 60 and score <= 69:
#     print("B")
# elif score >= 50 and score <= 59:
#     print("C")
# elif score >= 45 and score <= 49:
#     print("D")
# elif score >= 40 and score <= 44:
#     print("E")
# elif score >= 0 and score <= 39:
#     print("F")
# else:
#     print(' Score is not recognised')



#     0 - 39  -> F
# 40 - 44 -> E
# 45 - 49 -> D
# 50 - 59 -> C
# 60 - 69 -> B
# 70 - 100 -> A


   #  score = int(input('Enter a score: '))
   #  if score >= 70 and score <= 100:
   #      print("A")
   #  elif score >= 60 and score <=69:
   #      print("B")
   #  elif score >=50 and score <=59: 
   #      print('C')  
   #  elif score >=45 and score <=49:
   #    print("D") 
   #  elif score >=40 and score <=44:
   #      print('E')

   #  elif score >=45 and score <=44:
   #      print('F')
   #  else:
   #      print('i am a boy coding')






# price=  int(input("Enter a number a price between 1 and 1000"))
# if price >=950 and price <=1000:
#  print('HIGHLY RICH')
# elif price >=800 and price <=949:
#  print("Rich")
# elif price >=600 and price <799:
#   print("FAIRLY RICH")


# grade= str(input("Enter the gradee A-D "))
# if grade =="A":
#    print("best possible result")
# elif grade =="C" or grade =="B":
#  print("good results")
#  student_name="damilare"


# student_name="damilare"
# print(type(student_name))
# print(len(student_name))
# print(student_name[0])
# print(student_name[4:])
# print(student_name[-1])
# print(student_name[3:].upper())
# print(student_name .upper())
# print(student_name .capitalize())
# print(student_name .lower())
# print(student_name.upper())
# print(student_name.lower())


# nput('ARE YOU INTERESTED IN THE RIDE?'))
# photo_bill = 0
# if ride_confirm == "yes":
#    print('you may proceed')
# else:
#   print('thank you for your time')

# height= int(input('What is your height'))

# if height > 120:
#     print('You can ride pls proceed to pay')
#     age= int(input("Enter your age" ))

#     if age < 12:
#        photo_bill=5   
#        print('children pay $5')
        
#     elif age <18:
#       photo_bill=7
#       print("youths are to pay $7") 
     

#     else:
#        photo_bill=10
#        print('ADULTS to pay $12')


#     want_photo= input("want to take photos")   
#     if want_photo =="yes":
#     #ass 3 to their bill
#        photo_bill += 3

#        print(f"your final bull is $ {photo_bill}")
    
# else: 
#    print('YOU CANT NOT RIDE')  
   

"""
  PYTHON PIZZA DELIVERY PROGRAM trial
"""
# print('Welcome to python pizza')
# input("Would you like to order somwe pizza?")
# print('what  size of pizza do you want?')
# size= str(input(' Our pizza sizes:small,medium orlarge \n pick one? '))

# # pepperoni= input("do you want pepperoni? yes or no")
# # extra_cheese = input("do you want extra cheese? yes or no")
# bill=0
# if size=="small":
#    print("your bill is $15")
#    bill=15

# elif size=="medium":
#    print('your bill is $20')
#    bill=20
  
# elif size == "large":
#      print("your bill is $25")
#      bill=25

# add_pepperoni=input("would you like to add pepperoni for? yes or no \n "
#      "if yes small")
# """
# """
     
#     if add_pepperoni=='yes'and add_pepperoni=="small":
  
#       print('you have been charged with $2')
#       bill +=2
#       print(f"your new bill is ${bill} ")
#     elif add_pepperoni=="yes" and add_pepperoni=="medium" or "large":
#       print('you have been charged with $3')
#       bill +=3
#       print(f" your new bill is ${bill}")


#     else:
#         print('thank you')
 


# """ pizza deliveries

# """

# print('Welcome to python pizza deliveries ')
# size= input('what sixe pizza do you wnat? S,M OR L: ')
# pepperoni= input('Do you want pepperoni on youe pizza? Y or N:')
# extra_cheese= input("Do you want extra cheese? Y or N: ")

# #WORK OUT HOW MUCH THEY NEED TO PAY BASED ON THEIR SIXE CHOICE
# bill=0
# if size=="S":
#    bill +=15

# elif size=="M":
#     bill +=20


# elif size=="L":
#      bill+=25
# else:
#      print("wrong unput")




# #WOrk on how much to add to their bill based on their pepperoni chocie
# if pepperoni=="Y":
#    if size =="S":
#       bill +=2
#    else:
#       bill +=3 


# #work out their final amount based on whether if they want exrtra cheese
# if extra_cheese=="yes":
#     bill +=1

# print(f"your final bill is: ${bill}")


'''
you are asked to create a ussd protocol system
'''

'''
Classwork 1: Student Grade Categorization
Write a Python program that:

Takes a student's score as input.

Categorizes the score into grades:

90-100: "Excellent"

80-89: "Very Good"

70-79: "Good"

1` 60-69: "Fair"

50-59: "Pass"

Below 50: "Fail"

If the input is invalid (negative or above 100), show an error message.
'''
# score=int(input('This student grade is:- '))
# if score>=90 and score<=100:
#     print('EXcellent')
# elif score>=80 and score<=89:
#     print('Very Good')
# elif score>=70 and score<=79:
#     print('Good')
# elif score>=60 and score<=69:
#     print('Fair')
    
# elif score>=50 and score<=59:
#     print('pass')
# elif score >=49:
#     print('Fail')
# else:
#     print('ERROR#####')


#     '''Classwork 2: ATM Withdrawal System
# Write a Python program that:

# Asks the user for a PIN code (assume the correct PIN is "1234").

# If the PIN is wrong, print "Incorrect PIN. Access Denied."

# If correct, show a menu:

# 1. Check Balance
# 2. Withdraw Money
# 3. Exit

# If "Check Balance" is chosen, display "Your balance is $5,000"

# If "Withdraw Money" is chosen:

# Ask the user how much to withdraw.

# If the amount is greater than $5,000, print "Insufficient funds."

# Otherwise, print "Transaction successful."

# If "Exit" is chosen, print "Thank you for banking with us!"


#     '''


atm_pin= str(input('input your atm pin:- '))
if atm_pin =="1234":
   print(''' Selcect an Option:-
         1.Check Balance
         2. Withdraw Money
         3. Exit
''')
# else:
#    print('Wrong Pin')
        
 
   atm_access=int(input('Select an Option:- '))
   if atm_access ==1 :
      print('Your balance is $5000')
   elif atm_access==2:
      atm_balance=int(input('How much do you want to withdraw'))
      if atm_balance<=5000:
         print('Transaction Successful')
      elif atm_balance>5000:
         print('Insufficient balance')
      else:
         print('invalid choice')
   elif atm_access==3:
       print('Thank you for choosing us')
   else:
     print('invalid option')
  
else:
   print('Wrong Pin')


# Classwork 3: Login System with Limited Attempts
# Write a Python program that:

# Asks the user to enter a username and password.

# The correct username is "admin" and the password is "12345".

# The user has 3 attempts to enter the correct credentials.

# If the user enters wrong details 3 times, display "Access denied."

# If correct, display "Login successful. Welcome!"








# Classwork 5: Simple Banking System
# Create a Python program that:

# Asks for a PIN ("1234" is the correct one).
# If the PIN is wrong, display "Wrong PIN. Access denied."

# If correct, show a menu:
# 1. Check Balance
# 2. Deposit Money
# 3. Withdraw Money
# 4. Exit

# If "Check Balance" is chosen, display "Your balance is $5000".

# If "Deposit Money" is chosen:

# Ask the user how much they want to deposit.

# Increase the balance by that amount and show the new balance.

# If "Withdraw Money" is chosen:

# Ask how much to withdraw.

# If the amount is greater than the balance, show "Insufficient funds."

# Otherwise, complete the transaction and show the new balance.

# If "Exit" is chosen, display "Thank you for banking with us."

















# atm_pin=int(input('Input your atm pin'))
# if atm_pin== 1234:
#  print('''
# 1. check Balance
# 2.Withdraw Money
# 3.Exit
# ''')

#  atm_access=int(input('select your options:- '))
#  if atm_access=='1':
#      print('your balance is $5000')
   
#  elif atm_access=="2":
#    atm_balance=input('how mcuh do you want ti withdraw?:- ')
#    if atm_balance <="$5000":
#      print('Transaction successful')
#    else:
#       print('Insufficient funds')

#   if atm_access==3:
#      print('Thank you for banking with us')
# else:
#   print('in correct pin...Access enied')


# Asks for a PIN ("1234" is the correct one).
# If the PIN is wrong, display "Wrong PIN. Access denied."

# If correct, show a menu:
# 1. Check Balance
# 2. Deposit Money
# 3. Withdraw Money
# 4. Exit
 
bank_pin=input('Please input a pin')
if bank_pin=="1234":
   print('Welocome to Safercliq bank\n' \
   'pls select from the MENU')
   print('''
         1. Check Balance
         2. Deposit Money
         3. Withdraw Money
         4. Exit ''')
else:
   print('INVALID PRINT')
   
   ##################################################################################################### 
