#NORMAL FUNCTION
'''
def funtioncref(): #def means define,it define the function
    print('how are you:')

funtioncref()
'''
#PARAMETER FUNCTION
'''
def par(x,y):
    print(f'she is {x} and he is {y}')

par("beautiful","handsome")
'''

# RETURN VALUE
'''
def ret(a,b,c,d):
    sum=b+c+d
    print(f"{a} got total {sum} marks")

ret("shyam",20,30,10)
'''
    
#PASSING LIST
'''
def listf(x):
    e=0
    o=0

    for i in x:
        if(i%2==0):
            e+=i
        else:
            o+=i
      
    return(e,o) 

e_sum,o_sum =listf([1,2,3,4,5,100,40,31,65,67])
print(f"even sum is {e_sum} and odd sum is {o_sum}")
'''  

#POSITIONAL ARGUMENTS
'''
def key(a,b,c):
    print(f"hi iam {a} with age {b} and i have {c} degree")

key('shyam',15,"computer")
key('shyam',"computer",15)
'''
'''
positional arg means position ko hissab le argument line
'''
'''
def pos(*args):
    for i in args:
        print(i)
pos(1,2,3,4,5,5)
'''

#KEYWORD ARGUMENTS
'''
def key(name,age,subject):
    print(name)

key(name='shashwat',age=22,subject='dsa')
'''

'''
yeha position arg nai vaedinxa , but arg ma name same rakhyo vane key value lidinxa , but indirectly kaam vaneko positional nai hunxa
'''
'''
def key(**kwargs):
    print(kwargs)
key(name='shashwat',age=22,subject='dsa')
'''

'''
yeha args ra kwargs ko  thauma je pani name dina milxa,* ra **le
le farak parne ho ,* vaneko postional ho ,** vaneko keyword
'''

#BOTH POSITIONAL AND KEYWORD
'''
def poskey(*pos,**key):
    print( pos)
    print( key) 

#poskey('pos1','pos2','pos3',name='key1',age='key2',femle='key3')

lst=list((1,2,3,4))
dic={'name':'ram','age':32,'body':'fat'}
#poskey(lst,dic) #yeha lst ra dic duetai lai position manyo coz yeha keyword xaina, sirf dueta group xa

poskey(*lst,**dic) #yeha esari specific garera assign garyo vane feri duetai le linxa
'''