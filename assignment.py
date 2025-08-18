# ###
# #  " 1. Deposite
# # #     2. Withdraw
# # #     3. Check  Balance
# # #     4. Buy Airtime
# # #     5. Transfer"

account_balance=10000
def Bank_App():
    print('Welcome to Dami Bank APP')
    print('''Select an Option
        1.Deposit
        2.Withdraw
        3.Check Balance
        4.Buy Data
        5.Buy Airtime
        6.Transfer
        7.Exit
   ''')
    option=input('ENTER YOUR OPTION:- ')
    # calling funtion
    if option=='1':
      Deposit()

    elif option=='2':
       Withdraw()

    elif option=='3':
      Check_Balance()

    elif option=='4':
       Buy_Data()
    
    elif option=='5':
       Buy_Airtime()

    elif option=='6':
       Transfer()
    
    elif option=='7':
        Exit()
    else:
       print('Invalid Option \ntry AGAIN!!!!!!')

def Deposit():
    global account_balance
    account_no=input('pls input the accout no').strip()
    if len(account_no)!=10:
     print('Invalid ACCOUNT NO')
    else:
     amount=int(input('how much do you want to deposit'))
     if amount <= 0:
       print('Amount cannot be deposited')
     else:
      account_balance+=amount
      print(f'you have deposited #{amount}')
      print(f'you have current account balance is #{account_balance}')
    Bank_App()

def Withdraw():
    global account_balance
    amount_withdraw=int(input('How much do you want to withdraw'))
    if amount_withdraw > account_balance and amount_withdraw<0:
       print('Amount exceeds balance')
    else:
     account_balance-=amount_withdraw
     print(f'You have withdrawn #{amount_withdraw}')
     print(f'your balance is #{account_balance}')
    Bank_App()


def Check_Balance():
    global account_balance
    amount_check=input('To check your account no typen "check" ').lower().strip()
    if amount_check=='check':
       print(f"your account balance is #{account_balance}")
    else:
       print('pls type check')
    Bank_App()

def Buy_Data():
   global account_balance
   data_number=input('input the number:- ' )
   if len(data_number)!=11:
      print('invalid number')
   else:
      provider=input('''Select provider:
            1.Airtel
            2.Mtn
            3.Glo 
            4.Exit ''')
        #calling function
      if provider=="1":
         Airtel()
      elif provider=='2':
         Mtn()
      elif provider=='3':
         Glo()
      elif provider=='4':
         Exit()
      else:
         print('invalid input')
         Bank_App()
def Airtel(): 
   print('you have selected Airtel \nyou have bought data')
         

def Mtn():
  print('you have slected Mtn \nyou have bought data')
         

      
def Glo():
 print('you have selected \nyou have bought data')
         

def Exit():
 print('You have Exited Data_Buy')
 Bank_App()

#  print('''Buy Data:-
#        1.data_one: 1000 for 500mb
#        2. data_two: 1500 for 1gb
       
#     ''')
#  Data_buy=input('Select your choice')
#     ###calling function
  
  
#  if Data_buy=='1':
#      data_cost=1000 
#      data_plan='500mb'
#      data_one()

#  elif Data_buy=='2':
#     data_cost=2000
#     data_plan='1gb'
#     data_two()

#  else:
#     print('Invalid Option')
#     Bank_App()
    
# def data_one():
#     print('you have choosen 500mb')
    
#     data_cost=input('cost is #1000 \nEnter amouunt:-# ')
    
#     if  data_cost==1000:
#      account_balance-=data_cost
#      print(f"you have bought 500mb for {data_cost}")
#      print(f'youe account balance is {account_balance}')
#      Bank_App()
  
# Bank_App()
   
def Buy_Airtime():
   global account_balance
   airtime_number=input('input the number:- ' )
   if len(airtime_number)!=11:
      print('invalid number')
   else:
     airtime_amount=int(input('Airtime Amount:- '))
     if airtime_amount > account_balance and airtime_amount<=0:
      print('invalid amount ')
     else:
      account_balance-=airtime_amount
      print(f"{airtime_number} have been credited with #{airtime_amount}")
      print(f'YOUR balance is #{account_balance}')
   Bank_App()

def Transfer():
    global account_balance
    transfer_account=input('insert the account no youu would like to transfer too')
    if len(transfer_account)==10:
        transfer_amount=int(input('How much would you like to Transfer'))
        if transfer_amount > account_balance or transfer_amount <0:
           print('Invalid Option check your balance')
        else:
           account_balance-=transfer_amount
           print(f"you have transfered {transfer_amount} to {transfer_account}")
           print(f"your balance is{account_balance}")
       
    else:
      print('Invalid Option')
    Bank_App()
Bank_App()
   
       

