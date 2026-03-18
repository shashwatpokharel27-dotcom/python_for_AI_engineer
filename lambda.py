
#lambda arguments: expression
'''
lambda vaneko simple small khalko anonymous function ho def binako
'''
#Simple lambda
'''
add=lambda x,y:x+y
print(add(2,4))

mul=lambda a,b :a*b
print(mul(7,8))
'''
#SQUARE
'''
sqr= lambda x:x**2
print(sqr(6))
'''
#CKECK WEITHER EVEN OR NOT
'''
is_even=lambda x:x%2==0
print(is_even(2))
print(is_even(3))
'''
#LENGTH
'''
set={1,2,4,5}
print(len(set))

length=lambda x:len(x)
b=length(set)
print(b)

str="shashwat pokharel"
len_str=lambda X:len(X)
print(len_str(str))
'''
#FUNCTION
'''
math= lambda x,y:2*x+3*y-30+x
print(math(2,3))
print(math(9,1))
print(math(19,3))
'''
#MAP
'''
map(function, iterable )
map() le function lai implement garxa partek iterable ko item (list item) ma 
'''
'''
lst=[1,2,3,4]
sum=map(lambda x:x+2,lst) 
print(list(sum))

set={1,2,3,4}
add=map(lambda a:a+2,set)
print(list(add))

lst=['ram','shyam','hari']
merge=map(lambda x: "hello " + x ,lst)
print(list(merge))
'''

##SORT
'''
yeha sorted(iterable , key)
'''
# number
'''
lst=[1,2,7,4,8,3,6]
Slst=sorted(lst)
print(Slst)
'''
#words
'''
fruits=['apple','dog','lion','honeybee','rhinoserous','bearin']
print(sorted(fruits)) #sorted alphabetically

s_fruits= sorted(fruits,key=lambda x:len(x))
print(s_fruits)
'''
'''
#SENTENCE
sentences = [
    "I love Python",
    "Programming is fun",
    "Hello world",
    "Data science and machine learning"
]

s_sentence=sorted(sentences, key=lambda x:len(x.split())) #yeha x lai split garxa ra kati wota split vayo tyo count garxa ra tyo count anusar sort garxa
print(s_sentence)

for sentence in s_sentence:
    print(f"word {len(sentence.split())}:",sentence) #yeha word lai split garxa ani kength calculate garera ,kati wota word xa euta sentence vanne calculate garxa
'''
    
#FILTER()
'''
it filters the elements from iterable(list) based on a condition
'''

'''
lst=[1,2,3,4,5,6,7,8,9]
e_lst=filter(lambda x:x%2==0,lst)
print(list(e_lst))

lst=['ram','shyam','hari','krishana']
lst3=map(lambda x:len(x)>3,lst)
print(list(lst3))

lst4=filter(lambda x:len(x)>3,lst)
print(list(lst4))
'''

'''
map le chai pratek iterable (list )ma function apply garxa vane.
filter le chai condition anusar ko element extract garxa
'''
#TUPLE
'''
people = [
    ("Alice", 25, "New York"),
    ("Bob", 30, "London"), 
    ("Charlie", 22, "Paris"),
    ("Diana", 35, "Tokyo")
]

s_people=sorted(people,key=lambda x:len(x[0])) #yeha x[0] arthat name ko length anusar sorting hunxa 
print(s_people)
'''

#DICTIONARY

'''
student={'name':'shashwat','roll no':12,'grade':'class12','section':'B'}

roll=lambda x:x['roll no']
print(roll(student))
'''

'''
students = [
    {'name': 'Alice', 'age': 20},
    {'name': 'Bob', 'age': 18},
    {'name': 'Charlie', 'age': 22}
]

s_student=sorted(students,key=lambda x:x['age']) #yeha age ko hissab le sorting hunxa
print(s_student)
'''

## OPERATION in  dictionary
'''
inventory = [
    {'item': 'apple', 'price': 1.5, 'quantity': 10},
    {'item': 'banana', 'price': 0.5, 'quantity': 20},
    {'item': 'orange', 'price': 2.0, 'quantity': 5}
]
'''

#Maximum
'''
max_inv=max(inventory,key=lambda x: x['price']) 
print(max_inv)
'''
'''
 mathi ke xa vane, lambda vanne min method , teko variable x ani price lai 
 extract garne, ani key ma rakhne , inventory ko price ra tyo price madhyako
 max price ko dictionary store garne , max_invent ma 
 '''

#Map ,Filter dictionary
'''
map vaneko function lai kunai list , dictionary ko pratek element ma map garne
'''
'''
m_function=map(lambda x:x['price']*20,inventory)
print(list(m_function))
'''
'''
f_function=filter(lambda x:x['quantity']>10,inventory)
print(list(f_function))
'''
'''
filter vaneko extract garne condition herera
'''
#Sorting dictionary 
'''
s_dic=sorted(inventory,key=lambda x:x['quantity'])
print(s_dic)
'''
'''
mathi lambda wala method ma quantity nikalne , ra tyo key ma halne ,
paxi tyo key anusar sorting garne , sorted(iterable , key)
'''
'''
## Grouping a list of strings based on their first letter
from itertools import groupby

words = ['apple', 'banana', 'cherry', 'date', 'elderberry', 'fig']

groups = groupby(sorted(words), key=lambda x: x[0])

for key, group in groups:
    print(key, list(group))
'''

'''
from itertools import groupby

toys = ['red car', 'blue ball', 'red block', 'blue teddy', 'green train']
s_toys=sorted(toys)
print(s_toys)
'''
'''
tala toys ko 1st letter split garxa ani tyo letter ra
toys ko sorted lai group garera rakhxa , ani tyo group lai
for loop will assign 1st letter to x and toy list to toy as object 
'''
'''
g_toys=groupby(s_toys,lambda x:x[0].split())

for c,toy in g_toys:
    print('from c:',c)
    print('from toy',list(toy))

    print("combined c and toy:",c,list(toy))#yeha list(toy) empty hunxa

'''
'''
mathi c vaneko group key vayo , toy vane ko group iterable.
group iterable ek choti extract vaepaxi empty vaehalxa ,so
arko choti khali print hunxa
'''