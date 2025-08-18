# print("Hello world!")
# commenting in python
# commenting are use for debugging and documenting
'''single line comenting'''
"""double line comenting"""

"""
 
"""
# Open Source	Python is free to use, modify, and distribute	Anyone can contribute to Python or create libraries
#  Easy to Learn & Read	Python uses simple, human-readable syntax	print("Hello, World") is clear and concise
#  High-Level Language	Abstracts away low-level machine details	You don’t manage memory manually
#  Interpreted Language	Runs line by line via an interpreter	No need to compile before running
#  Object-Oriented & Functional


# python variables
# python variables are used to store data in a program
# object is anything that has proprty

# 
#  Rules guiding variable declaration
#  variable name should start with a letter or underscore
#  variable name should not start with a number
#  variable name should not contain special characters except underscore
#  variable name should not be a reserved keyword in Python
#  variable name should be descriptive and concise
#  variable name should not contain space character 

# print("Hello world!")
# print('My is Damilare')
# name = 'Damilare'
# print(name)
# age = 20
# print= 30
# print(print)


#  Why Use Comments?
# To explain what your code is doing.
# To remind yourself of something.
# To skip a line of code for now (maybe you're testing something).
# To organize your code
# To make your code more readable for others (or yourself in the future).


# we have 2 types of commenting in python
# single line commenting
''' # this is a single line comment'''
# multiple line commenting
"""this is a multi line comment"""


# types of casing
# pascal casing
# snake casing
# camel casing
# pascalcasing
TheCar = "Toyota"
# snake casing
the_car = "Toyota"
# camel casing
theCar = "Toyota"

# types of variables

# multiple varaible single value
# example
var1= var2= var3 = 5
# print(var3)
# multiple varaible multiple value   
var1, var2, var3 = 6, 7, 8

# Single varaible multiple value
var1 = 5, 6, 9
# print(var1)

# Data types
# 1. Number types
# 2. string types
# 3. boolean types
# 4. sequence types
# 5. Dictionary
# 6. set
# 7. Bytes types

# Number types
# integer
# float
# complex number
# integers are whole number such as 30, 50 60 10 2 3
age = 49

# float are decimal number such as 5.6, 60.2, 67.0
age  = 70.8
# print(int(age))
# print(type(age))

go = '50'
# print(type(go))
# print(int(go))


# complex number are 20+6j, 4j, 
age = 50+ 1j
# print((age))



# string type
# str
school = 'Sqi college od ict'
# print(type(school))

# boolean type
# boolean this talking about True or False
#  the short form is bool

IsMarried = True
# print(type(IsMarried))
is_married = False

# SEQEUNCE TYPE
list
range
tuple

list
# list are mutable,or changeable, ordered,indexed, duplicates are allowed
list = ['orange', 'apple', 'banana', 'mango', 'orange']
# print(type(list))
# print(list[3])
# print(list)

range
# range is used to generate a sequence of numbers  
# it is immutable, ordered, indexed
ran = range(2,100)

# print(type(ran))

tuple
# tuple are immutable, ordered, indexed, duplicates are allowed
tuple = ('orange', 'apple', 'banana', 'mango', 'orange')
# print(type(tuple))

# mapping type
# dict
# dictionary are mutable, unordered, indexed, duplicates are not allowed
person1 ={
    # keys: value
    'name': 'Damilare',
    'age': 20,
    'isMarried': False
}
# print(type(person1))
# print(person1['name'])
# print(person1['age'])
# print(person1.keys())
# print(person1.values())
# print(person1.items())


# set
# set are mutable, unordered, indexed, duplicates are not allowed
set = {'orange', 'apple', 'banana', 'mango', 'orange'}
# print(type(set))
# print(set.add('grape'))
# print(set.remove('orange'))

# Cocatinations
# cocatination is the process of joining two or more strings together
# example
first_name = 'Damilare'
last_name = 'Awolowo'
age = '2.0'
Hobby= 'coding'

# print('My name is ' + last_name + ' ' + first_name + ' I am  '+ age + ' years old.')

# print(f' My name is {last_name} {first_name}, I am {age} years old. I love {Hobby}')

# python oprators
# 1. Arithmetic operators
# 2. Assignment operators
# 3. Comparison operators
# 4. Logical operators
# 5. Identity operators
# 6. Membership operators
# 7. Bitwise operators

# Arithmetic operators
# Arithmetic operators are used to perform arithmetic operations such as addition, subtraction, multiplication, and division + - * / % ** //
# val = 20
# val2 = 17
# print(val// val2) # addition

# Assignment operators
# Assignment operators are used to assign values to variables = == += -= *= /= %= **= //=

# val = 21
# if val == 20:
#     print("value is 20")
# else:
#     print("value is not 20")
# print(val)

# Logical operators
# and, or, not

# and
# A ------ B------ output
# T________T_______T
# T________F_______F
# F________T_______F
# F________F_______F

# # or
# A______ B______ output
# T_______T_______Tw
# T_______F_______T
# F_______T_______T
# F______F________F

# # not
# A_____ output
# T______F
# F______T


# 1 is not 2
# 2 is not 4

x = 10
y = 20
# print(x > y and x < y)
# print(x < y or x > y)
# print(not(x < y))

