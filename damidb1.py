'''🧠 Python + MySQL Terminology Cheat Sheet
Using mysql.connector

🔹 import mysql.connector as sql
✅ This loads the MySQL library into Python so you can work with MySQL databases.

as sql: gives it a short name (sql) so you don't have to write mysql.connector every time.

🔹 sql.connect(...)
✅ This connects Python to your MySQL database.

Returns a connection object, usually saved to a variable like con.

python
Copy code
con = sql.connect(
    host='localhost',
    user='root',
    password='',
    database='school_db'
)
🧠 Now you can talk to your database.

🔹 cursor = con.cursor()
✅ A cursor is your tool for executing SQL statements.

It acts like a messenger that carries your SQL queries into the database and brings results back.

🔹 cursor.execute("SQL COMMAND")
✅ This runs the SQL statement inside the database.

Examples:

python
Copy code
cursor.execute('CREATE TABLE users (...)')   # Create something
cursor.execute('INSERT INTO users (...)')    # Add something
cursor.execute('SELECT * FROM users')        # Get something
🧠 execute() is how you send a SQL command to MySQL.

🔹 con.commit()
✅ This saves your changes permanently into the database.

Only needed for things like:

INSERT

UPDATE

DELETE

❌ Not needed for SELECT or CREATE.

🔹 cursor.fetchall()
✅ Used after a SELECT query to get all the rows returned from the database.

Returns a list of tuples, where each tuple = one row.

Example:

python
Copy code
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()
print(rows)
🧠 fetchall() = Get all results from the last query.

🔹 cursor.fetchone()
✅ Similar to fetchall(), but only returns one single row.

🔹 con.close() / cursor.close()
✅ Closes the connection to MySQL.

It's good practice to close when done, to free up system resources.

💡 BONUS: Common SQL Keywords in Python
Term	Meaning
CREATE	Make a new database or table
DROP	Delete a table or database
INSERT	Add new data into a table
SELECT	Retrieve (read) data from a table
UPDATE	Modify existing data
DELETE	Remove data
WHERE	Filters which rows you want to work with
VALUES	The actual data you're inserting
%s	A placeholder in Python for values (safer than raw input)












📝 Example Flow in Plain English:
python
Copy code
import mysql.connector as sql        # Bring in the MySQL tools

con = sql.connect(...)               # Connect to the database
cursor = con.cursor()               # Open a communication channel

cursor.execute('CREATE TABLE ...')   # Send a command to create a table
cursor.execute('INSERT INTO ...')    # Send a command to insert data
con.commit()                         # Save it permanently

cursor.execute('SELECT * FROM ...')  # Ask to get data
rows = cursor.fetchall()             # Receive the data from MySQL

con.close()                          # Close the connection
✅ Summary
Python Term	What It Does
connect()	Connect to MySQL
cursor()	Create messenger to run SQL
execute()	Run SQL query
commit()	Save changes
fetchall()	Get all results
fetchone()	Get one result
close()	Close the connection

'''



import mysql.connector as sql
# 'connect sql'
con=sql.connect(
    host='localhost',
    user='root',
    password='',
    database='school_db'

)
# 'create a cursor to talk to mysql'
cursor=con.cursor()

'create a database'

# cursor.execute('CREATE DATABASE school_db')
# print('database created successfully')
con.close()

# ''' Sample User Info We'll Store:
# Full name

# Email

# Phone number

# Password

# Gender'''


####import mysql again
import mysql.connector as sql
con=sql.connect(
    host='localhost',
    user='root',
    password='',
    database='school_db'

)

cursor=con.cursor()
' CREATE TABLE IF NOT EXISTS users'
cursor.execute('CREATE TABLE users'
'(id INT AUTO_INCREMENT PRIMARY KEY,' 
'fullname VARCHAR(100),' 
'email VARCHAR(50),' 
'phone VARCHAR(20),' 
'password VARCHAR(50),' 
'gender VARCHAR(50)' ')')

print('table users is ready')
con.close()




import mysql.connector as sql
con=sql.connect(
    host='localhost',
    user='root',
    password='',
    database='school_db'
)
cursor=con.cursor()
print('registrarion for new users ')
fullname=input('enter your fullname')
email=input('enter emall address')
phone=input('enter phone number')
password=input('enter password')
gender=input('enter gender (m/f): ')

# 'insert into table'
query='INSERT INTO users(fullname,email,phone,password,gender) VALUES(%s,%s,%s,%s,%s)'
values=(fullname,email,phone,password,gender)
cursor.execute(query,values)
con.commit()
# print('user save successuflly')
con.close()



