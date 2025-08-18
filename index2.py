
# float# print("Hello world!")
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

name = 'sayo'

# print(name)
# @ = 'sayo'  # this is not a valid variable name
# print(@)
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
''

# NameSake = "Damilare Awolowo" pascal casing
# name_sake = "Damilare Awolowo" # snake casing
# nameSake = "Damilare Awolowo" # camel casing
# # namesake =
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
# var1= var2= var3 = 5
name1 = 'Sayo' ,' Damilare', 'Abimbola'
# print(name1)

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
# 7. Bytes 
# number types 
# integer, float, complex number
# int are whole numbers, such as 1, 2, 3, 4, 5
# float are decial numbers such as 60.5 2.4 
# complex numbers are numbers with a real and imaginary part, such as 2 + 3j
data = '30'
# print(type(data))  # complex number

# string types
# string types are used to store text data, such as 'Hello World', "Python is fun", 'Damilare Awolowo'
dog  = 'python'
# print(dog)
# print(type(dog))  # string type
# str
# int
# float
# complex
# bool

#  boolean turns True or False

is_raining = True
is_sunny = False
# print(type(is_raining))  # boolean type
# dog  = 10
# if dog != 5:
#     print(True)

bool
# else:
#     print(False)



# Number types
# integer, 60.2, 67.0
age  = 70.8
# print(int(age))
# complex number
# integers are whole number such as 30, 50 60 10 2 3
age = 49

# float are decimal number such as 5.6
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
my_list = ['orange', 'apple', 'banana', 'mango', 'orange']
# print(my_list)  # count the number of times 'orange' appears in the list

# print(type(my_list))  # list type

range # range is used to generate a sequence of numbers

# ran = range(2, 20, 2)
# print(list(ran))  # convert range to list

# tuple
# tuple is a collection of items that are ordered and unchangeable
my_tuple = ('orange', 'apple', 'banana', 'mango', 'orange')
# print(type(my_tuple))  # tuple type


#  dictionary
# dictionary is a collection of key-value pairs that are unordered and changeable
person1 = {
        'name': "sayo",
        'age': 20,
        'isMarried': False,
        'hobby': 'coding'
}
# print(type(person1))
# print((person1).keys()) 
# print((person1).values())
# print((person1).items())  # get the items of the dictionary
# get the keys of the dictionary
#   # dictionary type

set # set is a collection of unique items that are unordered and changeable
my_set = {'orange', 'apple', 'banana', 'mango', 'orange'}
# print(my_set)  # set type
set()

# [], list
# () str
# (,) tuple
# {} set
# {:} dict
 
# bytes are binary data types that are immutable and ordered
# 1 and 0


