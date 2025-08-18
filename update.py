
# float# print("Hello world!")
# commenting in python
# commenting are use for debugging and documenting
'''single line  comenting'''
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


###############################################################assignmebt
  
print('Welcome to my cacul app.....')
val1 = int(input('Enter a number: '))
val2 = int(input('Ent er  a number: '))
print('''
    1. Addition
    2. subtraction
    3. Multiplication
    0. exit
 choice: ''')
choose = input('Enter a choice: ')
def add():
    if choose == '1':

     print( f'My answer is:  {val1+ val2}')
    else:
        print('Invalid choice.')
add()


def sub():
    if choose == '2':

        print(f'My answer is: {val1 - val2}')
        
    else:
        print('Invalid choice.')

sub()

def()
elif choose == '3':
    print(f'My answer is: {val1 * val2}')
()
def()
elif choose == '0':
    print('Goodbye')
()
def()
else:
    print('Invalid choice')
()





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
# students = ['Dayo','Ayo','Aliyah','Bola', 'seun', 'Dayo','Damilare']  
# print(students)
# students[4] = 'Damilare'
# print(students)
# 23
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
# print('How are you?\nWhat do you have for me today\nHope you are good too')
# print("I am felling flyy\b arent you?")
# print('it\'s a beautiful day today')
# print("it's a beautiful day today") 
# print("It's a beautiful day today")
# print('My name is\nyemi oseronke')
# print('My name is\tyemi oseronke')
# print('My name is\ryemi oseronke')
# print('My name iss\byemi oseronke')
# print('it\'s my ball')

# print('Ade is a boy\rYemi is a boy')



# user = input('Enter your ussd code: ')
# if user == '312':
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

#     elif ussd == "4":
#         print("You are about to gift data")
#         gift_number = int(input('input a number'))
#         gift = int(input('''Enter your choice-:
#                 1. 1gb
#                 2. 2gb
#                 3. 5gb
#                 4. 10gb
#                 5. ulimited
#                 6. 500mb
                         
#                     choice-: '''))
    
#         if gift== 1:
#           print("you have gifted 1gb data")
#         elif gift== 2:
#           print('you have gifted 2gb')
#         elif gift== 3:
#             print('you have  gifted 5gb')
#         elif gift== 4:
#             print('you have  gifted 10gb')
#         elif gift== 5:
#             print('you have  gifted unlimited data')
#         elif gift== 6:
#             print('you have gifted 500mb') 
#         else:
#             print('Wrong input')
    
#     elif ussd == "5":
#         print('you are about to borrow data')
#         print('you have borrowed data')

# else:
#     print('inavalid code. try again')      #    print(''' What gift data bundle will you select1. 2gb gift ''')
     
        
    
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

# test=input('How many students are taking the test?: ')
# print(f" {test} , are taking the test")
# register= input('pls register the students: ')
# print('you have successfully registered your students')
# print('call the students to come out!!!!! ')



#  looplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooploop
# Looping Through a List of Names
# students = ["Alice", "Bob", "Charlie"]
# for student in students:
#     print(f"{student} is taking the test.")



number = int(input("Enter a number from 1 to 10: "))  

for i in range(1, number + 1):  # Loops from 1 to the entered number
    print(i)




# # simple student registration system using loops:
# num_students = int(input("Enter number of students taking the test: "))
# students = []

# for i in range(num_students):  # Repeat based on user input
#     name = input(f"Enter name for student {i+1}: ")
#     students.append(name)  # Add names to the list

# print("\nRegistered students:", students)



# 5 Classwork Assignments to Master for Loops
# 💡 Solve these one by one, then share your solutions! I'll review and grade them.

# 1️⃣ Print Numbers from 1 to 10
# Write a loop that prints numbers from 1 to 10 using for.

# 2️⃣ Register 5 Students
# Ask the user for 5 student names and store them in a list using a loop.

# 3️⃣ Sum of First 10 Numbers
# Use a loop to sum numbers from 1 to 10 and print the total.

# 4️⃣ Multiplication Table (User Input)
 
# Ask for a number, then print its multiplication table (1 to 12) using for.

# 5️⃣ Find Even Numbers in a List
# Create a list of numbers and use a loop to print only the even numbers.

 

# #class work 1
# number=int(input='number frpm 1-10')
# for i in number:
#  list=ranage


# #class work 2
# register=input=('reggister of students:- i am ')
# student[]
# for i in range(register):
#    names = input(f'my name is {i+1}')
#    student.appened










# num_students = int(input("Enter number of students taking the test: "))
# students = []

# for i in range(num_students):  # Repeat based on user input
# # Great question! The for i in range(num_students) loop controls how many times the registration process runs. Here’s how it works:
# # range(num_students) generates a sequence from 0 to num_students - 1.
# # The i variable represents the current loop iteration (starting from 0).
# # Each cycle, i+1 is used for display purposes (student {i+1}), ensuring numbering starts from 1 instead of 0.
#     name = input(f"Enter name for student {i+1}: ")
#     students.append(name)  # Add names to the list








# students= input('enter the student then tell the student to come out by name')
# test_taking=input(f" {students}, should take the test")
# students =['damilare','shola','felix','john']
# if students[0] == 'damilare come out':
#     print('damilare should the test')
# elif students[1]== 'shola come out':
#     print('shola should take the test')
# elif students[2] =='felix come out':
#     print('felix should take the test')
# elif students[3]==' john come out':
#     print('john should take the test')


# #assignment
# num_students = 8

# students = {}
# for i in range(num_students):
#     name = input(f"Enter name of student {i+1}: ")
#     students[name] = None

# for student in students.keys():
#     score = float(input(f"{student}, enter your test score: "))
#     students[student] = score

# scores = list(students.values())
# min_score = min(scores)
# max_score = max(scores)
# avg_score = sum(scores) / len(scores)

# print("\nFinal Results:")
# for student, score in students.items():
#     print(f"{student}: {score}")

# print(f"\nMinimum Score: {min_score}")
# print(f"Maximum Score: {max_score}")
# print(f"Average Score: {avg_score:.2f}")














# print('What are we doing today? \n1.Sleep\n2.Pray\n3.Cook\n4.Come to school')
# choice = input("Enter a choice: ")
# if choice == '1':
#     print('You are sleeping. Dont disturb')
# elif choice == '2':
#     print('You are praying. May God bless you')


















