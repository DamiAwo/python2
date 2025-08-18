# #tuple are ordered,immuable or unchangeable,can be indexed,accpet
# #duplicate value
# my_tuple=('orange','apple','banana','mango','orange')
# olu=("ola")
# #string
# #tuple diffrence is the comma
# olu('ola''tolu')
# # print(my_tuple[3])
# # print(my_tuple[::-1])
# # print(my_tuple[0:3])


#SET
my_set={'orange','apple','banana','mango','orange'}
my_set.add('pawpaw')
print(my_set)
my_set1={11,3,4,5,34,35,65,66,78}
my_set2={21,3,4,55,20,45,67}
final=my_set1.union(my_set2)
my_set1.difference(my_set2)
my_set1.intersection(my_set2)
my_set1.add(20)
my_set2.remove(4)
my_set1.issubset(my_set2)
my_set1.discard(11)
print(final)