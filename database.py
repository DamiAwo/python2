# ###relation database does with sql
# ###    non_relational databse mangament system Nosql
# ###Api application programming interface


# ########################################################sqL  CRUD
# ###Primary KEY
# ###For
# # primary,foriegn key assignment?
# #many to one 
# #one to many

# import mysql.connector as sql
# con=sql.connect(
#     host='localhost',
#     user='root',
#     password='',
#     database=''
# )


# cursor=con.cursor()
# cursor.execute('CREATE DATABASE school_db')
# print('print database')
# con.close()



# import mysql.connector as sql
# con=sql.connect(
#     host='localhost',
#     user='root',
#     password='',
#     database=''
# )

# cursor=con.cursor()
# cursor.execute('''
# CREATE TABLE USERS
#     (id AUTO_INCREMENT PRIMARY KEY,
#     fullname VARCHAR(50),
#     email VARCHAR(50),
#     Phone VARCHAR(50),
#     password VARCHAR(50),
#     gender VARCHAR(50)
#     )''')
# print('table successful')
# con.close()


# import mysqlconnector as sql
# con.sql.connect(
# host='localhost',
# user='root',
# password='',
# database=''
# )


# con.cursor()
# print('registrstion of new users')
# fullname=input('enter your fullname')
# email=input('enter your email address')
# phone=input('enter your phone number')
# password=input('enter a password')
# gender=input('enter gender male and female(m/f)')

# query='INSERT INTO users(fullname,email,phone,password,genderVALUES(%s,%s,%s,%s,%s)'
# values=(fullname,email,phone,password,gender)
# cursor.execute(query,values)
# con.commit()
# ###sql
# con.close()



import mysql.connector as sql
class OliveBranches:
        def __init__(self):
                
                self.connet=sql.connect(
                host='localhost',
                user='root',
                password='',  
                database=''
        )
        

                self.data=self.connet.cursor()
                # self.data.execute('CREATE DATABASE DAMIFORM')
                # self.connet.commit()
                # print('DATABASE CREATEED')
                # self.connet.close()



                self.connet=sql.connect(
                host='localhost',
                user='root',
                password='',  
                database='DAMIFORM'

        )
                self.data=self.connet.cursor()
                self.data.execute('''CREATE TABLE IF NOT EXISTS Users(
                            ID INT AUTO_INCREMENT PRIMARY KEY,
                            fullname VARCHAR(50),
                            email VARCHAR(50),
                            occupation VARCHAR(50),
                            password VARCHAR(50),
                            gender VARCHAR(50),
                            age INT
                            
                            )''')
                self.connet.commit()
                print('table created successfully')

        def register_user(self):
                fullname=input('Enter your fullname: ')
                email=input('Enter your Email:')
                occupation=input('Enter your ocuupation:')
                password=input('Enter your password')
                gender=input('Enter your gender')
                age=input('enter your age')


                query=('INSERT INTO Users (fullname,email,occupation,password,gender,age )VALUES(%s,%s,%s,%s,%s,%s)')
                values=(fullname,email,occupation,password,gender,age)
                self.data.execute(query,values)
                self.connet.commit()

        def view_user(self):
                print('the users table include......')
                print('-'*60)

                self.data.execute('SELECT * fROM Users ')
                Users=self.data.fetchall()
                for user in Users:
                    print(f'ID {user[0]} fullname {user[1]} email{user[2]}  occupation{user[3]}')
        

        def login_user(self):
                    email=input('input your email:')
                    password=input('input your password')

                    query=('SELECT * FROM Users WHERE email=%s AND password=%s')
                    values=(email,password)
                    self.data.execute(query,values)
                    user=self.data.fetchone()
                    if user== None:
                            print('vailid')
                    else:
                            print(f'welcome {user[1]}')
        def connection(self):
                self.connet.close()

        def    main(self):
                    while True:
                        print('WELCOME TO OLIVE BREANCHES')
                        print(''' SELECT AND OPTION
                        1.Register the user
                        2.view the registered user
                        3.login 
                        4.Exit


                                ''')
                        choice=input('select an optiom')
                        
                        if choice=='1':
                                self.register_user()
                        elif choice=='2':
                                self.view_user()
                        elif choice=='3':
                                self.login_user()
                        elif choice=='4':
                                print('database closed')
                                self.connection()
                                break
                        else:print('invalid option')
school=OliveBranches()
school.main()
                                



                

        
                
        






