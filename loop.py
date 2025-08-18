#  looplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooplooploop

# for number in range(3):
#  print('ATTEMPT',number)
#   print('ATTEMPT',number+1)



#while loop
# x=10
# while x>10:
#   print('wahala is plenty')


# ticket=10
# while ticket>0:
#    print(f"My ticket is {ticket}")
#    print('welcome to my movie app')
#    age=int(input('hoe old are you?: '))
#    if age <18:
#       print('you are not eligbible for the movie')
#       break
#    else:
#       print('you are eligible for the movie')
#       ticket-=3
# else:print("you have no more tickets")



# for i in range(5):
#    print('hello dami')
# for i in range(1,11):
#     print(i)

# rite a loop that prints only the even numbers between 1 and 20

# for i in range(1,21):
#   if i % 2==0:
#     print(i)


# Ask the user to enter a number. Then use a loop to print all even numbers from 1 to that number.
# Example:
# If the user enters 12, your program should print 2, 4, 6, 8, 10, 12
# even=input('please enter a number: ').lower()
# for i in range(1,13):
#   if i %2==0:
#     print(i)
  



# Ask the user to enter a number. Then use a loop to print all even numbers from 1 to that number.
# #wrong classwork
# even=input('please enter a number: ').lower
# for i in range(1,30+1):
#   if i %2==0 and i <=30:
#     print(i)

# #### correction
# even = int(input("Please enter a number: "))  # Convert input to a number
# for i in range(1, even + 1):  # Go from 1 to the entered number
#     if i % 2 == 0:  # Check if even
#      print(i)
######################################################################################################
      

# Ask the user to enter a number. Then use a loop to:
# ✅ Find all even numbers from 1 to that number

# ✅ Add them all together
# ✅ Finally, print the total sum
# $$$$wrong
# even=input('pls enter a number:- ')

# for i in range(even+1):
#   if i % 2==0:
#    total_sum=sum(i)
#    print(f'the total is {total_sum}')

# ############

# ######correction
# even=int(input('Enter a number: '))
# total=0
# for i in range(1,even + 1):
#   if i % 2==0:
#    print(i)
#    total=total+i
#    print(total)

# even = int(input('Please enter a number: '))
# total_sum = 0

# for i in range(1, even + 1):
#     if i % 2 == 0:
#         total_sum += i

# print(f'The total is {total_sum}')



# Classwork 7: Even and Odd Numbers Separator
# Write a Python program that:
# Asks the user to enter any number (e.g., 10 means 1-10).
# Uses a for loop to go through numbers from 1 to the entered number.
# Separates even numbers and odd numbers into two lists.
# Prints both lists at the end.

# number=int(input('enter the nnumber:- '))
# even=[]
# odd=[]
# for i in range(1,number+1):
#    if i %2==0:
#     even.append(i)
#     print(i)
#    elif i %2 !=0:
#       odd.append(i)
#       print(i)







# ########$$$$$$wrong
# num=input('Enter Any number')
# even=[]
# odd=[]
# for i in range(1,num +1):
#    if i %2==0:
#     print(i)
    
#    elif i %2!=0:
#       print(i)

# num = int(input('Enter any number: '))  # Convert input to an integer
# even = []
# odd = []

# for i in range(1, num + 1):
#     if i % 2 == 0:
#         even.append(i)  # Add even number to the list
#     else:
#         odd.append(i)   # Add odd number to the list

# print("Even numbers:", even)
# print("Odd numbers:", odd)
      



## Ask the user to enter a number.
## Then:
## Print all the odd numbers from 1 to that number
## Count how many odd numbers were found
### At the end, print the total coun

######wrong but close
# number=int(input('Enter a number:- '))
# Oddnumber=0
# count=[]
# for i in range(1,number+1):
#    if i %2!=0:
#      Oddnumber=i
#      count.append(i)
#      print(f'odd numbers are: {count}')

#####correction
#      number = int(input('Enter a number:- '))
# odd_count = 0

# for i in range(1, number + 1):
#     if i % 2 != 0:
#         print(i)
#         odd_count += 1

# print(f'There are {odd_count} odd numbers from 1 to {number}')


# Print all numbers between 1 and that number that are divisible by 3
# Count how many of them there are
# Add them all together
# At the end, print:
# The total count
# The total sum

# divisible=int(input('Enter the number: '))
# sum_three=0
# for i in range(1,divisible+1):
#    if i % 3==0:


      


# number = int(input("Enter a number: "))
# count = 0
# total = 0

# for i in range(1, number + 1):
#     if i % 3 == 0:
#         print(i)
#         count += 1
#         total += i

# print(f"There are {count} numbers divisible by 3")
# print(f"Their total sum is {total}")
   


# Ask the user to enter a number.
# From 1 up to that number, check which numbers are divisible by 5.
# For each number that divides by 5, do three things:
# ✅ Print the number
# 🧮 Add it to a running total
# 🔢 Count how many such numbers you’ve found
# At the end, print:

# number=int(input('Pls Enter the Numeber:- '))
# sum=0
# running=[]
# count=0
# for i in range(1,number+1):
#    if i % 5==0:
#     print(i)
#     running.append(i)
#     print(running)
#     sum+=i
#     print(f'the sum is {sum}')
#     count=i
#     print('count')


#####corrrect
number = int(input('Pls Enter the Number: '))
total = 0
count = 0

for i in range(1, number + 1):
    if i % 5 == 0:
        print(i)
        total += i
        count += 1

print(f"There are {count} numbers divisible by 5")
print(f"Their total sum is {total}")



###############################################################################
# Ask the user to enter a number
# From 1 up to that number:
# If a number is divisible by 3, print Fizz
# If a number is divisible by 5, print Buzz
# If a number is divisible by both 3 and 5, print FizzBuzz
# Otherwise, just print the number itself


# number=int(input('Pls Enter a Number:- '))
# for i in range(1,number+1):
#     if i %3==0:
#       print('Fizz')
#       print(f"the number is {'fizz'}")  
#     elif i %5==0:
#       print('Buzz')
#     elif i %3==0 and i%5==0:
#        print('FizzBuzz')
#     else:
#        print(f'the number that are not divisible are{i}')
       

############################################$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# number = int(input('Pls Enter a Number: '))

# for i in range(1, number + 1):
#     if i % 3 == 0 and i % 5 == 0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)



import random as rd
# 

##
password=int(input('Enter a PASSWORD:'))
num_password=rd._inst(1,11)
if password==num_password:
    print('you are successful')
else: 
 print('try again')
    
# ###










Looping Through a List of Names
for student in students:
    print(f"{student} is taking the test.")
############################################CORRECTION

student=["Alice","Bibi","Charpe"]
for repeat in student:
    print(f"{repeat} is taking the test")


simple student registration system using loops:
num_students = int(input("Enter number of students taking the test: "))
students = []

for i in range(num_students):  # Repeat based on user input
    name = input(f"Enter name for student {i+1}: ")
    students.append(name)  # Add names to the list

print("\nRegistered students:", students)