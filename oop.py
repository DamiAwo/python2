''' 1. What is a Class Variable?
Belongs to the class itself

Shared by all objects created from the class'''
class Car:
    tyres = 4  # ← class variable (shared)





'''
2. What is an Object (Instance) Variable?
Belongs to a specific object

Each object can have different values
'''


class Car:
    def __init__(self, brand, speed):
        self.brand = brand      # ← object variable
        self.speed = speed      # ← object variable
class Car:
    tyres = 4  # class variable

    def __init__(self, brand, speed):
        self.brand = brand      # object variable
        self.speed = speed      # object variable

    def show_info(self):
        print(f"{self.brand} runs at {self.speed} km/h and has {Car.tyres} tyres")
car1 = Car("Toyota", 180)
car2 = Car("BMW", 220)

car1.show_info()
car2.show_info()



class School:
    country='Nigeria'

    def __init__(self,name,students):
        self.name= name
        self.students=students

    def show_info(self):
        print(f"the name os the school is{self.name} and it has {self.students} in a country named {School.country}")

school1=School('wahala sec school',200)

school1.show_info()



class fruits:

    def __init__(self,person,fruit):
        self.person=person
        self.fruit=fruit
    def show_info(self):
        print(f'my name is {self.person} and mu favourite food is {self.fruit}')

person1=fruits('kunle','mango')
perosn2=fruits('tola','orange')

        




# #######################################################################
'''
📖 What is Inheritance?
Inheritance lets you create a new class that automatically:

Gets all the variables

Gets all the methods
from another class.

The new class is called the child (or subclass).
The original class is the parent (or base class)
'''
'''create a parent class'''
class School:
    def __init__(self, name, students):
        self.name = name
        self.students = students

    def show_info(self):
        print(f"{self.name} has {self.students} students.")


'''create a child class'''      
class SecondarySchool(School):  # Inherit from School
    def level(self):
        print(f"{self.name} is a secondary school.")


school1 = SecondarySchool("Wahala High", 500)
school1.show_info()    # from School
school1.level()        # from SecondarySchool


#################class work
class School:
    def __init__(self,name,location,Colour,students):
        self.name=name
        self.location=location
        self.colour=Colour
        self.students=students
    def show_info(self):
        print(f'the name of the school is {self.name} and it is located at {self.location}')  
sch_wahala=School('wahala high school','oke-fia junction.osogbo','blue',3000)  

class PrimarySchool(School):    
      def uniform_color(self):
       print(f'the {self.name} has a uniform colour of {self.colour} ')

sch_wahala1= PrimarySchool('blue')  

class SecondarySchool(School):
    def student_count(self):
        print(f'there are {self.students}')
sch_wahala2=SecondarySchool(3000)
sch_wahala.show_info()
sch_wahala1.uniform_color()
sch_wahala2.student_count()

#########################updated classwork correct
class School:
    def __init__(self,name,location,Colour,students):
        self.name=name
        self.location=location
        self.colour=Colour
        self.students=students
    def show_info(self):
        print(f'the name of the school is {self.name} and it is located at {self.location}')  
sch_wahala=School('wahala university school','oke-fia junction.osogbo','blue',3000)  
sch_wahala.show_info()


class PrimarySchool(School):    
    def uniform_color(self):
        print(f'the {self.name} has a uniform colour of {self.colour} ')

sch_wahala1= PrimarySchool('wahala primary school ','okje ja','blue',2000)
sch_wahala.show_info()
sch_wahala1.uniform_color()


class SecondarySchool(School):
    def student_count(self):
            print(f'the{self.name} has {self.students}')
sch_wahala2=SecondarySchool('wahala seondary school','dada estate','green',5000)
sch_wahala.show_info()
sch_wahala2.student_count()









##################################################3correction
class School:
    def __init__(self, name, location, colour, students):
        self.name = name
        self.location = location
        self.colour = colour
        self.students = students

    def show_info(self):
        print(f"The name of the school is {self.name} and it is located at {self.location}.")

class PrimarySchool(School):
    def uniform_color(self):
        print(f"{self.name} has a uniform colour of {self.colour}.")

class SecondarySchool(School):
    def student_count(self):
        print(f"{self.name} has {self.students} students.")

# Create a Primary School object
sch_wahala1 = PrimarySchool('Wahala Primary', 'Oke-Fia Junction, Osogbo', 'blue', 1200)
sch_wahala1.show_info()
sch_wahala1.uniform_color()

# Create a Secondary School object
sch_wahala2 = SecondarySchool('Unity Secondary', 'Ife', 'green', 3000)
sch_wahala2.show_info()
sch_wahala2.student_count()



##########################OVERIDING
'''OVERRIDING'''
class School:
    def __init__(self,name,location,students):
        self.name=name
        self.location=location
        self.students=students
    def show_info(self):
        print(f'Welcome to {self.name} school at{self.location} with {self.students} students')
