import mysql.connector as sql
#official MySQL driver
import random as rd
# import

##myql.connector methods fetchone,fethall,execute..etc
class BankApp:                              ###blueprint for obj


    def __init__(self):                     ##Constructor runs auto..
        self.connection=sql.connect(
            host='localhost',                   ##instance variable
            user='root',                         ##attributes
            password='',
            # database=''        
        )



        # self.cursor=self.connection.cursor()
        # self.cursor.execute(''' CREATE DATABASE IF NOT EXISTS SAFERCLICK''')
        # print('database has been created')
        # self.connection.commit()
        # self.connection.close()
        
    

        self.connection=sql.connect(
            host='localhost',
            user='root',
            password='',
            database='SAFERCLICK'
        )
        self.cursor=self.connection.cursor()
    #     self.create_users_table()
        self.bank_name='SaferClick Bank'
        self.branch='Osogbo'





    # def create_users_table(self): 
    #     self.cursor.execute('''
    #     CREATE TABLE IF NOT EXISTS users(
    #     id INT AUTO_INCREMENT PRIMARY KEY,
    #     fullname VARCHAR(100),
    #     username VARCHAR(40),
    #     email VARCHAR(100) UNIQUE,
    #     Phone  VARCHAR(30),
    #     Password VARCHAR(100),
    #     Pin INT,
    #     account_number VARCHAR(20),
    #     balance FLOAT DEFAULT 0.0
        
    #     )

    #     ''')
    #     self.connection.commit()
    #     print('users table is ready')
