#Append
'''
lst=[1,2,3,4,5]
print(type(lst))

lst=[]
for i in range(0,8):
    lst.append(i) #append means adding element in end of the list
    
print(lst)


lst1=[1,2,3,4]
lst=[]

for i in lst1:
    lst.append(i**2)

print(lst)
'''
#SIMPLE LIST COMPHRESION
'''
mathi khali lst ma append gareko , matlab list ko end ma element
add gardai jane , i matra huda , i**2
'''

#FILTERING THE NUMBER

'''
lst=[1,2,3,4]
square_num=[i**2 for i in lst] #yeha i le lst store garxa ra , tesko sqrt garxa
print(square_num)


even=[i for i in lst if i % 2==0] 
print(even)
'''
'''
mathi for i in lst ko vitra if i%2==o chaleko ho , ra esko i agadi basera ,even ma store 
vaeko ho
'''

'''

odd_sqrt= [i**2 for i in lst if i%2!=0]
print(odd_sqrt)
'''
#FLATENING LIST

'''
lst=([1,2,3,4],[3,2,4,5],[4,5,6,7])
flat=[c  for i in lst for c in i ] 
print(flat)
'''
'''
mathi (for c in i) condition vayo ,jun (for i in lst ) wala ma lagxa ,ra yeha c ko value 
flat ma janxa. esle ke garxa vane , for i in lst # i = [1,2,3,4] , for c in i # for c in [1,2,3,4]:
    take 1 → flat
    take 2 → flat  
    take 3 → flat
    take 4 → flat

'''
'''
flati=[]
for i in lst :
    for c in i:
       flati.append(c)
print(flati)
    
#same this code shortcut in up using list comprehension
'''

#FLATTENING EXAMPLE
'''
lst=([1,2,3,4],[3,4,5,6],[7,8,9,10],[11,12,14,15])
print(type(lst))

flat=[c for i in lst for c in i]
print(flat)
'''
'''
yeha 1st c variable declare garyo then for i in last loop chalyo tespaxi for c in i loop
'''

# Generating a list of the first letters of words in a list:
'''
words = ['apple', 'banana', 'cherry', 'date']

letter=[i[0] for i in words]
print(letter)
'''

# Generating a list of the squares of even numbers
'''
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

e_sqrt=[i**2 for i in numbers if i % 2==0]
print(e_sqrt)
'''

# Converting a list of strings to a list of integers
'''
lst_str = ['1', '2', '3', '4', '5']
lst_int=[int (i) for i in lst_str ]
print(lst_int)
'''

## Generating a list of the Fibonacci sequence using a list comprehension

'''
fib = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, 6765]

fb=[fib[i-1]+ fib[i-2] for i in range(2,len(fib))]
print(fb)
'''
'''
yeha len (fib) means 21 i.e. (2,21) vaneko ho 
SO 
for i in [2 dekhi 21 samma]:
    fb=fb[i-1]+fb[i-2] #vanna le , fb[1]+fb[2] testai aru    
'''