# '✅ STEP 4: View All Users Stored in the Database'

import mysql.connector as sql
con=sql.connect(
    host='localhost',
    user='root',
    password='',
    database='school_db'
    
)

cursor=con.cursor()
# '# Step 2: Select all users from the table'

cursor.execute('SELECT * FROM USERS')
# '# Step 3: Fetch all rows'
users=cursor.fetchall()
# Step 4: Display them
print("\n📋 Registered Users:")
print("-" * 60)
for user in users:
    print(f"ID: {user[0]} | Name: {user[1]} | Email: {user[2]} | Phone: {user[3]} | Gender: {user[5]}")

# con.close()




import mysql.connector as sql

con = sql.connect(
    host='localhost',
    user='root',
    password='',
    database='school_db'
)

cursor = con.cursor()

print('🔐 LOGIN FORM')
email = input('Enter your email: ')
password = input('Enter your password: ')

# 🔎 SQL to check if this user exists
query = "SELECT * FROM users WHERE email = %s AND password = %s"
values = (email, password)

cursor.execute(query, values)
user = cursor.fetchone()

if user:
    print(f'✅ Welcome back, {user[1]}! Login successful.')  # user[1] = fullname
else:
    print('❌ Login failed. Email or password is incorrect.')

# con.close()











' ALL-IN-ONE FINAL SCRIPT (With Menu)'



import mysql.connector as sql

# ✅ Step 1: Connect to Database
con = sql.connect(
    host='localhost',
    user='root',
    password='',
    database='school_db'
)
cursor = con.cursor()

# ✅ Step 2: Create users table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    fullname VARCHAR(100),
    email VARCHAR(50),
    phone VARCHAR(20),
    password VARCHAR(50),
    gender VARCHAR(10)
)
''')
con.commit()


# ✅ Step 3: Function to register new user
def register_user():
    print('\n📝 REGISTER NEW USER')
    fullname = input('Full Name: ')
    email = input('Email: ')
    phone = input('Phone Number: ')
    password = input('Password: ')
    gender = input('Gender (M/F): ')

    query = 'INSERT INTO users(fullname, email, phone, password, gender) VALUES(%s, %s, %s, %s, %s)'
    values = (fullname, email, phone, password, gender)
    cursor.execute(query, values)
    con.commit()
    print('✅ User registered successfully!\n')


# ✅ Step 4: Function to view all users
def view_users():
    print('\n📋 Registered Users:')
    print("-" * 60)
    cursor.execute('SELECT * FROM users')
    users = cursor.fetchall()
    for user in users:
        print(f"ID: {user[0]} | Name: {user[1]} | Email: {user[2]} | Phone: {user[3]} | Gender: {user[5]}")
    print()


# ✅ Step 5: Function to login
def login_user():
    print('\n🔐 LOGIN')
    email = input('Enter email: ')
    password = input('Enter password: ')
    query = "SELECT * FROM users WHERE email = %s AND password = %s"
    values = (email, password)
    cursor.execute(query, values)
    user = cursor.fetchone()
    if user:
        print(f'✅ Welcome back, {user[1]}! Login successful.\n')
    else:
        print('❌ Login failed. Incorrect email or password.\n')


# ✅ Step 6: Main Menu
def main():
    while True:
        print('''\n📌 DASA SCHOOL SYSTEM MENU
