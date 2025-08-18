import csv
info=[]
president_name=[]
president_height=[]

with open(r'C:\python2\president_height.csv')as file:
    # print(file.read())
    # print(file.readlines())
    info=file.readlines()
    # print(info)
info.pop(0)
# print(info)
for data in info:
    # print(data)
    data=data.strip('\n')
    # print(data)
    data=data.split(',')
    # print(data)
    name = data[1]
    height = int(data[2])
    president_name.append(name)
    president_height.append(height)
    
print(president_name)
print(president_height)

max_height=max(president_height)
min_height=min(president_height)
Average_height=sum(president_height) / len(president_height)
print(max_height)
# print(min_height)
# print(Average_height)
max_name = president_name[president_height.index(max_height)]
min_name = president_name[president_height.index(min_height)]
print(f'the tallest president is {max_name} with the {max_height}cm ')
print(f'the shortest president is {min_name} with the {min_height}cm')

# AsS
# sort out them by their grades acording to grade A 