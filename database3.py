'''
scrpt.......
init

*functions*
register 
view 
login

close
main


'''



import mysql.connector as sql
class SchoolForm:
        def __init__(self):
        
                self.connet=sql.connect(
                host='localhost',
                user='root',
                password='',
                database=''
)
                self.data=self.connet.cursor()
#create database

# data.execute('''CREATE DATABASE IF NOT EXISTS SchoolForm''')
# print('database created')


                self.connet=sql.connect(
                host='localhost',
                user='root',
                password='',
                database='SchoolForm'
)

                self.data=self.connet.cursor()
        # self.data.execute(''' CREATE TABLE IF NOT EXISTS users (
        #                 id INT AUTO_INCREMENT PRIMARY KEY,
        #                 fullname VARCHAR(50),
        #                 email VARCHAR(50),
        #                 occupation VARCHAR(50),
        #                 number VARCHAR(50),
        #                 age INT,
        #                 gender VARCHAR(50))
        #                 ''')
        # self.connet.commit()
        # print('table created successfully')
# school= SchoolForm()



        def register_user(self):
                print('this is the school registration portal')
                fullname=input(' \n pls enter your fullname:')
                email=input('\n pls enter your email: ')
                occupation=input('\n pls enter yout occupation:')
                number=input('\n pls enter your number')
                age=input('\n pls enter your age:')
                gender=input('\n pls enter your gender:')
                print('thank you for registering....... \n DONE')

                self.data=self.connet.cursor()
                query=('INSERT INTO users (fullname,email,occupation,number,age,gender) VALUES(%s,%s,%s,%s,%s,%s)')
        
                values=(fullname,email,occupation,number,age,gender)
                # user=(query,values)
                self.data.execute(query,values)
                self.connet.commit()
                print(f'{fullname } has been succefully registered')

# school=SchoolForm()
# school.register_user()
        def view_user(self):
                print('ready to view users')
                print("-"*60)
                self.data.execute('SELECT * FROM users')
                users=self.data.fetchall()
                for user in users:
                        print(f"Id: {user[0]}  fullname{user[1]},occupation{user[2]} number{user[3]}  age{user[4]}  gender{user[5]}")

# school=SchoolForm()
# school.view_user()

        def login_user(self):
                fullname=input('enter fullname')
                email=input('enter email ')
                query='SELECT * FROM users WHERE fullname=%s AND email=%s'
                values=(fullname,email)
                self.data.execute(query,values)
                user=self.data.fetchone()
                if user==None:
                        print('invalid option')
                else:
                        print(f'welocomeback {user[1]}')
                

        def connection(self):
                self.connet.close()
                print('database closed')
        

        def main(self):
                while True:
                        print('welcome to Schoolform')
                        print(''' Welcome..would you like to register
                        1.Register New User
                        2.View All users
                        3.login
                        4.Exit
''')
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
                                print('invalid chocie ')
school=SchoolForm()
school.main()   
