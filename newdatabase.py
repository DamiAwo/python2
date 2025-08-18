
import mysql.connector as sql
# import random as rd
# import time as tm
mycon = sql.connect(
    host = "localhost",
    user = 'root',
    password = '',
    database = 'dasa_db'

)
mycursor = mycon.cursor()
# mycursor.execute('CREATE DATABASE  dasa_db')
mycursor.execute('CREATE TABLE user_table(id INT AUTO_INCREMENT PRIMARY KEY, fullname VARCHAR(80), username VARCHAR(50) UNIQUE, email VARCHAR(50) UNIQUE,PhoneNumber VARCHAR(20) UNIQUE)')

# mycursor.execute('CREATE TABLE  users_table(id INT AUTO_INCREMENT  PRIMARY KEY, fullname VARCHAR (80),username VARCHAR (50) UNIQUE, email  VARCHAR (50) UNIQUE, phone_number VARCHAR (20) UNIQUE, password  VARCHAR (50), pin INT (4), account_number VARCHAR (10) UNIQUE, account_balance FLOAT (20), date_created DATETIME DEFAULT CURRENT_TIMESTAMP)')
print('Database created successfully ')