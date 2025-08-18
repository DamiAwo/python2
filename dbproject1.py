import mysql.connector as sql
import random as rd
import time as tm

class DasaBank:
    def __init__(self):
        self.bank_name = 'Dasa Bank'
        self.branch = 'Sqi Branch'
        self.connection = sql.connect(
            host='localhost',
            user='root',
            password='',
            database='DasaBankDB'  # 🔁 Make sure this database exists
        )
        self.cursor = self.connection.cursor()

        # Uncomment this to create table once
        # self.cursor.execute('''
        # CREATE TABLE IF NOT EXISTS users_table (
        #     id INT AUTO_INCREMENT PRIMARY KEY,
        #     fullname VARCHAR(100),
        #     username VARCHAR(50),
        #     email VARCHAR(100),
        #     phone_number VARCHAR(20),
        #     password VARCHAR(50),
        #     pin INT,
        #     account_number VARCHAR(20),
        #     account_balance FLOAT
        # )
        # ''')
        # self.connection.commit()
        # print('User table created')

    def signup_user(self):
        print('\n📝 SIGN UP\n')
        fullname = input('Enter full name: ')
        username = input('Enter username: ')
        email = input('Enter email: ')
        phone_number = input('Enter phone number: ')
        password = input('Enter password: ')
        pin = input('Enter PIN: ')

        account_number = str(rd.randint(2000000000, 2099999999))
        account_balance = 0.0

        query = '''
        INSERT INTO users_table (fullname, username, email, phone_number, password, pin, account_number, account_balance)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        '''
        values = (fullname, username, email, phone_number, password, pin, account_number, account_balance)
        self.cursor.execute(query, values)
        self.connection.commit()

        print(f'\n🎉 CONGRATULATIONS {fullname}, your account at {self.bank_name} - {self.branch} has been created successfully!')
        print(f'Your Account Number: {account_number} | Balance: ₦{account_balance:.2f}')

    def login_user(self):
        print('\n🔐 LOGIN\n')
        username = input('Enter your username: ')
        password = input('Enter your password: ')

        query = '''
        SELECT fullname, username, email, phone_number, password, pin, account_number, account_balance
        FROM users_table WHERE username = %s AND password = %s
        '''
        values = (username, password)
        self.cursor.execute(query, values)
        user = self.cursor.fetchone()

        if user:
            fullname, username, email, phone_number, password, pin, account_number, account_balance = user
            print(f'\n✅ Welcome back, {fullname}!')
            print(f'Account Number: {account_number} | Balance: ₦{account_balance:.2f}')
        else:
            print('❌ Incorrect username or password. Try again.')
            self.login_user()

    def close_connection(self):
        self.connection.close()
        print('🔌 Connection closed.')

    def main(self):
        while True:
            print(f'''\n💼 Welcome to {self.bank_name} - {self.branch}
Please choose an option:
1. Sign Up
2. Login
3. Exit
''')
            choice = input('Enter your choice: ')
            if choice == '1':
                self.signup_user()
            elif choice == '2':
                self.login_user()
            elif choice == '3':
                print(f'\n🙏 Thank you for banking with {self.bank_name} - {self.branch}. Goodbye!')
                self.close_connection()
                break
            else:
                print('❌ Invalid choice. Please try again.')
















########################################################
import mysql.connector as sql
import random as rd
import time as tm

class DasaBank:
    def __init__(self):
        self.bank_name = 'Dasa Bank'
        self.branch = 'Sqi Branch'
        self.connection = sql.connect(
            host='localhost',
            user='root',
            password='',
            database='DasaBankDB'  # Ensure this DB exists
        )
        self.cursor = self.connection.cursor()
        self.current_user = None  # To store logged-in user info

        # Uncomment once to create the users_table
        # self.cursor.execute('''
        #     CREATE TABLE IF NOT EXISTS users_table (
        #         id INT AUTO_INCREMENT PRIMARY KEY,
        #         fullname VARCHAR(100),
        #         username VARCHAR(50) UNIQUE,
        #         email VARCHAR(100) UNIQUE,
        #         phone_number VARCHAR(20) UNIQUE,
        #         password VARCHAR(50),
        #         pin INT,
        #         account_number VARCHAR(20) UNIQUE,
        #         account_balance FLOAT,
        #         date_created DATETIME DEFAULT CURRENT_TIMESTAMP
        #     )
        # ''')
        # self.connection.commit()
        # print('User table created.')

    def signup_user(self):
        print('\n📝 SIGN UP\n')
        fullname = input('Enter full name: ')
        username = input('Enter username: ')
        email = input('Enter email: ')
        phone_number = input('Enter phone number: ')
        password = input('Enter password: ')
        pin = input('Enter 4-digit PIN: ')
        
        account_number = str(rd.randint(2000000000, 2099999999))
        account_balance = 0.0

        query = '''
        INSERT INTO users_table (fullname, username, email, phone_number, password, pin, account_number, account_balance)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        '''
        values = (fullname, username, email, phone_number, password, pin, account_number, account_balance)
        try:
            self.cursor.execute(query, values)
            self.connection.commit()
            print(f'\n🎉 Account created for {fullname} at {self.bank_name} - {self.branch}')
            print(f'Account Number: {account_number} | Balance: ₦{account_balance:.2f}')
        except sql.IntegrityError:
            print('❌ Username, email, or account number already exists. Please try again.')

    def login_user(self):
        print('\n🔐 LOGIN\n')
        username = input('Enter your username: ')
        password = input('Enter your password: ')

        query = '''
        SELECT fullname, username, email, phone_number, password, pin, account_number, account_balance
        FROM users_table WHERE username = %s AND password = %s
        '''
        values = (username, password)
        self.cursor.execute(query, values)
        user = self.cursor.fetchone()

        if user:
            self.current_user = {
                'fullname': user[0],
                'username': user[1],
                'email': user[2],
                'phone_number': user[3],
                'password': user[4],
                'pin': user[5],
                'account_number': user[6],
                'account_balance': user[7]
            }
            print(f'\n✅ Welcome, {self.current_user["fullname"]}!')
            print(f'Account Number: {self.current_user["account_number"]} | Balance: ₦{self.current_user["account_balance"]:.2f}')
        else:
            print('❌ Incorrect username or password. Please try again.')
            self.login_user()

    def view_logged_in_user(self):
        if self.current_user:
            print('\n👤 ACCOUNT DETAILS')
            for key, value in self.current_user.items():
                print(f'{key.title().replace("_", " ")}: {value}')
        else:
            print('❌ No user is currently logged in.')

    def close_connection(self):
        self.connection.close()
        print('🔌 Connection closed.')

    def main(self):
        while True:
            print(f'''\n🏦 Welcome to {self.bank_name} - {self.branch}
1. Sign Up
2. Login
3. View Logged-in User
4. Exit
''')
            choice = input('Enter your choice: ')
            if choice == '1':
                self.signup_user()
            elif choice == '2':
                self.login_user()
            elif choice == '3':
                self.view_logged_in_user()
            elif choice == '4':
                print(f'\n🙏 Thank you for banking with {self.bank_name}!')
                self.close_connection()
                break
            else:
                print('❌ Invalid choice. Please try again.')

# 🔁 Run the App
app = DasaBank()
app.main()


