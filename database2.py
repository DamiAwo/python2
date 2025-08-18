'''🧩 First: What your script does
Your current script:

Connects to a MySQL database.

Creates a users table if it doesn’t exist.

Has functions for:

Registering new users

Viewing all users

Logging in users

connection

Uses a main menu to run these functions in a loop.

Closes the database connection at the end.

Right now, this is procedural style — everything runs with functions, but it’s not organized into a class.'''

import mysql.connector as sql

class SchoolSystem:
    def __init__(self): 
        self.connet=sql.connect(
        host='localhost',
        user='root',
        password='',
        database=''
        )
        self.data=self.connet.cursor()
        ##database
        # self.data.execute('CREATE DATABASE IF NOT EXISTS schoolsystem')
        # print('the database and been created succefully')

        ###recoonect to database
        self.connet=sql.connect(
        host='localhost',
        user='root',
        password='',
        database='schoolsystem' 
        )
        self.data=self.connet.cursor()
        # print('data connected succefully')


#         self.data.execute('''CREATE TABLE IF NOT EXISTS users(
#         id INT  AUTO_INCREMENT PRIMARY KEY,
#         fullname VARCHAR(100),
#         email VARCHAR(50),
#         Phone VARCHAR(50),
#         password VARCHAR(40),
#         gender VARCHAR(10)
#         )
# ''')
        self.connet.commit()
        # print('table is ready')

# school=SchoolSystem()

    def register_user(self):
        print('register new users')
        fullname=input('enter your full name ')
        email=input('enter your email: ')
        phone=input('enter your phone ')
        password=input('enter your password')
        gender=input('enter your gender')


        query='INSERT INTO users(fullname,email,phone,password,gender) VALUES(%s,%s,%s,%s,%s)' 
        values=(fullname,email,phone,password,gender)
        self.data.execute(query,values)
        self.connet.commit()
        print(f'{fullname}has been registered  succefully')

# ✅ Create the object: runs __init__()
# school = SchoolSystem()

# ✅ Call the method: runs register_user()
# school.register_user()


        
    def view_user(self):
        print('\n Registered users ')
        print("-" *60)
        self.data.execute('SELECT * FROM users')
        users=self.data.fetchall()
        for user in users:
            print(f'Id | {user[0]} Name | {user[1]} Email |{user[2]} Phone | {user[3]}  Gender |{user[5]}  ')
# school=SchoolSystem()
# school.view_user()

    def login_user(self):
            print('\n login')
            email=input('enter email')
            password=input('enter password')
            query='SELECT * FROM USERS WHERE email=%s AND password=%s'
            values=(email,password)
            self.data.execute(query,values)
            user=self.data.fetchone()
            if user== None:
                print('login failed')
            else:
                print(f'welcome back {user[1]}')

    def connection(self):
            self.connet.close()
            print('database closed')
# school=SchoolSystem()
# school.login_user()
    
    def main(self):
        while True:
            print('welocme to Dasa Schoool system')
            print(''' Would you like to register
                1.Register New Users
                2.View All users
                3.login
                4.Exit''')
            choice=input('choose an option')
            if choice=='1':
                self.register_user()
            elif choice=='2':
                self.view_user()
            elif choice=='3':
                self.login_user()
            elif choice=='4':
                    print('goodbye')
                    self.connection()
                    break
            else:
                print('invalid choice try again')

school=SchoolSystem()
school.main()