# app=BankApp()






    def sign_up(self):

        print('WELCOME TO SAFERCLCIK BANK THE FINNANCE GATEWAY \n PROCEED TO REGISTER')
        print('SIGN IN------\n')
        fullname=input('Enter your fullname: \n')
        username=input('Enter your username:  \n ')
        email=input('Enter your email: \n')
        phone=input('Enter your Phone: \n')
        password=input('Enter your password \n')
        pin=input('choose a 4-digit PIN: \n')
        account_number=str(rd.randint(2000000000,2999999999))
        query='''INSERT INTO users (fullname,username,email,phone,password,pin,account_number,balance) VALUES(%s,%s,%s,%s,%s,%s,%s,%s)'''
        values=(fullname,username,email,phone,password,pin,account_number,0.0)
        try:
            self.cursor.execute(query,values)
            self.connection.commit()
            print(f'your registration is complete {username} \n..YOUR ACCOUNT NO IS {account_number}')
        except sql.Error as err:
            print('Error:',err)


    def login(self):
        print('\n LOGIN TO SAFERCLIQ BANK')
        email=input('Enter your email: \n')
        password=input('Enter your password')
        query='''SELECT * FROM users WHERE email=%s AND password=%s'''
        values=(email,password)
        self.cursor.execute(query,values)
        user=self.cursor.fetchone() 

        if user:
            print(f'WELCOME BACK,{user[2]}')
            print(f'your account number: {user[7]}')
            print(f'current balance: #{user[8]:.2f}')
            self.logged_in_user=user
            self.main_menu(user)
        else:
            print('invalid email or password')


    def create_transactions_table(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT NOT NULL,
            tx_type VARCHAR(30) NOT NULL,
            amount DECIMAL(12,2) NOT NULL,
            balance_before DECIMAL(12,2) NOT NULL,
            balance_after DECIMAL(12,2) NOT NULL,
            reference VARCHAR(32) NOT NULL,
            meta TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
        self.connection.commit()
    print('transactions table is ready')
# app = BankApp()
# app.create_transactions_table()
    def make_ref(self):
        return str(rd.randint(1000000000, 9999999999))

    def log_transaction(self, user_id, tx_type, amount, balance_before, balance_after, reference, meta):
        query = """
        INSERT INTO transactions (user_id, tx_type, amount, balance_before, balance_after, reference, meta)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        values = (user_id, tx_type, amount, balance_before, balance_after, reference, meta)
        self.cursor.execute(query, values)
        self.connection.commit()


























    def start(self):
            print(f"\nWELCOME TO {self.bank_name.upper()} ({self.branch})")
            print('--' * 30)
    
            while True:
                print('''
                1. Sign Up
                2. Log In
                3. Exit
                ''')
                choice = input("Select an option (1-3): ")

                if choice == '1':
                    self.sign_up()
                elif choice == '2':
                    self.login()
                elif choice == '3':
                    print("Thank you for using SaferCliq Bank.")
                    break
                else:
                    print("Invalid option. Please try again.")

    def main_menu(self,user):
        print('WELCOME TO DASA BANK')
        print(f'Welcome,{user[2]} | ACCOUNT: {user[7]} | #{user[8]:,.2f}')
        print('--'*30)
        print('Select an option')
        print('''
        1.Deposit
        2.Withdraw
        3. Buy Airtime
        4. Buy Data
        5. Transfer to Other Banks
        6. Pay Electricity Bill
        7. Pay DSTV Subscription
        8. Betting
        9. Show Balance
        10. Logout
        11.Transaction History
            ''')
        
        choice=input('select an option from 1-11: \n')
        if choice=='1':
            self.deposit(user)
        elif choice=='2':
            self.withdraw(user)
        elif choice=='3':
            self.buy_airtime(user)
        elif choice=='4':
            self.buy_data(user)
        elif choice=='5':
            self.transfer(user)
        elif choice=='6':
            self.pay_electricity(user)
        elif choice=='7':
            self.pay_dstv(user)
        elif choice=='8':
            self.betting(user)
        elif choice=='9':
            self.show_balance(user)
        elif choice=='10':
            print('logged out successfully')
        elif choice == '11':
            self.view_transactions(user)

        else:
            print('invalid choice..pls try again')
            self.main_menu(user)



    def deposit(self,user):
        print(' \n welcome to saferclik deposit')
        try:
            amount=float(input('Enter amount to deposit:# '))
            if amount<=0:
                print('invalid amount')
                return self.main_menu(user)
            current_balance=user[8]
            new_balance=current_balance + amount

            #i then updated the balance in the database
            query='''UPDATe users SET balance= %s WHERE id= %s'''
            values=(new_balance, user[0])
            self.cursor.execute(query,values)
            self.connection.commit()
            print(f'The deposit is successful \n New balance: #{new_balance:,.2f}')
            ##transaction h
            ref = self.make_ref()
            self.log_transaction(
                user_id=user[0],
                tx_type='deposit',
                amount=amount,
                balance_before=current_balance,
                balance_after=new_balance,
                reference=ref,
                meta='cash_deposit'
                )


            # Refresh user info (important for updated balance)
            self.cursor.execute("SELECT * FROM users WHERE id = %s", (user[0],))
            updated_user = self.cursor.fetchone()
            self.main_menu(updated_user)

        except ValueError:
            print(" Invalid input. Please enter a number.")
            self.main_menu(user)


    def withdraw(self, user):
        print("\n WITHDRAW FUNDS")
        try:
            amount = float(input("Enter amount to withdraw: ₦"))

            if amount <= 0:
                print("Invalid amount. Please enter a positive number.")
                return self.main_menu(user)
            current_balance=user[8]
            if amount >current_balance:
                print('Insufficient funds....')
                return self.main_menu(user)
            new_balance= current_balance-amount

            #i then updated the balance in the database
            query='''UPDATE users SET baLance =%s WHERE id=%s'''
            values=(new_balance,user[0])

            self.cursor.execute(query,values)
            self.connection.commit()
            print(f'Withdraw Successful')
            print(f'New Balance #{new_balance:,.2f}')



            ref = self.make_ref()
            self.log_transaction(
                user_id=user[0],
                tx_type='withdraw',
                amount=amount,
                balance_before=current_balance,
                balance_after=new_balance,
                reference=ref,
                meta='atm_withdraw'
        )

            # Refresh user info
            self.cursor.execute("SELECT * FROM users WHERE id = %s", (user[0],))
            updated_user = self.cursor.fetchone()
            self.main_menu(updated_user)


        except ValueError:
                print("Invalid input. Please enter a number.")
                self.main_menu(user)

    def buy_airtime(self,user):
        print('Welcome  \n buy airtime')
        print('--' * 30)
        print('Select Network')
        print('''
        1. MTN
        2. Airtel
        3. GLO
        4. 9Mobile
        ''')
        choice=input('enter your choice(1-4): ')
        if choice=='1':
            network='MTN'
        elif choice == '2':
            network = 'Airtel'
        elif choice == '3':
            network = 'GLO'
        elif choice == '4':
            network = '9Mobile'
        else:
            print("Invalid option selected.")
            return self.main_menu(user)
        
        phone = input("Enter the phone number to recharge: ")
        try:
            amount = float(input("Enter amount to recharge: ₦"))

            if amount <= 0:
                print(" Invalid amount.")
                return self.main_menu(user)

            current_balance = user[8]
            if amount > current_balance:
                print(" Insufficient funds.")
                return self.main_menu(user)

            new_balance = current_balance - amount

            # Update balance in database
            query = "UPDATE users SET balance = %s WHERE id = %s"
            values = (new_balance, user[0])
            self.cursor.execute(query, values)
            self.connection.commit()


            print(f" Successfully recharged ₦{amount:,.2f} to {phone} on {network}")
            print(f" New balance: #{new_balance:,.2f}")


                    # >>> transaction history log
            ref = self.make_ref()
            meta = f'network={network};phone={phone}'
            self.log_transaction(
                user_id=user[0],
                tx_type='airtime',
                amount=amount,
                balance_before=current_balance,
                balance_after=new_balance,
                reference=ref,
                meta=meta
        )


            



        # Refresh user info
            self.cursor.execute("SELECT * FROM users WHERE id = %s", (user[0],))
            updated_user = self.cursor.fetchone()
            self.main_menu(updated_user)
        except ValueError:
            print(" Invalid input. Please enter a number.")
            self.main_menu(user)


    def buy_data(self, user):
            print(' BUY DATA')
            print('--' * 30)
            print('Select Network')
            print('''
            1. MTN
            2. Airtel
            3. GLO
            4. 9Mobile
            ''')
            choice=input('Enter your choice(1-4): ')
            if choice=='1':
                network='MTN'
            elif choice=='2':
                network='Airtel'
            elif choice=='3':
                network='GLO'
            elif choice=='4':
                network='9mobile'
            else:
                print('invalid network selected')
                return self.main_menu(user)
            

            print('\n Choose a Data Plan')
            print('''
                1.500mb- #100
                2.1.5gb- #300
                3.3gb- #500
                4.5gb- #1000

            ''')
            plan=input('SELECT A DATA PLAN(1-4): ')

            if plan=='1':
                data_plan='500mb'
                cost=100
            elif plan=='2':
                data_plan='1.5gb'
                cost=300
            elif plan=='3':
                data_plan='3gb'
                cost=500
            elif plan=='4':
                data_plan='5gb'
                cost=1000
            else:
                print('invalid plan selected.')
                return self.main_menu(user)
            phone=input('Enter the phone number to activate data on: ')

            current_balance=user[8]
            if cost> current_balance:
                print('insufficient balance')
                return self.main_menu(user)
            
            new_balance=current_balance-cost
            # Update balance
            query = "UPDATE users SET balance = %s WHERE id = %s"
            values = (new_balance, user[0])
            self.cursor.execute(query, values)
            self.connection.commit()

            print(f'you bought {data_plan} for #{cost:,.2f} on {network} to {phone}')
            print(f'NEW BALANCE : #{new_balance:,.2f}')
            
            # >>> transaction history log
            ref = self.make_ref()
            meta = f'network={network};plan={data_plan};phone={phone}'
            self.log_transaction(
                user_id=user[0],
                tx_type='data',
                amount=cost,
                balance_before=current_balance,
                balance_after=new_balance,
                reference=ref,
                meta=meta
    )
            



            # Refresh user info
            self.cursor.execute("SELECT * FROM users WHERE id = %s", (user[0],))
            updated_user = self.cursor.fetchone()
            self.main_menu(updated_user)



    def transfer(self, user):
        print('\n TRANSFER TO OTHER BANKS')
        print('--' * 30)
        recipient_account = input("Enter recipient's account number: ")
        bank_name = input("Enter bank name: ")
    
        try:
            amount = float(input("Enter amount to transfer: #"))

            if amount <= 0:
                print(" Invalid amount.")
                return self.main_menu(user)

            current_balance = user[8]
            if amount > current_balance:
                print(" Insufficient balance.")
                return self.main_menu(user)

        # Simulate the transfer (we're not really connecting to other banks)
            new_balance = current_balance - amount

            # Update user's balance
            query = "UPDATE users SET balance = %s WHERE id = %s"
            values = (new_balance, user[0])
            self.cursor.execute(query, values)
            self.connection.commit()

            print(f" You have successfully transferred ₦{amount:,.2f} to     account {recipient_account} at {bank_name}.")
            print(f" New Balance: ₦{new_balance:,.2f}")



        # transaction history log
            ref = self.make_ref()
            meta = f'bank={bank_name};acct={recipient_account}'
            self.log_transaction(
                user_id=user[0],
                tx_type='transfer',
                amount=amount,
                balance_before=current_balance,
                balance_after=new_balance,
                reference=ref,
                meta=meta
        )

        # Refresh user info
            self.cursor.execute("SELECT * FROM users WHERE id = %s", (user[0],))
            updated_user = self.cursor.fetchone()
            self.main_menu(updated_user)

        except ValueError:
            print(" Invalid input. Please enter a number.")
            self.main_menu(user)









    def pay_electricity(self, user):
            print('\nPAY ELECTRICITY BILL')
            print('--' * 30)
            print('Select Electricity Provider')
            print('''
            1. IBEDC
            2. EKEDC
            3. AEDC
            4. PHED
            ''')

            choice = input('Enter your choice (1-4): ')
            if choice == '1':
                provider = 'IBEDC'
            elif choice == '2':
                provider = 'EKEDC'
            elif choice == '3':
                provider = 'AEDC'
            elif choice == '4':
                provider = 'PHED'
            else:
                print("Invalid provider selected.")
                return self.main_menu(user)

            meter_number = input("Enter your meter number: ")

            try:
                amount = float(input("Enter amount to pay: ₦"))

                if amount <= 0:
                    print("Invalid amount.")
                    return self.main_menu(user)

                current_balance = user[8]
                if amount > current_balance:
                    print("Insufficient balance.")
                    return self.main_menu(user)

                new_balance = current_balance - amount

        # Update balance
                query = "UPDATE users SET balance = %s WHERE id = %s"
                values = (new_balance, user[0])
                self.cursor.execute(query, values)
                self.connection.commit()

                print(f"Payment of ₦{amount:,.2f} to {provider} for meter     {meter_number} was successful.")
                print(f"New Balance: ₦{new_balance:,.2f}")


                
            # transaction history log
                ref = self.make_ref()
                meta = f'provider={provider};meter={meter_number}'
                self.log_transaction(
                    user_id=user[0],
                    tx_type='electricity',
                    amount=amount,
                    balance_before=current_balance,
                    balance_after=new_balance,
                    reference=ref,
                    meta=meta
                )














        # Refresh user info
                self.cursor.execute("SELECT * FROM users WHERE id = %s", (user[0],))
                updated_user = self.cursor.fetchone()
                self.main_menu(updated_user)

            except ValueError:
                print("Invalid input. Please enter a number.")
                self.main_menu(user)


    def pay_dstv(self, user):
            print('\nPAY DSTV SUBSCRIPTION')
            print('--' * 30)

            smart_card = input("Enter your DSTV SmartCardNumber: ")
            print('Choose a DSTV Package:')
            print('''
            1. DSTV Padi - ₦2500
            2. DSTV Yanga - ₦3500
            3. DSTV Confam - ₦5300
            4. DSTV Compact - ₦7900
            5. DSTV Premium - ₦16000
            ''')

            package = input("Select a package (1-5): ")

            if package == '1':
                plan = 'DSTV Padi'
                cost = 2500
            elif package == '2':
                plan = 'DSTV Yanga'
                cost = 3500
            elif package == '3':
                plan = 'DSTV Confam'
                cost = 5300
            elif package == '4':
                plan = 'DSTV Compact'
                cost = 7900
            elif package == '5':
                plan = 'DSTV Premium'
                cost = 16000
            else:
                print("Invalid DSTV package selected.")
                return self.main_menu(user)

            current_balance = user[8]
            if cost > current_balance:
                print("Insufficient balance.")
                return self.main_menu(user)

            new_balance = current_balance - cost

    # Update balance in database
            query = "UPDATE users SET balance = %s WHERE id = %s"
            values = (new_balance, user[0])
            self.cursor.execute(query, values)
            self.connection.commit()

            print(f"Subscription to {plan} for smart card {smart_card} was successful.")
            print(f"New Balance: ₦{new_balance:,.2f}")


            # transaction history log
            ref = self.make_ref()
            meta = f'plan={plan};smartcard={smart_card}'
            self.log_transaction(
                user_id=user[0],
                tx_type='dstv',
                amount=cost,
                balance_before=current_balance,
                balance_after=new_balance,
                reference=ref,
                meta=meta
            )

    # Refresh user info
            self.cursor.execute("SELECT * FROM users WHERE id = %s", (user[0],))
            updated_user = self.cursor.fetchone()
            self.main_menu(updated_user)






    def betting(self, user):
            print('\nFUND BETTING ACCOUNT')
            print('--' * 30)

            betting_company = input("Enter betting company name (e.g., Bet9ja, SportyBet): ")
            account_id = input("Enter your betting account ID or username: ")

            try:
                amount = float(input("Enter amount to fund: ₦"))

                if amount <= 0:
                    print("Invalid amount.")
                    return self.main_menu(user)

                current_balance = user[8]
                if amount > current_balance:
                    print("Insufficient balance.")
                    return self.main_menu(user)

                new_balance = current_balance - amount

        # Update balance in database
                query = "UPDATE users SET balance = %s WHERE id = %s"
                values = (new_balance, user[0])
                self.cursor.execute(query, values)
                self.connection.commit()

                print(f"Successfully funded ₦{amount:,.2f} to     {betting_company} account ID {account_id}.")
                print(f"New Balance: ₦{new_balance:,.2f}")

                        # transaction history log
                ref = self.make_ref()
                meta = f'company={betting_company};account={account_id}'
                self.log_transaction(
                    user_id=user[0],
                    tx_type='betting',
                    amount=amount,
                    balance_before=current_balance,
                    balance_after=new_balance,
                    reference=ref,
                    meta=meta
                )




        # Refresh user info
                self.cursor.execute("SELECT * FROM users WHERE id = %s", (user[0],))
                updated_user = self.cursor.fetchone()
                self.main_menu(updated_user)

            except ValueError:
                    print("Invalid input. Please enter a number.")
                    self.main_menu(user)


    def show_balance(self, user):
            print('\nACCOUNT BALANCE')
            print('--' * 30)

            print(f"Hello {user[2]}!")
            print(f"Account Number: {user[7]}")
            print(f"Current Balance: ₦{user[8]:,.2f}")

            self.main_menu(user)

    def view_transactions(self, user):
        print('\nTRANSACTION HISTORY')
        print('--' * 30)
        print('1. Last 10')
        print('2. Last 50')
        choice = input('Select an option (1-2): ')

        if choice == '1':
            limit = 10
        elif choice == '2':
            limit = 50
        else:
            print('Invalid choice')
            return self.main_menu(user)

        query = """SELECT tx_type, amount, balance_before, balance_after, reference, created_at, meta
            FROM transactions
            WHERE user_id = %s
            ORDER BY id DESC LIMIT %s"""
        self.cursor.execute(query, (user[0], limit))
        rows = self.cursor.fetchall()

        if not rows:
            print('No transactions found.')
            return self.main_menu(user)

        for r in rows:
            print('-' * 30)
            print(f'Type: {r[0]} | Amount: #{r[1]:,.2f}')
            print(f'Before: #{r[2]:,.2f} | After: #{r[3]:,.2f}')
            print(f'Ref: {r[4]}')
            print(f'Date: {r[5]}')
            if r[6]:
                print(f'Meta: {r[6]}')

        self.main_menu(user)
app = BankApp()
app.start()























