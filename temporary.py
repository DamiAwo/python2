# my_list=['orange','mango','kolanut']
# print(my_list)


# ran=range(1,10)
# print(list(ran))


# ##wrong
# man=[1,10]
# ran1=range(man)
# print(ran1)

##correct
# man = [1, 10]
# ran1 = range(man[0], man[1])  # ✅ Access values inside the list
# print(list(ran1))



person1 ={
   # keys: value
   'name': 'Damilare',
   'age': 20,
   'isMarried': False
}
print(type(person1))
print(person1['name'])
print(person1['age'])
print(person1.keys())
print(person1.values())
print(person1.items())























































# Ask the user to enter a number. Then use a loop to print all even numbers from 1 to that number.
# Example:
# If the user enters 12, your program should print 2, 4, 6, 8, 10, 12
# even=input('please enter a number: ').lower()

# Ask the user to enter a number. Then use a loop to:
# ✅ Find all even numbers from 1 to that number

# ✅ Add them all together
# ✅ Finally, print the total sum
#method1


#  final ###############################method1
# user=int(input('pls enter your desired number:- '))
# even_numbers=[]
# for loop in range(1,user+1):
#    if loop % 2==0:
#       even_numbers.append(loop)
# # print(even_numbers)
# total=sum(even_numbers)
# # print(total)
# print(f"the even numbers include:{even_numbers}")
# print(f'the sum is {total}')


#method2
# user=int(input('pls enter the desired number'))
# total=0
# for loop in range(1,user+1):
#   if loop %2==0:
#    print(loop)
#    total=total+loop
# print(total)
# print(f'the sum of the {total}')


# Classwork 7: Even and Odd Numbers Separator
# Write a Python program that:
# Asks the user to enter any number (e.g., 10 means 1-10).
# Uses a for loop to go through numbers from 1 to the entered number.
# Separates even numbers and odd numbers into two lists.
# Prints both lists at the end.

# user=int(input('pls enter your desired number:- '))
# even=[]
# odd=[]
# for loop in range(1,user+1):
#   if loop %2==0:
#     even.append(loop)
#   elif loop %2!=0:
#     odd.append(loop)
# print(f"the odd numbers are: {odd}")
# print(f"the evn numbers are {even}")
  



## Ask the user to enter a number.
## Then:
## Print all the odd numbers from 1 to that number
## Count how many odd numbers were found
### At the end, print the total coun
# user=int(input('pls enter your desired number:-'))
# odd=[]
# for loop in range(1,user+1):
#   if loop %2 != 0:
#     odd.append(loop)
# print(odd)

    # total=sum(odd)
# print('the total sum is {total}')

###or
# user=int(input('pls enter your desired number:- '))
# for loop in range(1,user+1):
#   if loop %2 !=0:
#    odd+=loop


# print(f"rhe total sum is {odd}")



# def get_number():
#    print('Welcome to my calulator APP')
#    global val1,val2
#    val1=float(input('Enter the number:- '))
#    val2=float(input('Enter the number:- '))/


# def dashboard():
#   global val1,val2
#   print('Welcome to my calulator app')
#   val1=float(input('enter value '))
#   val2=float(input('enter value '))
#   print('select a choice')
#   print('''
#        1.Additon
#        2.Subtraction
#        3.Multiplication
#        4.Division     ''')
#   choice=input('entwr a choice')
#   if choice=='1':
#      Addition()
#   elif choice=='2':
#      Subtraction()
#   elif choice=='3':
#      Multiplication()
#   elif choice =='4':
#      Division()
#   else:
#      print('invalid')
#      dashboard()

# def Addition():
#    result=val1+val2
#    print(f"the answer is {result}")
#    dashboard()    

# def Subtraction():
#    result=val1-val2
#    print(f"the answer is {result}")
#    dashboard()    
# def Multiplication():
#    result=val1*val2
#    print(f"the answer is {result}")
#    dashboard()    

# def Division():
#     result=val1/val2
#     if val2!=0:
#        print(f"the answer is {result}")
#     else:
#        print("nooooo")
#        dashboard()

# dashboard()
# list=[ora]



















# user=int(input('Pls enter a number:-'))
# for loop in range(1,user+1):
#  if loop %2==0:
#   print(f'the numbers are {loop}')
#   print(loop)




# Ask the user to enter a number. Then use a loop to:
# ✅ Find all even numbers from 1 to that number

# ✅ Add them all together
# ✅ Finally, print the total sum
#method1




#method2
# user=int(input('pls enter a number:-'))
# total=0

# for loop in range(1,user+1):
#    if loop %2==0:

#     total=total+loop
# print(f'the total sum of the even is, {total}')





# number = int(input("Please enter a number: "))
# total = 0

# for i in range(1, number + 1):
#     if i % 2 == 0:
#         total = total + i

# print("The total sum of even numbers is:", total)
# print(f'the total sum of the even number is,{total}')


# number = int(input("Please enter a number: "))

# even_numbers = []

# for i in range(1, number + 1):
#     if i % 2 == 0:
#         even_numbers.append(i)

# total = sum(even_numbers)

# print("Even numbers:", even_numbers)
# print("The total sum of even numbers is:", total)


# # user = int(input("ENTER A NUMBER: "))
# # even_numbers = []

# # for i in range(1, user + 1):
# #     if i % 2 == 0:
# #         even_numbers.append(i)

# # total = sum(even_numbers)

# # print(f"Even numbers from 1 to {user}: {even_numbers}")
# # print(f"The total sum of even numbers is: {total}")



# ####$#wrong
# user= int(input('ENTER A NUMBER hmmmmmmm:- '))
# total=[]
# for loop in range(1,user+1):
#   if loop %2==0:
#    print(loop)
#    total.append(loop)
      
#    total_1=sum(total)
# # print(total_1)
# print(f'the sum is :{total_1}')


# user=int(input('ENTER A NUMBER'))
# even_number=[]
# for loop in range(1,user+1):
#  if loop %2==0:
#     even_numbers.append(loop)
# sum_even=sum(even_numbers)
# print(f'the even numbers include {even_numbers}')
# print(f'the total is {sum_even}')