school_base=School('safercliq','jalayemi opposite testing grond',3570)
school_base.show_info()

class Nuserychool(School):
    def show_info(self):
        # return super().show_info()
     print(f'this is a NUSERY School: {self.name},located at {self.location}.Children enrolled: {self.students}')

school_nusery=Nuserychool('safercliq nusery school','jalayemi area',1350)
school_base.show_info()
school_nusery.show_info()

class SecondarySchool(School):
   def show_info(self):
    #   return super().show_info()
     print(f'this SECONDARY school named {self.name}.It is locates {self.location} with {self.students}')
school_secondary=SecondarySchool('Safercliq secondary','jalayemi',2000)
school_base.show_info()
school_secondary.show_info()

#############################classwork
class Department:
     def __init__(self,name,head,students):
        self.name=name
        self.head=head
        self.students=students
     def show_info(self):
        print(f'the Department name is {self.name},head of {self.name} is {self.head} which has {self.students}')
dep_parent=Department('python development', 'John jones', 80)
dep_parent.show_info()


class ScienceDepartment(Department):
   def show_info(self): ####overide
      print(f'"SCIENCE DEPT:" {self.name},led by Dr. {self.head}. Total {self.students} science student')
   def lab_available(self):
      print(f"the labs available in Dr.{self.head} are Chemisty Lab and Physics lab")
   def project_topic(self):
      print(f'Final year project topic for {self.name} students is Renewable Energy Systems')
dep_child1=ScienceDepartment('Science square', 'Shola',60 )
dep_child1.show_info()
dep_child1.lab_available()
dep_child1.project_topic()

class ArtDepartment(Department): 
   def show_info(self):
    #   return super().show_info()
     print(f"'ART DEPT:{self.name} Led by Dr.{self.head}.Total {self.students} Art creative students")
   def special_courses(self):
      print(f'Special Courses leb by Dr {self.head} are Creative Writing, Theatre Arts')
   def final_exhibition(self):
      print(f'the {self.name} department will host a final art exhibition in June')

      

# dep_child2=ArtDepartment('Art trafaga', 'Shila',20)
# dep_child2.show_info()
# dep_child2.special_courses()
# dep_child2.final_exhibition()

# '''
# ENCALPUSULATION
# PRIVATE AND PUBLIC ATTRIBUTE
# '''

# class ATMCard:
#     def __init__(self, card_holder, pin):
#         self.card_holder = card_holder       # ✅ public
#         self.__pin = pin                     # 🔐 private

#     def show_pin(self):
#         print(f"PIN for {self.card_holder}'s card is: {self.__pin}")

#     def show_card_info(self):
#         print(f"Card Holder: {self.card_holder}, PIN: {self.__pin}")
         
# card = ATMCard("Dami Awolowo", "7432")
# print(card.card_holder)      # ✅ Works
# card.show_pin()              # ✅ Works
# card.show_card_info()        # ✅ Works
# print(card.__pin)            # ❌ Error


# '''EXAMPLE 2: Laptop Class'''
# class Laptop:
#     def __init__(self, brand, password):
#         self.brand = brand               # ✅ public
#         self.__password = password       # 🔐 private

#     def unlock(self):
#         print(f" Laptop unlocked using password: {self.__password}")

#     def show_laptop(self):
#         print(f"This is a {self.brand} laptop.")
# lap = Laptop("HP", "p@ssw0rd")
# lap.show_laptop()            # ✅ "This is a HP laptop."
# lap.unlock()                 # ✅ Shows password
# print(lap.brand)             # ✅ Public access
# print(lap.__password)        # ❌ Error — private!


# '''classwork on private '''
# class StudentAccount:
#     def __init__(self, student_name,matric_number):
#         self.student_name=student_name
#         self.__matric_number=matric_number
#     def show_matric(self):
#         print(f"the matric number is {self.__matric_number}")
#     def show_profile(self):
#         print(f'the student name is {self.student_name}')
# student_acc=StudentAccount('DAMILARE AWOLOWO' ,'190218FE')
# student_acc.show_matric()
# student_acc.show_profile()
# print(student_acc.student_name)
# print(student_acc.show_matric)###wont work


'''classwork
)

💼 CLASSWORK 1: Student Portal (Password Check)
🎯 Task:
Create a class called StudentPortal with:

Public: student_name

Private: __password

Method: show_result() — only prints result if the correct password is given

Method: update_password() — allows changing password (with old password check)'''

# class StudentPortal:
#     def __init__(self,student_name,password,):
#         self.student_name=student_name
#         self.__password= password

#     def show_result(self,enter_password):
#      if enter_password==self.__password:
#          print(f'Acccess granted,{self.student_name} details are released')
#      else:
#          print('Incorrect Access Denied')
    