# CountOfThingsToDo=8
# ###to do list
# def Damilare_to_do_list():
# #   to_do=input('my to do list \n Enter  "start":- ').lower()
# #   if to_do=='start':
#     print('''Things to do today!!!!
#            1.Sleep
#            2.Wake Up
#            3.Bath 
#            4.Brush
#            5.Eat
#            6.Work Python
#            7.Work Extra on Python
#            8.Sleep Again
#      ''')
# #   

     
#     task=input('enter the task you have today')

#     if task=='1':
#       Sleep()


#     elif task=='2':
#        Wake_Up()

#     elif task=='3':
#        Bath()
      
#     elif task=='4':
#          Brush()

#     elif task=='5':
#          Eat()

#     elif task=='6':
#         Work_Python()

#     elif task=='7':
#          Work_Extra_on_python()

#     elif task=='8':
#          sleep_again()

# def Sleep():
#    global CountOfThingsToDo
#    confirmation=input('have you slept:-')
#    if confirmation=="yes":
#       print('confirmed')
#       CountOfThingsToDo-=1
#       print(f"{CountOfThingsToDo} of things to do")

#    elif confirmation=="No":
#        print('Failed')
#    else:
#       print('Invalid Option')
#    Damilare_to_do_list()

# def Wake_Up():
#    global CountOfThingsToDo
    
#    confirmation=input('Have you woken up:-')
#    if confirmation=='yes':
#       print('confirmed')
#       CountOfThingsToDo-=1
#       print(f"{CountOfThingsToDo} of things to do")

#    elif confirmation=="No":
#        print('Failed')
#    else:
#       print('Invalid Option')
#    Damilare_to_do_list()
       


# def Bath():
#    global CountOfThingsToDo
    
#    confirmation=input('Have you Bath:-')
#    if confirmation=='yes':
#       print('confirmed')
#       CountOfThingsToDo-=1
#       print(f"{CountOfThingsToDo} of things to do")

#    elif confirmation=="No":
#        print('Failed')
#    else:
#       print('Invalid Option')
#    Damilare_to_do_list()


   
# def Brush():
#    global CountOfThingsToDo
    
#    confirmation=input('Have you brushed:-')
#    if confirmation=='yes':
#       print('confirmed')
#       CountOfThingsToDo-=1
#       print(f"{CountOfThingsToDo} of things to do")

#    elif confirmation=="No":
#        print('Failed')
#    else:
#       print('Invalid Option')
#    Damilare_to_do_list()




# def Eat():
#    global CountOfThingsToDo
    
#    confirmation=input('Have you eaten:-')
#    if confirmation=='yes':
#       print('confirmed')
#       CountOfThingsToDo-=1
#       print(f"{CountOfThingsToDo} of things to do")

#    elif confirmation=="No":
#        print('Failed')
#    else:
#       print('Invalid Option')
#    Damilare_to_do_list()
    


# def Work_Python():
#    global CountOfThingsToDo
    
#    confirmation=input('Have you woked on python:-')
#    if confirmation=='yes':
#       print('confirmed')
#       CountOfThingsToDo-=1
#       print(f"{CountOfThingsToDo} of things to do")

#    elif confirmation=="No":
#        print('Failed')
#    else:
#       print('Invalid Option')
#    Damilare_to_do_list()



# def Work_Extra_on_python():
#    global CountOfThingsToDo
    
#    confirmation=input('Have you worked harder on python:-')
#    if confirmation=='yes':
#       print('confirmed')
#       CountOfThingsToDo-=1
#       print(f"{CountOfThingsToDo} of things to do")

#    elif confirmation=="No":
#        print('Failed')
#    else:
#       print('Invalid Option')
#    Damilare_to_do_list()


# def sleep_again():
#    global CountOfThingsToDo
    
#    confirmation=input('it is time to sleep Again-')
#    if confirmation=='yes':
#       print('confirmed')
#       CountOfThingsToDo-=1
#       print(f"{CountOfThingsToDo} of things to do")
#       print('you have completed all your task Congratulationa')

#    elif confirmation=="No":
#        print('Failed')
#    else:
#       print('Invalid Option')
#    Damilare_to_do_list()
# Damilare_to_do_list()
       
       
       
# balance=10000     
# def ussd ():
#    input('Welcome to Dami ussd APP')
#    print(''' Select An Option:-
#          1.Buy Data
#          2.Borrow Airtime
#          3.Gift Data
#          4.Buy Data
      
   
#     ''')
#    option=input('SELECT AN OPTION')
#    if option=='1':
#       Buy_Data()

     
#    elif option=='2':
#       Borrow_Airtime()

#    elif option=='3':
#        Gift_Data()

#    elif option=='4':
#      Buy_Data()
   
# def Buy_Data():
#    print('you have bought data')
#    ussd()

# def Borrow_Airtime():
#    print('you have borrowed Airtime')
#    ussd()

# def Gift_Data():
#    print("you have gifted data")
#    ussd()
# def Buy_Data():
#    print('you have bought data')
#    ussd()
# ussd()











DIFFRENCE BETWWEN DELETE AND TRUNCATE


   
   




        
      

       