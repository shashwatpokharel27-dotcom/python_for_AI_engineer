# FIRST PROGRAM
'''
print("hello world");
 a=18;
print(a);
'''
# Boolean
'''
a= True
b=False
print(a&b)
print(a|b)
'''

#TYPECASTING
'''
a =10.5
b=10
print(type(a))
print(type(b))

print(int(a))
print(float(b))
'''

#STRINGS
'''
a='ram'
print(type(a))

print(a)
a=a+str(1)
print(a)

'''
#complex numbers
'''
a=1.0+2.j
print(a.real,a.imag)
'''
#DYNAMIC TYPING

a='ram'
a=10
#yeha hamile a ma 1st ma string liyo then after int , vanna le dynamic vayo nni ta typing ma

#STRING FORMATTING
'''
a='shashwat'
b='pokharel'

print("first name is {} and last name is {}".format(a,b))
print("first name is {1} and last name is {0}".format(a,b))
print("first name is {c} and last name is {d}".format(d=a,c=b))
'''
# INPUT TYPE
'''
a=input('enter your first name:')
b=input("enter your last name :")
print(a+b)

c=input('enter first number:')
d=input ("enter second number:")
print("sum=",int(c)+int(d))
'''
#IF STATEMENT
'''
age=input("Enter your age:")
age_float=float(age)
if(age_float>=18):
    print("You are adult")
'''

#IF-ELSE STATEMENT
'''
age=float(input("Enter your age:"))
if(age>=18):
    print("You're adult")
else:
    print("You're child")
'''
#ELIF STATEMENT
'''
age=float(input("enter your age:"))
if(age<18):
    print("you are child:")
elif (age>=18 && age<=60):
    print("you are mid age")
else:
    print("you are old:")
'''

#NESTED ELSE
'''
age=float(input("enter your age:"))

if(age<18):
    print("you re child")
    if(13<=age<18):
        print("you are high child:")
    else:
        print("You are small child:")
else:
    print("you are adult")
    if(18<=age<=30):
        print("you are young adult")
    elif(30<=age<=60):
        print("you are mid adult:")
    else:
        print("you are senior citizen:")
'''

#FOR LOOP
'''
arr = [1,2,3,4]
for i in arr:
    print(i)
'''

#STRING
'''
arr=["ram",'shyam','hari']

for a in arr:
    print(a)
    '''

'''
num=[1,2,3,4]
for a in num:
    print(a*4)
'''

#SUM
'''
num=[1,2,3,4,5]

sum=0

for i in num:
    sum=sum+i
    
print(sum)
'''

#SUM OF EVEN AND ODD
'''
a=[1,2,3,4,5,6,7,8]
sum_odd = 0
sum_even = 0
for i in a:
    if i % 2 == 0:
        even=i
        sum_even = sum_even + i
        print("even number:",even)
    else:
        odd=i
        sum_odd = sum_odd + i
        print("odd number:",odd)

print("sum of even number:",sum_even)
print("sum of odd number:",sum_odd)
'''

#WHILE CONDITION
'''
i=0

while(i<=10):
    if i%2==0:
        print("{} is even number".format(i))
    else:
        print("{} is odd number".format(i))
    i=i+1

'''

#BREAK CONDITION
'''
i=0
while(i<=10):
    if i==5:
        break
    print(i)

    i=i+1
'''

#CONTINUE statement

'''
i=0

while(i<=10):
    i=i+1
    if(i==5):
        continue
    print(i)
'''    