1. Register New User
2. View All Users
3. Login
4. Exit
        ''')
        choice = input('Choose an option (1-4): ')
        if choice == '1':
            register_user()
        elif choice == '2':
            view_users()
        elif choice == '3':
            login_user()
        elif choice == '4':
            print('👋 Goodbye!')
            break
        else:
            print('⚠️ Invalid choice. Try again.')

    # ✅ Close DB connection when program ends
    con.close()


# ✅ Run the program
main()




'✅ Here’s the Hybrid OOP Version of your code:'

import mysql.connector as sql


class SchoolSystem:
    def __init__(self):
        # Connect to database
        self.con = sql.connect(
            host='localhost',
            user='root',
            password='',
            database='school_db'
        )
        self.cursor = self.con.cursor()
        self.create_table()

    def create_table(self):
        # Create table if not exists
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            fullname VARCHAR(100),
            email VARCHAR(50),
            phone VARCHAR(20),
            password VARCHAR(50),
            gender VARCHAR(10)
        )
        ''')
        self.con.commit()

    def register_user(self):
        print('\n📝 REGISTER NEW USER')
        fullname = input('Full Name: ')
        email = input('Email: ')
        phone = input('Phone Number: ')
        password = input('Password: ')
        gender = input('Gender (M/F): ')

        query = 'INSERT INTO users(fullname, email, phone, password, gender) VALUES(%s, %s, %s, %s, %s)'
        values = (fullname, email, phone, password, gender)
        self.cursor.execute(query, values)
        self.con.commit()
        print('✅ User registered successfully!\n')

    def view_users(self):
        print('\n📋 Registered Users:')
        print("-" * 60)
        self.cursor.execute('SELECT * FROM users')
        users = self.cursor.fetchall()
        for user in users:
            print(f"ID: {user[0]} | Name: {user[1]} | Email: {user[2]} | Phone: {user[3]} | Gender: {user[5]}")
        print()

    def login_user(self):
        print('\n🔐 LOGIN')
        email = input('Enter email: ')
        password = input('Enter password: ')
        query = "SELECT * FROM users WHERE email = %s AND password = %s"
        values = (email, password)
        self.cursor.execute(query, values)
        user = self.cursor.fetchone()
        if user:
            print(f'✅ Welcome back, {user[1]}! Login successful.\n')
        else:
            print('❌ Login failed. Incorrect email or password.\n')

    def close_connection(self):
        self.con.close()


def main():
    system = SchoolSystem()
    while True:
        print('''\n📌 DASA SCHOOL SYSTEM MENU
1. Register New User
2. View All Users
3. Login
4. Exit
        ''')
        choice = input('Choose an option (1-4): ')
        if choice == '1':
            system.register_user()
        elif choice == '2':
            system.view_users()
        elif choice == '3':
            system.login_user()
        elif choice == '4':
            print('👋 Goodbye!')
            system.close_connection()
            break
        else:
            print('⚠️ Invalid choice. Try again.')


# ✅ Run the program
main()























###################PURE OOP
import mysql.connector as sql


class SchoolSystem:
    def __init__(self):
        # ✅ Step 1: Connect to the database
        self.con = sql.connect(
            host='localhost',
            user='root',
            password='',
            database='school_db'
        )
        self.cursor = self.con.cursor()
        self.create_table()

    def create_table(self):
        # ✅ Step 2: Create the table if it doesn't exist
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            fullname VARCHAR(100),
            email VARCHAR(50),
            phone VARCHAR(20),
            password VARCHAR(50),
            gender VARCHAR(10)
        )
        ''')
        self.con.commit()

    def register_user(self):
        print('\n📝 REGISTER NEW USER')
        fullname = input('Full Name: ')
        email = input('Email: ')
        phone = input('Phone Number: ')
        password = input('Password: ')
        gender = input('Gender (M/F): ')

        query = '''
        INSERT INTO users (fullname, email, phone, password, gender)
        VALUES (%s, %s, %s, %s, %s)
        '''
        self.cursor.execute(query, (fullname, email, phone, password, gender))
        self.con.commit()
        print('✅ User registered successfully!\n')

    def view_users(self):
        print('\n📋 Registered Users:')
        print("-" * 60)
        self.cursor.execute('SELECT * FROM users')
        users = self.cursor.fetchall()
        if users:
            for user in users:
                print(f"ID: {user[0]} | Name: {user[1]} | Email: {user[2]} | Phone: {user[3]} | Gender: {user[5]}")
        else:
            print("No users found.")
        print()

    def login_user(self):
        print('\n🔐 LOGIN')
        email = input('Enter email: ')
        password = input('Enter password: ')
        query = "SELECT * FROM users WHERE email = %s AND password = %s"
        self.cursor.execute(query, (email, password))
        user = self.cursor.fetchone()
        if user:
            print(f'✅ Welcome back, {user[1]}! Login successful.\n')
        else:
            print('❌ Login failed. Incorrect email or password.\n')

    def close_connection(self):
        self.con.close()

    def run(self):
        while True:
            print('''\n📌 DASA SCHOOL SYSTEM MENU
1. Register New User
2. View All Users
3. Login
4. Exit
''')
            choice = input('Choose an option (1-4): ')
            if choice == '1':
                self.register_user()
            elif choice == '2':
                self.view_users()
            elif choice == '3':
                self.login_user()
            elif choice == '4':
                print('👋 Goodbye!')
                self.close_connection()
                break
            else:
                print('⚠️ Invalid choice. Try again.')


# ✅ Instantiate and run the system
SchoolSystem().run()
