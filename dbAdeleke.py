import mysql.connector as sql
class AdelekeSchool:
        def __init__(self):
        ###constructor
            self.connet=sql.connect(
            host='localhost',
            user='root',
            password='',
            database=''
                
            )      
            self.data=self.connet.cursor()
            # self.data.execute('CREATE DATABASE AdelekeUniversity')
            # self.connect.commit()
            # print('Database created')
            self.connet.close()


            self.connet=sql.connect(
            host='localhost',
            user='root',
            password='',
            database='AdelekeUniversity'
            )
            self.data=self.connet.cursor()
            # self.data.execute(''' CREATE TABLE Users (
            # Id INT AUTO_INCREMENT PRIMARY KEY,
            # Fullname VARCHAR(50),
            # Email VARCHAR(50),
            # Password VARCHAR(50),
            # Job VARCHAR(50),
            # Age INT,
            # Gender VARCHAR(50))
            
            # ''')
            # self.connet.commit()
            # print('table created')


        def register_user(self):
            print('Welcome to registration')
            Fullname=input('Enter your fullname:')
            Email=input('Enter your Email: ')
            Password=input('Enter your password')
            Job=input('Enter your job:')
            Age=input('Enter your age')
            Gender=input('Enter your Gender:')
            

            query=('INSERT INTO Users (Fullname,Email,Password,Job,Age,Gender) VALUES(%s,%s,%s,%s,%s,%s)')
            values=(Fullname,Email,Password,Job,Age,Gender)
            self.data.execute(query,values)
            self.connet.commit()
            print(f'{Fullname} has been registered succesully')

        def login_user(self):
            Email=input=('Enter your email:- ')
            Password=input=('enter your password')
            query=('SELECT * FROM Users WHERE Email=%s and Password=%s')
            value=(Email,Password)
            self.data.execute(query,value)
            user=self.data.fetchone()
            if user==None:
                print('invalid option')
            else:
                print(f'welcome {user[1]}')


        def view_users(self):
            self.data.execute('SELECT * FROM Users')
            Users=self.data.fetchall()
            for user in Users:
                print(f'ID: {user[0]} fullname{user[1]} Email{user[2]} Job{user[4]}')

        def connection(self):
            self.connet.close()
            print('database closed')

        
        def main(self):
            print('Welcome to Adeleke U(niversity')
            print(''' pls select an option
                1.register the users
                2.login
                3.view the users
                4.exit''')
            choice=input('select an option')