#     def update_passsword(self,old_password,new_password):
#         if old_password==self.__password:
#             self.__password=new_password
#             print('password upadated successfully')
#         else:
#             print('password incorrect')
# account=StudentPortal('damilare','dane1234')
# account.show_result('dane1234')
# account.update_passsword('dane1234','hellolove')
# account.show_result('dane1234')





    

   





###############################correction
# class StudentPortal:
#     def __init__(self, student_name, password):
#         self.student_name = student_name
#         self.__password = password

#     def show_result(self, entered_password):
#         if entered_password == self.__password:
#             print(f"✅ Access granted. Showing {self.student_name}'s results.")
#         else:
#             print("❌ Incorrect password! Access denied.")

#     def update_password(self, old_password, new_password):
#         if old_password == self.__password:
#             self.__password = new_password
#             print("🔁 Password updated successfully.")
#         else:
#             print("❌ Old password is incorrect.")


# acc = StudentPortal("Dami", "abc123")
# acc.show_result("wrongpass")   # ❌
# acc.show_result("abc123")      # ✅
# acc.update_password("abc123", "newpass")  # ✅
# acc.show_result("newpass")     # ✅





'''🎯 WHAT ARE WE BUILDING?
A Student Portal App where:

You (the user) create an account with your name and password.

You can view your result (but only if the password is correct).

You can change your password (only if you enter the old one).

We're doing it using abstract OOP, but in a way that's simple and close to how you already build apps.'''


# class StudentPortal:
#     def __init__(self, name, password):
#         self.name = name
#         self.__password = password
#         self.__result = {"Math": 90, "English": 85, "Science": 92}

#     def show_result(self, entered_password):
#         if entered_password == self.__password:
#             print(f"\n✅ Hello {self.name}, here are your results:")
#             for subject, score in self.__result.items():
#                 print(f"{subject}: {score}")
#         else:
#             print("❌ Incorrect password. Cannot view result.")

#     def change_password(self, old_password, new_password):
#         if old_password == self.__password:
#             self.__password = new_password
#             print("✅ Password changed successfully.")
#         else:
#             print("❌ Wrong old password. Password not changed.")





# print("📘 Welcome to the Student Portal!\n")

# # Step 1: Create the account
# name = input("Enter your name: ")
# password = input("Set your password: ")

# # Create the object
# student = StudentPortal(name, password)

# # Step 2: Try to view result
# print("\nTo view your result, enter your password:")
# entered = input("Password: ")
# student.show_result(entered)

# # Step 3: Ask if they want to change password
# print("\nDo you want to change your password?")
# choice = input("Type yes or no: ").lower().strip()

# if choice == "yes":
#     old_pass = input("Enter your OLD password: ")
#     new_pass = input("Enter your NEW password: ")
#     student.change_password(old_pass, new_pass)

# # Step 4: Try again with new password
# print("\nTry logging in again with your (new) password.")
# final_try = input("Enter password: ")
# student.show_result(final_try)
class StudentPortal:
    def __init__(self, name, password, result):
        self.name = name
        self.__password = password
        self.__result = result

    def show_result(self, entered_password):
        if entered_password == self.__password:
            print(f"\n✅ Hello {self.name}, here are your results:")
            for subject, score in self.__result.items():
                print(f"{subject}: {score}")
        else:
            print("❌ Incorrect password. Cannot view result.")

    def change_password(self, old_password, new_password):
        if old_password == self.__password:
            self.__password = new_password
            print("✅ Password changed successfully.")
        else:
            print("❌ Wrong old password. Password not changed.")
print("📘 Welcome to the Student Portal!\n")

# Step 1: Enter name and password
name = input("Enter your name: ")
password = input("Set your password: ")

# Step 2: Enter subjects and scores
print("\nEnter 3 subjects and their scores:")
result = {}
for i in range(3):
    subject = input(f"Subject {i+1} name: ").capitalize()
    score = int(input(f"Score for {subject}: "))
    result[subject] = score

# Step 3: Create the student object with name, password, and result
student = StudentPortal(name, password, result)

# Step 4: View result
print("\n🔐 To view your result, enter your password:")
entered = input("Password: ")
student.show_result(entered)

# Step 5: Change password (optional)
choice = input("\nDo you want to change your password? (yes/no): ").lower().strip()
if choice == "yes":
    old_pass = input("Enter your OLD password: ")
    new_pass = input("Enter your NEW password: ")
    student.change_password(old_pass, new_pass)

# Step 6: Try logging in again
print("\n🔐 Enter password again to view result:")
final_try = input("Password: ")
student.show_result(final_try)





class StudentPortal:
  def __init__(self,name,password,result):
     self.name=name
     self.__password=password
     self.resultesult=result

  def show_result(self,enterpassword):
      if enterpassword==self.__password:
          print(f'hello, {self.name} here are your results:')


