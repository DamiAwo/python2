#dictionary
car={
    'brand':'Tesla',
    'year':2020,
    'model':'model 4',
    'color':'red',
    'price':'$60000',
    'owner1':{'name':'dami',
    'age':25,
    'city':'lagos'},

    'owner2':{
        'name':"lare",
        'age': 40,
        'city':'london'
    }

}

print(car.items())
print(car.keys())
print(car.values())
car.update({'band':'vensa'})
print(car)
print(car.get('brand')) #retrieve
car.pop('color')
car['owner1']['name']='Abimbola'
print(car)

#loop
for c in car.items():
    print(c)
for key in car.keys():
    print(f'{key}')


ques_and_ans={
    'question1.What is the capital of nigeria a)Abuja b)lagos':'a',
    'question2.What is the capital of plaetue a)jos b)lagos':'a',
    'question3.What is the capital of kogi a)Abuja b)lokoja':'b',

   

}

for que,val in ques_and_ans.items():
    print(f"Question: {que}")
    answer= input('Enter your answer:')
    if answer.lower()==val.lower():
        print('correct answer')
    else:
        print('incorrect answer')
        
        
        
x=10
while x>10:
  print('wahala is plenty')



