
# #################################################################solution1

# def dashboard():
#     print('''
#     Welcome to my Calc App! 👍

#     Select an operation:
#     1. Addition
#     2. Subtraction  
#     3. Multiplication
#     4. Division
#     0. Exit
#     ''')

#     choice = input('Enter a choice (1-4 or 0 to exit): ')

#     if choice in ['1', '2', '3', '4']:
#         global val1, val2
#         val1 = float(input('Enter the first number: '))
#         val2 = float(input('Enter the second number: '))

#     if choice == '1':
#         Addition()
#     elif choice == '2':
#         Subtraction()
#     elif choice == '3':
#         Multiplication()
#     elif choice == '4':
#         Division()
#     elif choice == '0':
#         print('Goodbye! 👋 Thank you for using the Calc App.')
#         exit()
#     else:
#         print('Invalid choice ❌')
#         dashboard()

# def Addition():
#     result = val1 + val2
#     print(f'\n✅ Result: {val1} + {val2} = {result}\n')
#     dashboard()

# def Subtraction():
#     result = val1 - val2
#     print(f'\n✅ Result: {val1} - {val2} = {result}\n')
#     dashboard()

# def Multiplication():
#     result = val1 * val2
#     print(f'\n✅ Result: {val1} * {val2} = {result}\n')
#     dashboard()

# def Division():
#     if val2 != 0:
#         result = val1 / val2
#         print(f'\n✅ Result: {val1} ÷ {val2} = {result}\n')
#     else:
#         print('\n❌ Error: Cannot divide by zero.\n')
#     dashboard()

# # Start the calculator
# dashboard()

# ##$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$end 


# ##################################################class example
# print('Welcome to my Calc app......👍')
# val1 =  int(input('Enter a number: '))
# val2 = int(input('Enter a number: '))
# def dashboard():
#     print('Welcome to my Calc app......👍')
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
# #e$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$#End


# ###############################################################SOLUTION2
# # Get numbers from user first
# def get_numbers():
#     global val1, val2
#     val1 = float(input("Enter the first number: "))
#     val2 = float(input("Enter the second number: "))

# def dashboard():
#     print('Welcome to my Calc app......👍')
#     print('''
#     1. Addition
#     2. Subtraction  
#     3. Multiplication
#     4. Division
#     0. Exit
#     ''')

#     choice = input("Enter a choice: ")

#     if choice in ['1', '2', '3', '4']:
#         get_numbers()
#         if choice == '1':
#             addition()
#         elif choice == '2':
#             subtraction()
#         elif choice == '3':
#             multiplication()
#         elif choice == '4':
#             division()
#     elif choice == '0':
#         print("Goodbye! Thank you for using my app.")
#         exit()
#     else:
#         print("Invalid choice. Try again.\n")
#         dashboard()

# def addition():
#     result = val1 + val2
#     print(f"Result: {result}\n")
#     dashboard()

# def subtraction():
#     result = val1 - val2
#     print(f"Result: {result}\n")
#     dashboard()

# def multiplication():
#     result = val1 * val2
#     print(f"Result: {result}\n")
#     dashboard()

# def division():
#     if val2 != 0:
#         result = val1 / val2
#         print(f"Result: {result}\n")
#     else:
#         print("Error: Cannot divide by zero!\n")
#     dashboard()

# # Start the program
# dashboard()
# #####EN$D




# #############################################he

# #method 1
# def dashboard():
#     global val1,val2
#     print('Welcome to my calculator app ')
#     val1=int(input('pls enter the first number: + " " '))
#     val2=int(input('pls enter the seocond number: +" " '))
#     print('pick a choice:' 
#     '1.Addition' 
#     '2.Subtraction' 
#     '3.Multiplication' 
#     '4 division' 
#     '0.Exit')
#     choice=input("Enter a choice")
#     if choice in[1,2,3,4]:
#      dashboard()
#     elif  choice=='1':
#       addition()
#     elif choice==2:
#       subtraction()
#     elif choice=='3':
#         multiplication()
#     elif choice=='4':
#         division()
#     elif choice==(0):
#         print('thank you for using my cal app')
#         exit()
#     else:
#         print("invalid choice")
#         dashboard()
# def Addition():
#    result= val1+val2
#    print(f"the answer:-{result} ")
# dashboard()

# def Subtraction():
#     result=val1-val2
#     print(f"the answer is:-{result}")
#     dashboard()

