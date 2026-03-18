#BASIC
'''
a=False
print(type(a))
'''
'''
print(bool(1))
'''

#LOGICAL OPERATOR
#AND CONDITIONAL
'''
a=True
b=False
print(a and b)
'''

#AND OR
'''
age = int(input("Enter your age:"))
v_card = input("Do you have voter card: y/n ")

if age >= 18 and v_card == 'y':
    print("YOU can vote:")


if age>=18 or v_card=='y':
    print("you are eligible to vote:")
'''

#NOT

'''
a = 3>4
print("not a :", not a)
'''

#EQUALITY OPERATOR
# ==,!=

'''
a='shashwat'
b='shashwat'
print(a==b)

print(a!=b)

# is , is not

d=id(a)
c=id(b)
print(d)
print(c)

print(a is b)


lst1=[1,2,3,4]
lst2=[1,2,3,4]
print(lst1 is lst2)
print(lst1 is not lst2)

'''

#COMPARISON OPERATOR

'''
a=20
b=10
c=60

print(a>c,a<b,a<=c,c>=b)
'''

# ARITHMETIC OPERATOR
'''
a=10
b=7
print("+:",a+b)
print("-:",a-b)
print("*:",a*b)
print("/:",a/b)
print("//:",a//b)
print("%:",a%b)
'''

#NUMBER METHOD
#abs()

'''
a=10
b=10.5
c=10.50
d=-10
e=-10.5

print("a:",abs(a))
print("b:",abs(b))
print("c:",abs(c))
print("d:",abs(d))
print("e:",abs(e))

'''
#MAX,MIN
'''
a=max(1,2,3,9,4)
b=min(1,2,3,9,4)
print("maximum:",a)
print('minimum:',b)
'''
#CEIL
'''
import math
a= math.ceil(40.45)
b= math.ceil(40.1)
c=math.ceil(40.96)
print(a,b,c)
'''

#FLOOR
'''
import math
a= math.floor(40.45)
b=math.floor(40.95)
c=math.floor(40.02)
d=math.floor(40.5)

print(a,b,c,d)
'''
#EXP
'''
import math
a =math.exp(4.0)
print(a)
'''
#FABS ->FLOAT ABSOLOUTE
'''
import math
a=math.fabs(4)
b=math.fabs(-5)
c=math.fabs(5.34)
d=math.fabs(-10.65)

print(a,b,c,d)
'''

#LOG,POW,SQRT
'''
import math
print("log 10:",math.log(10))
print("log 30:",math.log(30))

print("2 pow 4:",math.pow(2,4))
print("3 pow 6:",math.pow(3,6))

print("square root of 3:",math.sqrt(3))
print("square root of 100:",math.sqrt(100))
'''

#TRIGNOMETRIC FUNCTION
'''
import math

print("sin 30:",math.sin(30))
print("cos 90:",math.cos(90))
print("tan 45:",math.tan(45))
'''

#HYPOTENUSE
'''
import math

a=int(input("enter length :"))
b=int(input("enter breadth :"))
c=math.hypot(a,b)
print("Hypotenuse:",c)
'''

#MODF ->Modulo Fraction
'''
import math

a=math.modf(3.06)
print(a)
'''
'''
import math
t_hrs = float (input ("ENTER the total hours:"))
fraction,integer =math.modf(t_hrs)
hrs=int(integer)
min=int(60*fraction)
print("{} hours {} minutes ".format(hrs,min))
'''

## Program to check prime numbers
'''
a=int(input("enter any number:"))
c=0
for i in range(a):
    if a%(i+1)==0:
        c=c+1
if c==2:
    print(f"{a} is Prime Number:")
else:
    print(f"{a} is not prime number")
'''

#MUTABLE VS IMMUTABLE 

#IMMUTABLE -> STRING
'''
str="ram"
print(str[1])
'''

'''
str[1]="c" # ERROR -> IMMUTABLE
print(str[1])
'''

#MUTABLE -> LIST

'''
lst=[1,2,3,4]
print(lst[1])
print(type(lst))
'''

'''
lst=[1,2,3,'a','c']
lst[3]='b' #MUTABLE
print(lst)
'''

# print(type([]))

#FOR LOOP
'''
lst=[1,2,3,4,5,6]
for i in lst:
    print(i*2)

print("maximum item:",max(lst))        
'''
'''
lst_example=[]
print(type(lst_example))
'''
#USING list()
'''
lst=list((1,2,3,4,5))
print(lst)
print(type(lst))
'''

#LEN
'''
lst=[1,2,3,4,5,6]
print(len(lst))
'''

#APPEND -> used to add element in list
''' 
lst =[1,2,3,4,"ram","shyam"]
lst.append('shyam')
print(lst)

lst.append(1)
print(lst)
'''
'''
lst.append(['sri','hari'])
print(lst)
'''