# comparison operators
# comparison operators are used to compare two values and return a boolean value
# ==, !=, >, <, >=, <=
a = 10
b = 20
# print(a == b)
# print(a != b)
# print(a > b)
# print(a < b)
# print(a >= 10)
# print(b <= 10)



# 0 - 39 -> F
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





# identity operators
# identity operators are used to compare the memory location of two objects
# is, is not
# example 
# c = [1, 2, 3]
# d = c
# y =[4, 5, 6]
# print(c is d)
# print(c is not d)
# print(c is y)


# membership operators
# membership operators are used to check if a value is present in a sequence
# in, not in
# example
# my_list = ['orange', 'Apple', 'banana', 'mango']
# print('apple' in my_list)
# print('apple' not in my_list)
# print('grape' in my_list)

# Bitwise operators
# Bitwise operators are used to perform bitwise operations on integers
# & (AND), | (OR), ^ (XOR), ~ (NOT), << (left shift), >> (right shift)

##assignment
# print('welcome to my calc app......')  
# val1 = int(input('Enter a number: '))
# val2 = int(input('Enter a number: '))
# def()
# print('''
#     1. Addition
#     2. Subtraction
#     3. Multiplication
#       choose-:  ''')
# choice = input('Enter a choice: ')
# if choice == '1':
#     print(f'My answer is: {val1 + val2}')
# elif choice == '2':
#     print(f'My answer is : {val1 - val2}')
# elif choice == '3':
#     print(val1 * val2)  
# else:
#     print('Invalid choice')
#     print('Please try again')
# ()
#         # Assignment
    # read up on nested if
    # build a palidrome checker using nested if


#     #    Python strings
# student_name = 'damilare'
# student_num = 84
# print(student_name)
# print(type(student_num))
# print(len(student_name))
# print(student_name[0])
# print(student_name[-1])
# print(student_name[-2])
# slicing
# print(student_name[0:2])
# print(student_name[0:3])
# print(student_name[0:4])
# print(student_name[:3])
# print(student_name[3:].upper())
# print(student_name[0:2])
# print(student_name.capitalize())
# print(student_name.upper())
# print(student_name.lower())
sentence = 'damilare is a python programmmer'
# # # num = [1,2,3,4]
# print(sentence.capitalize())
# print(sentence.replace('damilare', 'Abimbola'))
# # print(sentence.)
# print(sentence.count('a'))
# print(sentence.count(' a '))
# print(len(sentence))
# # # print('I am a girl\nwhat about you?')
# print(sentence.split('a'))
# print(sentence.strip('a'))
# print(len(sentence))
# print(len(sentence.strip('/-')))
# print(len(sentence.strip()))
# items = ['+234','8079915519']
# print(''.join(items))
# items = ['Awolowo' , 'Damilare']
# print(''.join(items))
# print(sentence.upper())
# print(sentence.endswith('programmmer'))
# print(sentence.startswith('Abimbola'))
# print(student_name.isdecimal())
# print(student_name.encode())
# print(student_name.islower())
# print(sentence.isalpha())


# Escape charaters 
# \ backslash n \n
                        # python collections/array
# list, tuple, set, dictionary
# list =  Are ordered, mutable or changeable, can be indexed ,accept  duplicate value 
# students = ['lenny','Oyo','Aliyah','Bola', 'seun']
# print(students[-4:-1])
# print(students[::-1])
# print(students[4])
# students[:2] = ['Abimbola', 'Abimbola']
# print(students)

# students[0], students[1] = 'Abimbola', 'Abimbola'
# print(students)
# students.reverse()
# students.append('Dammy')
# students.extend(['Dammy','John','Shola'])
# # print(students)
# students.remove('Dammy')
# students.pop(1)
# students.clear()
# students.insert(0, 'Tolu')
# print(students)
 
   # arr = [12, 34.4, 'Yemo', 'Yemi', False, ['pineapple', 'grape']]
# print(arr)
# print(arr[-1][0][0])
# print(arr[-3:-1])
# arr[2] = 'Olayemi'
# print(arr)
# print(arr[0:3])

# escape characters
# \n new line
# \t tab
# \r carriage return
# \b backspace
# \ single quote

# print('My name is\nyemi oseronke')
# print('My name is\tyemi oseronke')
# print('My name is\ryemi oseronke')
# print('My name iss\byemi oseronke')
# print('it\'s my ball')




amount_balance=200000
def app():
   print(  'WELCOME TO DAMI BANKING APP')
   print(  '''
    1.Deposite
    2.Withdraw
    3.Check Balance
    4.Buy Airtim
    5.Transfer
    0.exit''')

   choice=input('Enter a choice:')
   if choice=="1":
       Deposite()
   elif choice=="2":
       Withdraw()
   elif choice=="3":
       Check_balance()
   elif choice=="4":
       Buy_Airtime()
   elif chioce=="5":
        Transfer( )
   elif choice==0:
        print('THANK YOU FOR USINF THE BANK')
        exit()
   else:
        
        print('INVALID CHOICE')
        app()


def Deposite():
    account_no: int(input("input your account number:- "))
    amount_deposite=float(input('input the amount you want to deposit'))
    if amount_deposite < 0:
        print('Your deposite is empty')
    elif account_no !=10:
        print('Error occured ')
      

    else:
      amount_deposite+= amount_balance 
      print(f"your amount balance ia:{amount_balance}  ")
    
app()



    