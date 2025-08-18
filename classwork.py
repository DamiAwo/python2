
# def calulator ():
#      global val1,val2
#      val1=int(input('Input your first value:-'))
#      val2=int(input('Input youe second value:-'))

#      print('Welcome to My Calculator APP')
#      print('''Select An Option
#           1.Addition
#           2.Subtraction
#           3.Multiplication
#           4.Division
#           5.Exit
#      ''')
#      option=input('Input your Option')
#      if option=='1':
#         Addition()
#      elif option=='2':
#         Subtraction()
#      elif option=='3':
#         multiplication()
#      elif option=='4':
#         Division()
#      elif option=='5':
#          exit()
#      else:
#          print('invalid try again')
         
# def Addition():
#     global val1,val2
#     Result=val1+val2
#     print(f'the result is {Result}')
#     calulator()

# def Subtraction():
#     Result=val1-val2
#     print(f'the result is {Result}')
#     calulator()

# def multiplication():
#     Result=val1*val2
#     print(f'the result is {Result}')
#     calulator()

# def Division():
#     # if val2 or val1<=0:
#      print('not divisible ')
#      Result=val1/val2
#      print(f'the result is {Result}')
#      calulator()
# calulator()




#OOP


# class Dami:
        
   
#     def __init__(self):
#             self.name='Damilare'
#             self.gender='boy'
#             self.hobby='python'
#     def App(self):
#         print(f'his name is {self.name},he is a {self.gender} and love to code {self.hobby}')
# dami=Dami()
# dami.App()

# ran = range(2, 20, 2)
# print(list(ran))  # convert range to list

# person1 = {
#         'name': "sayo",
#         'age': 20,
#         'isMarried': False,
#         'hobby': 'coding'
# }
# print(type(person1))
# print((person1).keys()) 
# print((person1).values())
# print((person1).items())
        
# dami={'name':'Dami',
#       'gender':'boy',
#       'age':20
# }
# print(dami)
# print(dami['name'])
# print(dami['gender'])
# print(dami.items())

# c = [1, 2, 3]
# d = c
# y =[4, 5, 6]
# print(c is d)
# print(c is not d)
# print(type(c is y))



# class Boss:
#      def __init__(self):
#           self.name='Tunde'
#           self.Role='Founder and Chairman'
#           self.comapny='cliq'
#           self.age=34
#           self.hobby='code'
#      def boss(self):
#           print(f'my name is {self.name}, i am the {self.Role} Of {self.comapny}.\n i am {self.age} years old and i love to {self.hobby}' )
 
# company=Boss()
# company.boss()

# class worker_1(Boss):

          
#      def __init__(self):
#           super().__init__()
#           self.name='tola'
#           self.Role='CT0'
#           self.age=24
#      def worker(self):
#           super().boss()
#           print('I am the first worker')
# myboss=worker_1()
# myboss.worker()


# class worker_2(Boss):
#      def __init__(self):
#           super().__init__()
#           self.name='Kola'
#           self.Role='COO'
#           self.age=29
#           self.hobby="anime"
#      def worker(self):
#           super().boss()
#           print('I am the Second worker')
# myboss=worker_2()
# myboss.worker()




# class worker_3(Boss):
#      def __init__(self):
#           super().__init__()
#           self.name='Tolu'
#           self.Role='Matking Director'
#           self.age=39
#           self.hobby="cooking"
#      def worker(self):
#           super().boss()
#           print('I am the Third worker')
# myboss=worker_3()
# myboss.worker()


# class Phone:
#      model='Infinix'
#      year='2022'
#      def call(self):
#        print('calling a number')
#      def shutdown(self):
#        print('Phone is shutting down')
# my_phone=Phone()
# my_phone.call()
# my_phone.shutdown()



# class Animal:
#        tuple='Dog'
#        sound='Bark'
#        def make_sound(self):
#          print('The animal says: Bark')
# pet=Animal()
# pet.make_sound()


# class Tv:
#       brand='LG'
#       Size='50 inches'
#       def turn_on(self):
#            print('TV is now ON')
#       def turn_off(self):
#            print('TV is now OFF')
# My_tv=Tv()
# My.tv
     

# class Car:
#     brand='Honda'
#     speed=150

