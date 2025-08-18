import mysql.connector as sql
import random as rd
class DasaBank:
        def __init__(self):
                self.bank_name='Dasa Bank'
                self.branch_name='sqi Branch'
                self.connect=sql.connect(
                host='localhost',
                user='root',
                password='',
                database=''
            )
                self.data=self.connect.cursor()

            #     self.data.execute('''CREATE DATABASE IF NOT EXISTS DASA_BANK
            # ''')
            #     self.connect.commit()
            #     print('the database has been created')
            #     self.connect.close()

                self.connect=sql.connect(
                host='localhost',
                user='root',
                password='',
                database='DASA_BANK'
                    
            )
                self.data=self.connect.cursor()
                # self.data.execute(''' CREATE TABLE IF NOT EXISTS Registration
                # (id INT AUTO_INCREMENT PRIMARY KEY,
                # fullname VARCHAR(100),
                # username VARCHAR(50),
                # email VARCHAR(50),
                # phone_number VARCHAr(50),
                # password VARCHAR(50),
                # Pin VARCHAR(50),
                # account_number VARCHAR(20),
                # account_balance FLOAT
                
                # )''')
                # self.connect.commit()
                # print('table created')
        def Sign_Up(self):
                print('welcome to Dasa Bank!!!!! \n  YOU MAY PROCEED TO CONTINUE THE REGISTRATION')
                fullname=input('Enter your Fullname:')
                username=input('Enter your Username: ')
                email=input('Enter your electonic mail:')
                phone_number=input('Enter your phone number:')
                password=input('Enter your password:')
                pin=input('Enter your pin:')

                account_number= int(rd.randint(2000000000,2999999999))
                account_balance=0.0

                query=(''' INSERT INTO Registration(fullname,username,email,phone_number,password,pin,  account_number,account_balance) VALUES(%s,%s,%s,%s,%s,%s,%s,%s)''')
                Values=(fullname,username,email,phone_number,password,pin,account_number,account_balance)
                self.data.execute(query,Values)
                self.connect.commit()
                print(f'CONGRATULATIONS {fullname} you have created your account as {self.bank_name} at {self.branch_name}')
                print(f'your Account number is {account_number} /n Balance is {account_balance:.2f}')



        def View_info(self):
            print('Do you want to view?')
            self.choices=input('yes or no: ')
            if self.choices=='no':
                print('thank you for choosing dasa')
                Sign_Up()
            elif self.choices=='yes':
                print('proceed')
            else:
                print('invalid option \n try again!!!!')

            print("-"*60)
            self.data.execute('SELECT * FROM Registration')
            users=self.data.fetchall()
            for user in users:
                print(f'Id: {user[0]} |   fullname:{user[1]} | Account number{user[7]} Account Balance{user[8]}  ')
            
            




                