# concatination
# concatination is the process of joining two or more strings together
name = 'Sayo'
last_name = 'Awolowo'
age = '20'
Hobby = 'coding'
# print('My name is '+ name + " "+ last_name + ' I am '+ age + ' years old ' + ' My hobby  is '+ Hobby  ) 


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
# dictionary are mutable, unordered, indexed, duplicates are not al    'name': 'Damilare',
    'age': 20,
    'isMarried': False
}
# print(type(person1))
# print(person1['name'])
# print(person1['age'])
# print(person1.keys())
# print(person1.values())
# print(person1.items())
lowed
person1 ={
    # keys: value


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
# +, -, /,*,%,**,//
# modulus returns the reminder %
# while floor division gives us the whole number//

# var = 20
# var1 = 17
# print(var// var1)
# Assignment operators

# = ,==, +=, -=, /= , *=, %=, **=, //=
# print(var is not  var1) 
#     print('Var is incorrect')
# else:
    
#     print('Var is 20 not 30 ')

# comparision operators
# ==, !=, >,<, >=, <=, 
# print( var <= var1)

# Logical operators
# and, or , not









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
# T_______T_______T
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



# 
# 0 - 39 -> F
# 40 - 44 -> E
# 45 - 49 -> D
# 50 - 59 -> C 
# 60 - 69 -> B
# 70 - 100 -> A
# score = int(input('Enter a score: '))
# if score >= 70 and score <= 100:
#     print("A")
# elif score >= 60 and score <= 69:
#     print("B")
# elif score >= 50 and score <= 59:
#     print("C")
# elif score >= 45 and score <= 49:
#     print("D")
# elif score >= 40 and score <= 44:
#     print("E")
# elif score >= 0  and score <= 39:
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
# # example
# my_list = ['orange', 'Apple', 'banana', 'mango']
# print('apple' in my_list)
# print('apple' not in my_list)
# print('grape' in my_list)

# Bitwise operators
# Bitwise operators are used to perform bitwise operations on integers
# & (AND), | (OR), ^ (XOR), ~ (NOT), << (left shift), >> (right shift)

# & |, ^ ~


# print('welcome to my calc app......')
# val1 = int(input('Enter a number: '))
# val2 = int(input('Enter a number: '))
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

        # Assignment
    # read up on nested if
    # build a palidrome checker using nested if



  
# print('Welcome to my cacul app.....')
# val1 = int(input('Enter a number: '))
# val2 = int(input('Ent er  a number: '))
# print('''
#     1. Addition
#     2. subtraction
#     3. Multiplication
#     0. exit
#  choice: ''')
# choose = input('Enter a choice: ')
# if choose == '1':
#     print( f'My answer is:  {val1+ val2}')
# elif choose == '2':
#     print(f'My answer is: {val1 - val2}')
# elif choose == '3':
#     print(f'My answer is: {val1 * val2}')
# elif choose == '0':
#     print('Goodbye')
# else:
#     print('Invalid choice')





    #    Python strings
student_name = 'sayoo'
student_num = 84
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
# print(student_name[3:])
# print(student_name[0:2])
# print(student_name.capitalize())
# print(student_name.upper())
# print(student_name.lower())
# sentence = '/////damilare is a python a programmmer/////'
sentence = 'damilare is a python a programmmer'
# # # num = [1,2,3,4]
# print(sentence.capitalize())
# print(sentence.replace('damilare', 'sayo'))
# # print(sentence.)
# print(sentence.count('a'))
# print(sentence.count(' a '))
# print(len(sentence))
# print(len(sentence.strip('/-')))
# # # print('I am a girl\nwhat about you?')
# print(sentence.split('/-'))
# print(sentence.strip('a'))
# print(len(sentence))
# print(len(sentence.strip('/-')))
# print(len(sentence.strip()))
# items = ['+234','8079915519']
# print(''.join(items))

# val = ['080', '79915519']
# print('' .join(val))

# names = ['dayo', 'kola']
# print('' .join(names))
# items = ['Awolowo' , 'Damilare']
# print(''.join(items))
# print(sentence.upper())
# print(sentence.endswith('programmmer'))
# print(sentence.startswith('Abimbola'))
# print(student_name.isdecimal())
# print(student_name.encode())
# print(student_name.islower())
# print(sentence.isalpha())
  
# print('1.fish\n 2. school\n 3. teacher\n 4. student\n 5. exit')
# Escape charaters 
# \ backslash n \n 
                        # python collections/array
# list, tuple, set, dictionary
# []
# ()(,){}{:} set()
# list =  Are ordered, mutable or changeable, can be indexed ,accept  duplicate value 
students = ['Dayo','Ayo','Aliyah','Bola', 'seun', 'Dayo','Damilare']  
# print(students)
# students[4] = 'Damilare'
# print(students)
# print(students[3])

# print(students[-4:-1])
# print(students[::-1])
# print(students[4])
# students[3:] = ['Abimbola', 'Abimbola', 'Sayo']
# print(students)

# students[0], students[1] = 'Abimbola', 'Abimbola'
# print(students)
# students.reverse()

# print(students)
# print(students.index('Dayo'))
# students.append('Sayo')
# print(students)
# students.extend(["sayo", "Mervellous", 'Akin'])
# students.pop(3)
# students.remove('Dayo')
# students.clear()
# students.count('Dayo')
# score = [1 , 5, 3, 10, 8]
# new_score = score.sort()
# print(new_score)
# print(students.sort('Dayo'))





# print(s)
# print(students.count('Dayo'))
# students.insert(4, 'Titi')
# print(students)
# students.append('Dammy')
# students.extend(['Dammy','John','Shola'])
# # print(students)
# students.remove('Dammy')
students.pop(1)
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
# print('How are you?\nWhat do you have for me today\nHope you are good too')
# print("I am felling flyy\b arent you?")
# print('it\'s a beautiful day today')
# print("it's a beautiful day today") 
# print("It's a beautiful day today")
# it's
# print('My name is\nyemi oseronke')
# print('My name is\tyemi oseronke')
# print('My name is\ryemi oseronke')
# print('My name iss\byemi oseronke')
# print('it\'s my ball')

# print('Ade is a boy\rYemi is a boy')

# user = input('Enter your ussd code: ')
# if user == '*312#':
#     print('Youre are welcome to my ussd App')
#     print('''
#     1. Check your balance
#     2.Buy Airtime
#     3. Buy Data
#     4. Gift data
#     5. Borrow Airtime
#     0. Exit
#  choice: ''')
#     ussd =input('Enter a choice: ')
#     if ussd == '1':
#         print('Your balance is 1000')
#     elif ussd == '2':
#         print('You have successfully bought airtime')
#     elif ussd == '3':
#         print('''
#         1. Buy 1GB for 200
#         2. Buy 2GB for 400
#         3. Buy 5GB for 1000
#         4. Buy 10GB for 2000
#         5. unlimited
#         0. exit
#     choice: ''')
#         plan = input('Enter a choice: ')
#         if plan == '1':
#             print('You have successfully bought 1GB for 200')
#         elif plan == '2':
#             print('You have successfully bought 2GB for 400')
#         elif plan == '3':
#             print('You have successfully bought 5GB for 1000')
#         elif plan == '4':
#             print('You have successfully bought 10GB for 2000')
#         elif plan == '5':
#             print('You have successfully bought unlimited data')
#         elif plan == '0':
#             print('You have exited the ussd App')
#         else: 
#             print('Invalid choice')

#     elif ussd == '4':
#         print('Data gifted')
        
    
# for loop
# for v in range(1,11):
#     print('clap')

# for i in range(5):
#     print(i)

# names = ['Dayo','Ayo','Aliyah','Bola', 'seun', 'Dayo','Damilare'] 
# for name in names:
#     print(f'{name} how are you......')


# num = int(input('Enter a number: '))
# for i in range(1,25):
#     number = num *i
#     print(f'{num} x {i} = {number}')

# score = [20, 30, 10, 2, 6 , 8]
# sum_score = sum(score)
# len_score = len(score)
# avrage_score = sum_score/len_score
# print(f'The average score is {avrage_score}') 
# print(max(score) )
# print(min(score))


#                 ASSIGNMENT
#1. Ask the admin how many student are taking the test
# 2. Register each student 
# 3. call each student one after the other to take the test
# 4. declare the final score, find the minimum score, maximum score, average score
 


# print(f'finalscore is: {score}/20')
# ma
# print(score)




tuple# tuple are ordered, immutable or unchangeable, can be indexed, accept duplicate value


# my_tuple =('Orange', 'Apple', 'Banana', 'Mango', 'Orange')
# print(my_tuple[3])
# print(my_tuple[-1])
# print(my_tuple[0:3])
# print(my_tuple[::-1])

# print(my_tuple.count('Orange')) 
# print(my_tuple.index('Banana'))




set# set are unordered, mutable or changeable, can not be indexed, accept duplicate value

# my_set = {'Orange', 'Apple', 'Banana', 'Mango', 'Orange'}
# print(my_set)
# my_set.add('Grape')
# print(my_set)

my_set= {1, 0, 5, 9, 2,}
my_set1 = {0, 3, 6, 7, 1, 2, 4}
# print(my_set.union(my_set1))
# print(my_set1.difference(my_set))
# print(my_set.intersection(my_set1))
# print(my_set1.issubset(my_set))
# my_set1.add(10)
# my_set1.remove(1)
# my_set.pop()
# my_set1.discard(2)
# my_set1.clear()
# my_set1.update(my_set)
# my_set1.symmetric_difference_update(my_set)
# print(my_set1)



# dictionary are unordered, mutable or changeable, can be indexed, accept duplicate value

car = {
    'brand': 'Tesla',
    'year': 2020,
    'model': 'Model 4',
    'color': 'Red',
    'price': '$50000',
    'drive': '4wd',
    'owner1':{
        'name': 'Sayo',
        'age': 25,
        'city': 'Lagos'

    },
    'owner2':{
        'name': 'Damilare',
        'age': 25,
        'city': 'Lagos'

    }
}
# print(car.items())
# print(car.keys())
# print(car.values())
# car.update({'band':'Venza'})
# print(car)
# print(car.get('brand')) 

# car.pop('color')

# car ['owner1'] ['name'] = 'Abimbola'
# print(car)

# for c in car.items():
#     print(c)
# for key in car.keys():
#     print(f"{key} ")  

# ques_and_ans = {
#     'question1. What is the capital of Nigeria a)Abuja b)Lagos':'a',
#     'question2. What is the capital of Nigeria a)Abuja b)Lagos':'a',
#     'question3. What is the capital of Nigeria a)Abuja b)Lagos':'a'
# }
# for que, val in ques_and_ans.items():
#     print(f"Question: {que} ") 
#     answer = input("Enter your answer: ")
#     if answer == val.lower(): 
#         print("Correct answer")
#     else:
#         print("Incorrect answer")

    
# while loop

# x = 10
# while x > 0:
#     print('How are you doing today?')
#     x -=1


# Ticket = 10
# while Ticket > 0:
#     print(f'My ticket is {Ticket}')
#     print('Welcome to my movie app')
#     age = int(input('How old are you?:  '))
#     if age < 18:
#         print('You are not eligible for the movie')
#         break
#     else: 
#         print('You are eligible for the movie')
#         Ticket -= 3
# else:
#     print('You have no more tickets')







# num = rd.randint(8100000000, 8199999999)
# num = rd.randint(1, 20)
# print(f'{num}')


# num  = 8
# guess = 0
# while guess != num:
#     guess = int(input('Guess a number between 1 and 10: '))
#     if guess == num:
        
#         print('You are in')
#     else:
#         print('Try again')
# import random as rd

# money = 8
# print(f' You are welcome to my betting app! you can start with #{money}')
# while money > 0:
#     print(f'Your balance is {money}')
#     guess = int(input(f'Enter a number from 1 to 10: '))
#     num = rd.randint(1, 10)
#     print(f'The number was {num}')
#     if guess == num:
#         print('Wow, you are in')
#         money +=1
#     else:
#         print('Try again')
#         money -=2
#     if money < 1:
#         print('Game Over! Thank you for your time')
#     else:
#         play_again = input('Would you like to play again?(yes/no): ').lower()
#         if play_again != 'yes':
#             print(f'Thank for playing with us. Your balnce is {money}')



# function

# paramitized function & non-paramitized function

# val1 = 10
# val2 = 20
# non-paramitized function
# def add():
#     print(val1 + val2)
# add()

# def sub():
#     print(val1 - val2)
# sub()

# paramitized function
# def add(val1, val2):
#     print(val1 + val2)
# add(20, 30)

# def add(val1=30, val2 = 40):
#     print(val1 + val2)
# add()

# def name():
#     name = input('Enter your name: ')
#     print(f" Hello {name}, welcome to my app")
# name()

# def call_my_name(Name):
#     print(f"Hello {Name}, welcome to my app")
# call_my_name('Sayo')


# global variables are variables that can be accessed from anywhere in the code
# local  variables are variables that can only be accessed within the function they are defined in

# name = 'Damilare'
# def greet():
#     name = 'Sayo' 
#     print(f"Hello {name}, welcome to my app") 
# greet()

# print(f'My name is {name}')

# val = 20
# val2 = 40
# def addition():
#     val = 30
#     print(val + val2)
# addition()

# def school():
#     school_name = 'Sqi college of ict'
#     print(f'Welcome to {school_name}')
# school()
# print('Welcome to my Calc app......👍')
# val1 =  int(input('Enter a number: '))
# val2 = int(input('Enter a number: '))
# def dashboard():
#     # print('Welcome to my Calc app......👍')
#     print('''
#     1. Addition
#     2. Subtraction  
#     3. Multiplication
#     4. Division
#     0. Exit
#      choice:''')
#     choice = input('Enter a choice: ')
#     if choice == '1':
#         Addition()
#     elif choice == '2':
#         Subtraction()
#     elif choice == '3':
#         Multiplication()
#     elif choice == '4':
#         Division()
#     elif choice == '0':
#         print('Goodbye! Thank you for using my app')
#         exit()
#     else:
#         print('Invalid choice')
#         dashboard()
# def Addition():
#     result = val1 + val2
#     print(f'My result is:  {result}')
#     dashboard()
# def Subtraction():
#       result = val1 - val2
#       print(f'My result is: {result}')
#       dashboard()
# def Multiplication():
#     result = val1 * val2
#     print(f'My result is: {result}')
#     dashboard()
# def Division():
#     if val1 and val2 != 0:
#          result = val1 / val2
#          print(f'My result is: {result}')
#          dashboard()
#     else:
#         print('Number can not be divide by zero')
#         dashboard()
# dashboard()



# account_balnce = 1000
# def app():
#     print('Welcome to my banking app......👍')
#     print('''
#     1. Deposite
#     2. Withdraw
#     3. Check  Balance
#     4. Buy Airtime
#     5. Transfer
#     0. Exit
#      choice:''')
#     choice = input('Enter a choice: ')
#     if choice == '1':
#         Deposite()
#     elif choice == '2':
#         Withdraw()
#     elif choice == '3':
#         Check_Balance()
#     elif choice == '4':
#         Buy_Airtime()
#     elif choice == '5':
#         Transfer()
#     elif choice == '0':
#         print('Goodbye! Thank you for using my app')
#         exit()
#     else:
#         print('Invalid choice')
#         app()
# def Deposite():
#     account_no = int(input('Enter your account number: '))
#     amount = float(input('Enter the amount to deposite: '))
#     if amount  < 0 and account_no != 10 :
#         print('Amount can not be Empty or negative or check yoy accountno')
#         app()
#     else:
#         amount += account_balnce
#         print(f'Your new balance is: {amount}')
#         app()

# def Withdraw():
#     amount = float(input('Enter the amount to withdraw: '))
#     if amount > account_balnce:
#         print( 'Insufficient balance')
#         app()
#     elif amount < 0:
#         print('Amount can not be Empty or negative')
#         app()
#     else:
#         amount = account_balnce - amount
#         print(f'Your new balance is: {amount}')
#         app()
# def Check_Balance():
#     print(f'Your current balance is: {account_balnce}')
#     app()
# def Buy_Airtime():
#     phone = input('Enter your phone number: ')
#     amount = float(input('Enter the amount to buy airtime: '))
#     if amount < 0 and len(phone) != 11:
#         print('Kindly check your phone number or amount')
#         app()
#     else:
#         print('''
#         1. self
#         2. Others
#         0 . Exit
#     choice:''')
#         plan = input('Enter a choice: ')
#         if plan == '1':
#             print(f' Airtime recharge succesfully')
#         elif plan == '2':
#             phone_number = input('Enter the phone number to recharge: ')
#             if len(phone_number) != 11:
#                 print('Invalid phone number')
#                 app()
#             else:
#                 print(f' Airtime recharge succesfully for others')
#         elif plan == '0':
#             print('Goodbye! Thank you for using my app')
#             exit()
#         else:
#             print('Invalid choice')
#             app()




# app()
 






# 

# account_balance = 300
# def display():
#     print('Welcome to my banking app......👍')
#     print('''
#     1. Deposite
#     2. Withdraw
#     3. checkbalance
#     0. exit
#  choice: ''')
#     value = input('Enter a choice: ')
#     if value == '1':
#         Deposite()
#     elif value == '2':
#         Withdraw()
#     elif value == '3':
#         checkbalance()
#     elif value == '0':
#         print('Goodbye! Thank you for using my app')
#         exit()
#     else:
#         print('Invalid choice')
#         display()
# def Deposite():
#     account_no = input('Enter your account number: ')
#     amount = float(input('Enter the amount to deposite: '))
#     if account_no != 10 and amount < 0:
#         print('Amount cannot be negative or check your account number')
#         display()
#     else:
        
     
#         account_balance += amount
#         print(f' Money added successfully')
#         print(f'Your new balance is: {account_balance}')
#         display()

# def  Withdraw():
#     account_no = input('Enter your account number: ')
#     amount = float(input('Enter the amount to withdraw: '))
#     if account_no != 10 and amount > account_balance:
#         print('Amount cannot be negative or check your account number')
#         display()
#     elif amount < 0:
#         print('Amount cannot be negative')
#         display()
#     else:
#         account_balance -= amount
#         print(f' Money withdrawn successfully')
#         print(f' Your new balance is: {account_balance}')
#         display()
# def checkbalance():
    
#     print(f'Your current balance is: {account_balance}')
#     display()





# display()




# OOP _ object oriented programming
class Car:
    def __init__(self):
        self.brand = 'Tesla'
        self. model = 'Model 3'
        self.year = 2020  
    def display(self):
        print(f'My car brand is {self.brand}, it is a model of {self.model} and was manufactured in the year {self.year}')
car = Car()
car.display()

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
        
    def bark(self):
        print(f'my dog"s nae is  {self.name} the breed is  {self.breed} and it  says Woof')
dog = Dog('Bella', 'Golden Retriever')
dog.bark()  







# class Dog:
#     def __init__(self):
#         self.name = 'Tiger'
#         self.sex = 'Male'
#         self.breed = 'Golden Retriever'
#     def animal(self):
#         print(f'My dogs\' name is  {self.name} the breed is  {self.breed} and its a {self.sex} dog')
# dog = Dog()
# dog.animal()


class Father:
    def __init__(self):
        self.name = 'Bayo'
        self.surname = 'Awosika'
        self.age = 40
        self.height = 5.8
        self.occupation = 'Engineer'
        self.tribe =  'Yoruba'
    def play(self):
        print(f'My name is {self.name} {self.surname} I am {self.age} years old. I am having an height of {self.height}, i work as a {self.occupation} and i am from {self.tribe} land. ' )
family = Father()
# family.play()

class Mother(Father):
    def __init__(self):
        super().__init__()
        self.name = 'Bola'
        self. age = 38
        self.height = 5.5
        self.occupation = 'Teacher'
        self.complextion = 'Fair'
    def display(self):
        super().play()
        print(f'I am {self.complextion} in colour')
mum = Mother()
# mum.display()
 
class Child(Father):
    def __init__(self):
        super().__init__()
        self.name = 'Tobi'
        self.age = 10
        self.height = 4.5   
        self.occupation = 'Student'
    def display(self):
        super().play()
        print(f'I am there child')
son = Child()
son.display()
    
class Calculator:
    def __init__(self):
        self.name = 'casio'
        self.color = 'black'
        
    def calculate(self):
        self.value1 = int(input('Enter a number: ')) 
        self.value2 = int(input('Enter another number: '))
        print('''
        1. Addition
        2. Subtraction
        3. Multiplication
        4. Division
        0. Exit
 choice:-''')
        response = input('Enter your choice: ')
        if response == '1':
            self.Addition()
        elif response == '2':
            self.Subtraction()
        elif response == '3':
            self.Multiplication()
        elif response == '4':
            self.Division()
        elif response == '0':
            print('Exiting....')
        else: 
            print('Invalid choice')
            self.calculate()
     
    def Addition(self):
        print(f'Answer: {self.value1 + self.value2}')
        user = input("Enter 1 to exit or press enter to continue:  ")
        if user == '1':
            pass
            
        else :
            self.calculate()

    def Division(self):
        if self.value1 and self.value2 != 0:
            print(f'Answer: {self.value1 / self.value2}')
            user = input("Enter 1 to exit or press enter to continue:  ")
            if user == '1':
                pass

    
      

    
cal = Calculator()
cal.calculate()
  









    

       






























#  scores.append(score)  # store score after each student

# # After all students finish, calculate max, min, average
# print("\n--- Summary ---")
# print(f"Highest score: {max(scores)}")
# print(f"Lowest score: {min(scores)}")
# average = sum(scores) / len(scores)
# print(f"Average score: {average:.2f}")

# print(phone['model'])
# print(phone['owner1']['name'])
# phone['model'] = 'iphone18' # this is updating
# phone['models'] = 'iphone18' # this is adding a new model
# print(phone)
# print(phone.keys())
# print(list(phone.keys())[0]) # to get the index it will be convrted to a list
# for key in phone.keys():
   #  print(key)
# print(phone.values())
# print(phone.get('models')) # this will throw none , which is better cos your code isnt meant to teerminate
# print(phone['models']) # this would terminate immdediately cos e have model and not models
# phone.update({'sold': 'True'})
# phone.pop('owner1')
# # print(phone)

# for val in phone.values():
#     print(val)
# print(phone.items())
# for key,value in phone.items():
#     print(key, value)
#     print(f'{key} => {value}')


# while looop

x = 10
# while x > 0:
#    print('how are you everbody')
#    x -=1


# num = 8
# guess = 0
# while guess != num:
#    guess = int(input('guess a number between 1 and 10 :'))
#    if guess == num:
#       print('You are in')
#    else:
#       print('Try again')
#  num = rd.randint(1,10)
# print(num)
# import random as rd
# #
# money = 30
# print(f"You're welcome  to my bettingapp! you can start with #{money}")
# while money > 0:
#    print(f'Your balance is {money}')
#    guess = int(input ('Enter a number between (1 and 10): '))
#    num =rd.randint(1,10)
#    print(f'The num was {num}')
#    if guess == num:
#       print('wow, youre in')
#       money +=1
#    else:
#       print('You are not a pro')
#       money -=2
#    if money < 0:
#       print('Game over! you can always come back')
#    else:
#       play_again =input('Would you like to play again? (yes/no): ').lower()
#       if play_again != 'yes':
         # print('Thank you for playing our game , your balance is ', {money})



# #                                    continuation on while loop
# users  = []
# slot = 6
# while slot > 0:
#     user = input('Your name: ')
#     users.append(user)
#     slot -= 1
# else:
#     print('slot exhausted')

# Ticket = 10
# while Ticket > 0:
   #  print(f' my ticket number is {Ticket}')
#     age = int(input('Enter your age: '))
#     if age < 18:
#         print('You are a Minnor!')
#         break
#     else:
#         Ticket -= 1
# else:
#     print('Ticket exhausted')

# password = 'myname'
# user_input = ''
# while user_input != password:
#     user_input = input('Enter password: ')
# else: 
#     print('Password accpeted')























