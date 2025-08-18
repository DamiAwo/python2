# def Bank_App():
#     global account_balance
#     account_balance=10000
#     print('Welcome to my bankapp')
#     print(''' pls msect an Option:
#           1.Send Money
#           2.Buy Data
#           3.Exit''')
#     choice=input('pls select an option:- ') 
#     if choice=='1':
#         Send_Money()
#     elif choice=='2':
#         Buy_Data()
#     elif choice=='3':
#         Exit()
#     else:
#         print('Invalid Option\ntry again')
# def Send_Money():
#     acount_number=input('input your account no')
#     if len(acount_number)!=10:
#         print('invalid account no')
#     else:
#         print('''select your bank
#          1.Acess Bank
#          2.UBA Bank
         
#               ''')
#         choice=input('pls select the bank')
#         if choice=='1':
#             Access_Bank()
#         elif choice=='2':
#             UBA_Bank()
#         else:
#             print('invalid input')
# def Access_Bank():
#         print('you have used access bank')

# def UBA_Bank():
#         print('you have used uba bank ')
#         Send_Money()

# def Buy_Data():
#      phone_number=input('pls insert the phone number')
#      if len(phone_number)!=11:
#         print('invalid phone no')
#      else:
#           print('''which  provider?
#                 1.Airtel
#                 2.Mtn
#                 3.Glo''')
#           provider=input('Select An Option')
#           if provider=='1':
#                Airtel()

#           elif provider=='2':
#                Mtn()
#           elif provider=='3':
#                Glo()
# def Airtel():
#    print('You have Selected Airtel')
#    print('''select an option
#                      1.500mb for 1000
#                      2.2gb for 3000
            
#            ''')    
#    Airtel_data=input('pls input a choice:- ')
#    if Airtel_data=='1':
#        mb()
#    elif Airtel_data=='2':
#         gb()
#    else:
#         print('invalid choice')
# def mb():
#      global account_balance
#      amount=1000
#      account_balance-=amount
#      print(f'you have succefully bought 500mb')
#      print(f'your acccount balance is {account_balance}')
#      Bank_App()
# def gb():
#      global account_balance
#      amount=3000
#      account_balance-=amount
#      print(f'you have succefully bought 1gb')
#      print(f'your acccount balance is {account_balance}')
#      Bank_App()

# def Mtn():
#    print('You have Selected Mtn')
#    print('''select an option
#                      1.500mb for 1000
#                      2.2gb for 3000
            
#            ''')    
#    Mtn_data=input('pls input a choice:- ')
#    if Mtn_data=='1':
#        mb1()
#    elif Mtn_data=='2':
#         gb1()
#    else:
#         print('invalid choice')
# def mb1():
#      global account_balance
#      amount=1000
#      account_balance-=amount
#      print(f'you have succefully bought 500mb')
#      print(f'your acccount balance is {account_balance}')
#      Bank_App()
# def gb1():
#      global account_balance
#      amount=3000
#      account_balance-=amount
#      print(f'you have succefully bought 1gb')
#      print(f'your acccount balance is {account_balance}')
#      Bank_App()




# def Glo():
#    print('You have Selected Glo')
#    print('''select an option
#                      1.500mb for 1000
#                      2.2gb for 3000
            
#            ''')    
#    Glo_data=input('pls input a choice:- ')
#    if Glo_data=='1':
#        mb2()
#    elif Glo_data=='2':
#         gb2()
#    else:
#         print('invalid choice')
# def mb2():
#      global account_balance
#      amount=1000
#      account_balance-=amount
#      print(f'you have succefully bought 500mb')
#      print(f'your acccount balance is {account_balance}')
#      Bank_App()
# def gb2():
#      global account_balance
#      amount=3000
#      account_balance-=amount
#      print(f'you have succefully bought 1gb')
#      print(f'your acccount balance is {account_balance}')
#      Bank_App()
# Bank_App()



     
     



    
# def claculator_tip():
#    print('Welcome to my tip Calculator')
#    bill=int(input('What is the total bill $'))
#    tip_percentage=0
#    percentage=tip_percentage/bill 
#    total_tip=percentage*100
#    total_bill=bill+total_tip

#    tip_percentage=int(input('what percentage tip would you like to give 10.12 or 15'))
#    people=int(input('how many people do you want the bill to split between'))
#    bill_per_person=total_bill/people
#    print(f"{people} are to pay {bill_per_person} each")
# claculator_tip()

import radom as rd
friends=['alex','tolu','john','tobi','sultan']
random_index= rd.randint(0,4)