#INDEXING
'''
lst =[1,2,3,4,"ram","shyam"]
print(lst[0])
print(lst[:]) #display all element

print(lst[1:])#display all element

print(lst[1:4])
'''
'''
lst=[1,2,3,4]
lst.append([5,6]) # here whole [5,6] will be placed in 4th position
print(lst)

print(lst[4]) 
'''

#LIST EXTEND
'''
lst=[1,2,3,4]
lst.extend([5,6]) #here 5 will be place in 4th position and 6 will be placed in 5th position separately
print(lst)
'''
#OPERATION IN LIST
#SUM
'''
lst=list((1,2,3,4))
print(sum(lst))
'''

# *
'''   
lst = [1,2,3,4]
print("*",lst*2) # 2 times repeat the same list , instead of multiplication 

lst=[1,2,3,4]
for i in lst:
  print(i)
'''

#POP
'''
lst=[1,2,4,5,6,7]
n= lst.pop() #last element lai out garxa, remove
print("pop",n)
print(lst)


n=lst.pop()
print("pop",n)
print(lst)
'''

#COUNT
'''
lst=[1,2,4,5,6,7]
lst[3]=2
print("total number of 2:",lst.count(2))
print("length:",len(lst))
'''

#INDEX 
'''
lst=[1,2,4,5,6,7]
print(lst.index(7))

lt=[1,2,4,5,2,2,6,7,2,5]
print(lt.index(2)) # esle 1 posn ma 2 dekhauxa 
print(lt.index(2,3))# esle 4 posn ma 2 dekhauxa 
print(lt.index(2,5,8))#esle 5 posn ma dekhauxa,#yeha 5 dekhi 8 ko range 
print(lt.index(2,6,9)) #esle 8 posn ma dekhauxa 
'''
#MAXIMUM , MINIMUM
'''
lst=[1,2,4,5,6,7]
print("minimum",min(lst))
print("maximum",max(lst))
'''
#SET
'''
st={1,2,3,4}
print(type(st))
'''


#ADD
'''
st.add(5)
print(st)

st.add(7)
print(st)
'''

#INTERSECTION
'''
st1={7,8,9,10,1,2}
print(st1.intersection(st)) #only display intersection

st1.intersection_update(st)
print(st1)
'''
#UNION
'''
st={1,2,3,4,5}
st1={6,7,8,9,10}
print(st1.union(st))
'''

#DIFFERENCE
'''
st={1,2,3,4,5}
st1={3,5,7,8,9}
print(st1.difference(st))
st1.difference_update(st)
print(st1)
'''

#DICTIONARY
'''
dic={'car1','car2','car3'} #set
print(type(dic))
'''
'''
dic={'car1':'audi','car2':'bmw','car3':'sizuki'} #set with key value is dictionary
print(type(dic))

for i in dic:   #only give key
    print(i)

for i in dic.values(): #only give values
    print(i)

for i in dic.items():#both key and values 
    print(i)
'''

#ADDING ITEMS IN DICTIONARY
'''
dic={'name':'shyam','roll_no':21,'class':12}

print(dic)

for i in dic.items():
    print(i)

dic['name']="ram"
for i in dic.values():
    print(i)
'''

#NESTED DICTIONARY
'''
BCA={'pappu':21}
CSIT={'dhananjya':32}
BBA={'shambu':42}

dic={'Hl':BCA,'St':CSIT,'Mn':BBA}

#ACESSING ITEM
print(dic)

print(dic['Hl'])
print(dic['Hl']['pappu'])
'''

#MORE NESTED DICTIONARY
'''
Delhi={'ShellyOberoi':2024}
Brasília={'São Paulo':2021}
CapeTown={'mandela house':2025}
Rome={'john tyson':2023}

southasia={"india":Delhi}
southernamerica={"brazil":Brasília}
southafrica={"southafrica":CapeTown}
southeurope={"italy":Rome}

planet={"asia":southasia,"america":southernamerica,"africa":southafrica,"europe":southeurope}

print(planet)

for i in planet:
    print(i)

for i in planet.values():
    print(i)

for i in planet.items():
    print(i)
'''

# TUPLE
#NORMAL

'''
tup=(1,2,3)
print(type(tup))
print(tup)
'''
'''
#TUPLE INBUILT FUNCTION

tup =(1,2,3,'ram','shyam','hari','ram')
print(tup.count('ram'))
print(tup.index('ram'))
'''
'''
Tuple vs List:
Feature	Tuple	List
Mutability	Immutable	Mutable
Syntax	()	[]
Performance	Faster	Slower
Memory	Less memory	More memory
Use case	Fixed data	Changing data
'''

'''
string->""
list -> []
set->{}
dictionary->{key:value} #set ma key value dictionary hunxa
tuple->()
'''