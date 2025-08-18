'''✅ Here’s Why You’re Good to Go:
You've already learned and practiced:

Skill	You've Done It
class and def	✅ Yes
__init__	✅ Yes
self keyword	✅ Yes
Using input() and print()	✅ Yes
Creating objects like student = StudentPortal(...)	✅ Yes
Using .methods() on objects	✅ Yes
Abstract OOP (brain vs mouth)	✅ Yes 💪

You already know more than enough to start doing classwork the right way.'''


class Student:
     def __init__(self,name):
        self.name=name

     def greet(self):
         print(f'hello {self.name} welcome to class ')


name_input=input('Enter your name:')
student=Student(name_input)
student.greet()


name=input('hello pls enter your name')
print(f'hello {name} welcome to class') 

class mystudent:
    def __init__(self,name):
        self.name=name
    def show_info(self):
        print(f"hello {self.name} welcome to the party")
enter_name=input('pls enter your name')
MYSTUDENT=mystudent(enter_name)
MYSTUDENT.show_info()


class Calculator:
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2

    def add(self):
        print('welcome to my calculator app')
        print(f'the sum is {self.num1+self.num2}')
    def multiply(self):
        print(f'the product is {self.num1*self.num2}')

##interaction
a=int(input('enter the first nuumber'))
b=int(input('enter the second number'))
calc=Calculator(a,b)
print('welcomr to  m calculator app')
print('1.ADD')
print('2.MULTIPLY')
Choice=input('choose an option')
if Choice=='1':
 calc.add()
elif Choice=='2':
 calc.multiply()
else:
   print('invalid option')  







#lsswork tired myself

class calculator:
     def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2
     def multiply(self):
        print(f'the result is {self.num1*self.num2}')
     def add(self):
       print(f'the reault is {self.num1+self.num2}')

number1=int(input('Enter the first number: ' ))
number2=int(input('enter our second number'))
choice=input('''pls insert an option
             1.add
             2.multiply
    pls select you choice:
''')
calc=calculator(number1,number2,)
if choice=='1':
   calc.add()
elif choice=='2':
   calc.multiply()
else:
   print('invalid option')



class login:
    def __init__(self,password):
        self.__password=password
    def show_info(self):
        print('you have successuflly enrtered')

passlock=input('pls enter a password')
LoginDevice=login(passlock)

if passlock=="dami1234":
    LoginDevice.show_info()
else:
    print('invalid password')





class Login:
    def __init__(self, password):
        self.__password = password  # store password inside the object

    def login_check(self, entered_password):
        if entered_password == self.__password:
            print("✅ You have successfully entered!")
        else:
            print("❌ Invalid password.")
# Set your password
passlock = input("Set your password: ")
LoginDevice = Login(passlock)

# Try to login
entered = input("Enter your password to login: ")
LoginDevice.login_check(entered)





'''🎯 GOAL: Build a mini banking system with:
✅ Account creation (name + password)

✅ Deposit money

✅ Withdraw money

✅ Check balance

✅ Secure access (only if password is correct)

All while keeping logic inside the class, and input/print outside.



'''


class banking:
     
     def __init__(self,securepass,name):
        # self.deposit=deoosit
        # self.withdraw=withdraw
        # self.checkbalance=checkbalance
         self.__securepass=securepass
         self.name=name
         self.__balance=500

     def check_passcode(self,enterpasscode):
       if enterpasscode==self.__securepass:
           print(f'welcome to the banking app {self.name}')

     def deposite(self,amount):
         if amount>0:
            self.__balamce +=amount
            print(f'you have deposited #{amount}')
            print(f'your balance is #{self.__balance}')

     def withdraw(self,amount):
         if amount <=0:
             print('invalid withdrawal amount')
         elif amount> self.__balance:
             print('insufficient funds')
         else:
             print(f'you have successufully withdraw {amount}.your balance is {self.__balamce}')


     def check_balance(self):
         print(f'{self.name} your balance is {self.__balance} ')
          
          

    

     

     