# class school:
#     def __init__(self,teacher,student,subject,school_name):
#         self.teacher=teacher
#         self.student=student
#         self.subject=subject
#         self.school_name=school_name
#     def show_info(self):
#         print(f'My name is {self.student}\n the name of my school is {self.school_name}.\n My teachers name is {self.teacher} and he teaches me {self.subject}')
# ##i want you to create an object and connect it to the class(blueprint)
# student1=school('Mr Tunde','Kolade','Mathematics','Olive branches')
# student1.show_info()


# ##if this is correct i want  you to show me the instance variable,instance method,class variable,self keywoed,constructor,object,and class and tell me what they do IN THIS blueprint and their meaning



# student1=school('Mr Tunde','Kolade','Mathematics','Olive branches')
# student1.show_info()


# class CarBrands:

#     def __init__(self,car_brand,speed,engine,model):
#         self.car_brand=car_brand
#         self.speed=speed
#         self.engine=engine
#         self.model=model
#     tyre=4

#     def show_info(self):
#         print(f'Cars have {CarBrands.tyre} tyres. the car {self.car_brand} has speed of {self.speed}, and has an egine{self.engine} ')



# class Mercedes(CarBrands):
#     def show_mercedes(self):
#         print(f'the mercedes has an {self.engine}, with a fast speed of{self.speed} and a {self.model}')
    

# class Porshe(CarBrands):
#     def show_porshe(self):
#         print(f'the porshe has an {self.engine}, with a fast speed of{self.speed} and a {self.model}')
    
# class ferrari(CarBrands):
#     def show_ferrari(self):
#         print(f'the ferrari has an {self.engine} details of co yet not known')
    
# car1=CarBrands('electric','100km/h','v8',2025)
# car2=Mercedes('electric','100km/h','v8',2025)
# car3=ferrari('electric','100km/h','v8',2025)
# car4=Porshe('electric','100km/h','v8',2025)
# car1.show_info()
# car2.show_mercedes()
# car3.show_ferrari()
# car4.show_porshe()















class CarBrands:
    tyre = 4  # Class variable shared by all cars

    def __init__(self, car_brand, speed, engine, model):
        self.car_brand = car_brand
        self.speed = speed
        self.engine = engine
        self.model = model

    def show_info(self):
        print(f" {self.car_brand} Cars have {CarBrands.tyre} tyres.")
        print(f"The car {self.car_brand} has a speed of {self.speed}, and has an engine {self.engine}.")
        print(f"The model year is {self.model}.")
        print("-" * 50)


# Child classes that inherit from CarBrands without defining anything new
class Mercedes(CarBrands):
    pass

class Porshe(CarBrands):
    pass

class Ferrari(CarBrands):
    pass


# Creating objects from child classes
benz = Mercedes('Mercedes Benz', '240km/h', 'V12', 2024)
porshe = Porshe('Porshe 911', '300km/h', 'V10', 2023)
ferrari = Ferrari('Ferrari F8', '330km/h', 'V12', 2025)

# Calling inherited method from each child class
benz.show_info()
porshe.show_info()
ferrari.show_info()
# class Father:
#     def __init__(self,name,surname,age,height,occupation,tribe):
#         self.name=name
#         self.surname=surname
#         self.age=age
#         self.height=height
#         self.occupation=occupation
#         self.tribe=tribe

#     def show_info(self):
#         print(f'my name is {self.surname} {self.name}, i am {self.age} years old. My height is {self.height} and my work is {self.occupation}. I belong to the yoruba tribe')
# father1=Father('Akintola','Mayokun',59,5.7,'mechanic','yorub')
# father1.show_info()


# class Mother(Father):
#     def __init__(self, name, surname, age, height, occupation, tribe):
#         self.name=name
#         self.surname=surname
#         self.age=age
#         self.height=height
#         self.occupation=occupation
#         self.tribe=tribe
#         super().__init__(name, surname, age, height, occupation, tribe)
#     def show_info(self):
#         return super().show_info()

# mom=Mother('Tola','Mayokun',49,5.5,'nurse','igbo')
# mom.show_info()
    





# class Father:
#     def __init__(self):
#         self.name = 'Bayo'
#         self.surname = 'Awosika'
#         self.age = 40
#         self.height = 5.8
#         self.occupation = 'Engineer'
#         self.tribe =  'Yoruba'
#     def play(self):
#         print(f'My name is {self.name} {self.surname} I am {self.age} years old. I am having an height of {self.height}, i work as a {self.occupation} and i am from {self.tribe} land. ' )
# family = Father()
# family.play()

# class Mother(Father):
#     def __init__(self):
#         super().__init__()
#         self.name = 'Bola'
#         self. age = 38
#         self.height = 5.5
#         self.occupation = 'Teacher'
#         self.complextion = 'Fair'
#     def display(self):
#         super().play()
#         print(f'I am {self.complextion} in colour')
# mum = Mother()
# mum.display()


# class Child(Father):
#     def __init__(self):
#         super().__init__()
#         self.name = 'Tobi'
#         self.age = 10
#         self.height = 4.5   
#         self.occupation = 'Student'
#     def display(self):
#         super().play()
#         print(f'I am there child')
# son = Child()
# son.display()
    