#     def show_info(self):
#         print(f"this is a {self.brand} car.IT can go up to {self.speed} km/h")
# car_object1=Car()
# car_object1.show_info()


# class Car:
#      brand='BMW'
#      speed=200
#      def show_info(self):
#          print(f"this is a {self.brand} car.It can go up to {self.speed}")
# car_object2=Car()
# car_object2.show_info()


# #####together
# ####################manual using manual attribute assignment
# class Car:
#     def show_info(self):
#         print(f"This is a {self.brand} car. It can go up to {self.speed} km/h")

# car1 = Car()
# car1.brand= "Honda"
# car1.speed = 150
# car1.show_info()

# car2 = Car()
# car2.brand = "BMW"
# car2.speed = 200
# car2.show_info()

# '''
# 1.crate a class
# 2.create a method/function
# 3.assign each attribute and run it

# '''


# ################################ Using a Method to Set Values
# class Car:
#     def set_info(self, brand, speed):
#         self.brand = brand
#         self.speed = speed

#     def show_info(self):
#         print(f"This is a {self.brand} car. It can go up to {self.speed} km/h")
# car1 = Car()
# car1.set_info("Toyota", 180)
# car1.show_info()

# car2 = Car()
# car2.set_info("BMW", 220)
# car2.show_info()


# #@@##################################################testing
# #using manual attribute assignment
# class Dog:
#      breed='chiwawa'
#      height='40cm'
#      weight='10kg'
#      def show_info(self):
#          print(f'the breed of that dog is a {self.breed} whose height is {self.height} and weight is {self.weight}')
     
# dog1=Dog()
# dog1.show_info()


class Ngn:
    nation='Nigeria'
    height='160cm'
    weight='55kg'
    def info_show(self):
        print(f'the persident of {self.nation} is tinubu with the height{self.height} and weight of {self.weight}')
ngn_1=Ngn()
ngn_1.info_show()




class Ngn:
      def set_info(self,nation,height,weight):
            self.nation = nation
            self.height = height
            self.weight = weight

      def set_action(self):
           print(f'the persident of {self.nation} is tinubu with the height{self.height}cm and weight of {self.weight}kg')
nigeria=Ngn()
nigeria.set_info("nigeria",120,40)
nigeria.set_action()



class Safercliq:
     def sef_info(self,name,networth,project):
          self.name=name
          self.netwoth=networth
          self.project=project
     def set_action(self):
          print(f'The safercliq billionaire is {self.name},his woth is {self.netwoth} and {self.project} is the first project')
safer=Safercliq()
safer.sef_info('Damilare','$30,000,000','Sava tech field')
safer.set_action()

safer=Safercliq()
safer.sef_info('fina',"$8,000,000",'Fina clothing')
safer.set_action()






class School:
    def __init__(self, name, location, colour, students):
        self.name = name
        self.location = location
        self.colour = colour
        self.students = students

    def show_info(self):
        print(f"[GENERAL] The name of the school is {self.name} and it is located at {self.location}.")

class PrimarySchool(School):
    def show_info(self):  # 👈 Overriding the parent's method
        print(f"[PRIMARY] {self.name} is a primary school located at {self.location}.")

    def uniform_color(self):
        print(f"{self.name} has a uniform colour of {self.colour}.")

class SecondarySchool(School):
    def show_info(self):  # 👈 Overriding the parent's method
        print(f"[SECONDARY] {self.name} is a secondary school with {self.students} students in {self.location}.")

    def student_count(self):
        print(f"{self.name} has {self.students} students.")

# Create a Primary School object
sch_wahala1 = PrimarySchool('Wahala Primary', 'Oke-Fia Junction, Osogbo', 'blue', 1200)
sch_wahala1.show_info()         # Overridden version
sch_wahala1.uniform_color()

# Create a Secondary School object
sch_wahala2 = SecondarySchool('Unity Secondary', 'Ife', 'green', 3000)
sch_wahala2.show_info()         # Overridden version
sch_wahala2.student_count()



































         
    








# '''
# 1.crate a class
# 2.create a method/function
# 3.assign each attribute and run it

# '''





# '''
# 1.create a class
# 2.add the attribute
# 3.create a method /function
# 4.create the object
# 5.run the object
# '''