# def Multiplication():
#     result=val1*val2
#     print(f"the answer is {result}")
#     dashboard()

# def Divison():
#     result= val1/val2
#     if val2 != 0:
#      print(f"the answer is {result}")
#     else:
#         print('cannot be divisible') 
#         dashboard()
# dashboard()

# "ACCOUNT "
# ""
# " 1. Deposite
#     2. Withdraw
#     3. Check  Balance
#     4. Buy Airtime
#     5. Transfer"
# ""

############################################last worked on
account_balnce=10000
def banking_app():
    print('Welome to Dami Banking APP')
    print('''Select An Option
        1.Deposit
        2.Withdraw
     


    ''')

    option=input('pls choose an option-: ')
    ##calling function
    if option=='1':
      Deposite()
    elif option=='2':
       Withdraw()
    else:
       print('Invalid option')

def Deposite():
    global account_balnce
    account_no=input('Enter your account number:-')
    if len(account_no)!=10:
      print('Invalid Account Number')
    else:
     amount=int(input('How much do you want to deposit?'))
     if amount <=0:
        print('this deposit is not allowed')
     else:
        account_balnce+= amount
        print(f'your deposit amount is #{amount}  \nyour new balance is #{account_balnce}')
    banking_app()


def Withdraw():
   global account_balnce
   amount_withdraw=int(input('how much do you wnat to withdraw'))
   if amount_withdraw > account_balnce:
      print('AMOUNT EXCEED BALANCE')
   elif amount_withdraw <=0:
      print('invalid wiithdrawal')
   else:
      account_balnce-=amount_withdraw
      print(f'you have withdrawn #{amount_withdraw}')
      print(f'your account balance is #{account_balnce}')

   banking_app()

banking_app()



def calulator():
    global val1,val2
    
    val1=int(input('enter your value'))
    val2=int(input('enter a value'))
    print('welome to my calculator app')
    print('''pls select an option
          1.Addition
          2.Subtraction
          3.Division
          4.Multiplication  
          5.Exit   
    ''')
    option=input('choose an option')
    if option=='1':
       Addition()
    elif option=='2':
       Subtraction()
    elif option=='3':   
       Division()
    elif option==4:   
      Multiplication()

    else:
       print('invalid choice')
       calulator()
def Addition():
     global val1,val2
     print('the result is',val1+val2)
     calulator()

def Subtraction():
   global val1,val2
   result=val1-val2
   print(f"the answer is {result}")
   calulator()

def Division():
   global val1,val2
   result=val1/val2
   print(f'the answer is {result}')
   calulator()

def Multiplication():
   global val1,val2
   result=val1*val2
   print(f"the answer is {result}")
   calulator()
calulator()


   




















# account_balance = 10000

# def banking_app():
#     print('Welcome to Dami Banking App')
#     print('''Select An Option:
#           1. Deposite
#           2. Withdraw
#     ''')

#     option = input('Enter An Option: ') 
#     if option == '1':
#         Deposite()
#     elif option == '2':
#         Withdraw()
#     else:
#         print('Invalid option')
#         banking_app()

# def Deposite():
#     global account_balance

#     account_no = input('Input your account number: ').strip()
#     if len(account_no) != 10:
#         print('❌ Invalid account number (must be 10 digits)')
#     else:
#         amount = float(input('Input the amount you want to deposit: '))
#         if amount < 0:
#             print('❌ Amount cannot be negative')
#         else:
#             account_balance += amount
#             print(f'✅ Deposit successful! Your new balance is ₦{account_balance}')
    
#     banking_app()

# def Withdraw():
#     global account_balance
#     amount_withdraw = float(input('How much do you want to withdraw? '))
    
#     if amount_withdraw > account_balance:
#         print('❌ Amount is bigger than your account balance')
#     elif amount_withdraw < 0:
#         print('❌ Amount cannot be negative')
#     else:
#         account_balance -= amount_withdraw
#         print(f'✅ You have withdrawn ₦{amount_withdraw}\nYour new balance is ₦{account_balance}')
    
#     banking_app()

# # Start the app
# banking_app()






# account_balnce = 1000
# def app():
#     print('Welcome to my banking app......👍')
#     print('''
#     1. Deposite
#     2. Withdraw
#     3. Check  Balance
#     4. Buy Airtime
# #     5. Transfer
# #     0. Exit
# #      choice:''')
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
 

